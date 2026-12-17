#!/usr/bin/env python3
"""Keep the public spytrend-mcp repository in sync with the live SpyTrend MCP server.

Regenerates, from public live endpoints (no auth):
  * README.md        - tool table between <!-- spytrend:tools:start/end --> markers
  * docs/tools.md    - "Full tool list (generated)" section between the same markers
  * skills/          - the skill pack, when the live manifest differs from the repo copy
  * plugin.json, .claude-plugin/plugin.json - "version" = live skills version

Never touches server.json (published to the MCP registry by a separate signed step).

Usage (from the public repo root):
  python3 scripts/sync_from_live.py [--repo-root .] [--check]

--check: change nothing, print pending changes, exit 1 if anything would change.
Stdlib only. Idempotent: with no live change a second run produces no diff.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import posixpath
import re
import sys
import urllib.parse
import urllib.request
from collections import OrderedDict

BASE_URL = "https://mcp.spytrend.com"
CARD_URL = BASE_URL + "/.well-known/mcp/server-card.json"
MANIFEST_URL = BASE_URL + "/skills/manifest.json"

START = "<!-- spytrend:tools:start -->"
END = "<!-- spytrend:tools:end -->"
DOCS_HEADING = "## Full tool list (generated)"
PLUGIN_FILES = ("plugin.json", ".claude-plugin/plugin.json")
# Files under skills/ that are hand-maintained in the repo and never deleted
# unless the live manifest itself ships them.
SKILLS_KEEP_RE = re.compile(r"^(README\.md|contract\.md|CHANGES-[^/]*\.md)$")
SKILLS_VERSION_RE = re.compile(r"spytrend://skills/v(\d+\.\d+\.\d+)/")
COUNT_RE = re.compile(
    r"\b(\d+|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|"
    r"[a-z]+ty(?:-[a-z]+)?)\s+(tools|skills|ready-made workflows|workflows)\b",
    re.IGNORECASE,
)


class SyncError(Exception):
    pass


def fetch(url: str) -> bytes:
    """GET a public URL. Tests replace this function."""
    req = urllib.request.Request(url, headers={"User-Agent": "spytrend-mcp-repo-sync/1"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        if resp.status != 200:
            raise SyncError(f"GET {url}: HTTP {resp.status}")
        return resp.read()


def fetch_json(url: str):
    raw = fetch(url)
    try:
        return raw, json.loads(raw.decode("utf-8"), object_pairs_hook=OrderedDict)
    except ValueError as exc:
        raise SyncError(f"GET {url}: not JSON: {exc}") from exc


# ---------------------------------------------------------------- planning


class Plan:
    """Collects file writes/deletes; applied only when not in --check mode."""

    def __init__(self, root: str):
        self.root = root
        self.writes: "OrderedDict[str, bytes]" = OrderedDict()
        self.deletes: list[str] = []
        self.notes: list[str] = []

    def path(self, rel: str) -> str:
        return os.path.join(self.root, *rel.split("/"))

    def read(self, rel: str) -> bytes | None:
        p = self.path(rel)
        if not os.path.isfile(p):
            return None
        with open(p, "rb") as fh:
            return fh.read()

    def write(self, rel: str, data: bytes) -> None:
        if self.read(rel) != data:
            self.writes[rel] = data

    def delete(self, rel: str) -> None:
        if os.path.isfile(self.path(rel)) and rel not in self.deletes:
            self.deletes.append(rel)

    def note(self, msg: str) -> None:
        self.notes.append(msg)

    @property
    def changed(self) -> bool:
        return bool(self.writes or self.deletes)

    def apply(self) -> None:
        for rel, data in self.writes.items():
            p = self.path(rel)
            os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
            tmp = p + ".sync-tmp"
            with open(tmp, "wb") as fh:
                fh.write(data)
            os.replace(tmp, p)
        for rel in self.deletes:
            os.remove(self.path(rel))
            d = os.path.dirname(self.path(rel))
            skills_root = self.path("skills")
            while d.startswith(skills_root + os.sep) and not os.listdir(d):
                os.rmdir(d)
                d = os.path.dirname(d)


# ---------------------------------------------------------------- tool table


def clean_cell(value) -> str:
    text = "" if value is None else str(value)
    text = re.sub(r"\s*[\r\n]+\s*", " ", text).replace("|", "/")
    return re.sub(r" {2,}", " ", text).strip()


def tools_table(tools: list) -> str:
    lines = [
        f"{len(tools)} tools, generated from the live server card ({CARD_URL})"
        " — the authoritative list is `tools/list`.",
        "",
        "| Tool | What it does | Cost |",
        "|---|---|---|",
    ]
    for t in tools:
        lines.append(f"| `{clean_cell(t.get('name'))}` | {clean_cell(t.get('summary'))} | {clean_cell(t.get('cost'))} |")
    return "\n".join(lines)


def replace_between_markers(text: str, body: str) -> str | None:
    s = text.find(START)
    e = text.find(END)
    if s < 0 or e < 0 or e < s:
        return None
    return text[: s + len(START)] + "\n" + body + "\n" + text[e:]


def sync_readme(plan: Plan, tools: list) -> None:
    raw = plan.read("README.md")
    if raw is None:
        plan.note("README.md: missing, skipped")
        return
    text = raw.decode("utf-8")
    table = tools_table(tools)
    new = replace_between_markers(text, table)
    if new is None:
        new = insert_readme_markers(text, table)
    plan.write("README.md", new.encode("utf-8"))
    report_count_claims(plan, "README.md", new, len(tools))


def insert_readme_markers(text: str, table: str) -> str:
    lines = text.split("\n")
    try:
        h = next(i for i, ln in enumerate(lines) if ln.strip() == "## Tools")
    except StopIteration as exc:
        raise SyncError("README.md: no markers and no '## Tools' heading") from exc
    i = h + 1
    while i < len(lines) and not lines[i].strip():
        i += 1
    j = i
    while j < len(lines) and lines[j].lstrip().startswith("|"):
        j += 1
    block = [START, table, END]
    if j == i:  # no table directly under the heading: insert the block there
        lines[i:i] = block + [""]
    else:
        lines[i:j] = block
    return "\n".join(lines)


def sync_docs(plan: Plan, tools: list) -> None:
    raw = plan.read("docs/tools.md")
    if raw is None:
        plan.note("docs/tools.md: missing, skipped")
        return
    text = raw.decode("utf-8")
    body = DOCS_HEADING + "\n\n" + tools_table(tools)
    new = replace_between_markers(text, body)
    if new is None:
        new = text.rstrip("\n") + "\n\n---\n\n" + START + "\n" + body + "\n" + END + "\n"
    plan.write("docs/tools.md", new.encode("utf-8"))

    hand = new[: new.find(START)]
    live = {t.get("name") for t in tools}
    documented = set(re.findall(r"^#{2,4}\s+`([a-z][a-z0-9_]*)`", hand, re.MULTILINE))
    documented |= set(re.findall(r"\]\(#([a-z][a-z0-9_]*_[a-z0-9_]+)\)", hand))
    for name in sorted(documented - live):
        plan.note(f"WARNING docs/tools.md: hand-written section mentions `{name}`, not in the live server card")
    missing = [t.get("name") for t in tools if t.get("name") not in documented]
    if missing:
        plan.note(f"docs/tools.md: {len(missing)} live tools have no hand-written section"
                  f" (covered by the generated table): {', '.join(missing)}")
    report_count_claims(plan, "docs/tools.md", new, len(tools))


def report_count_claims(plan: Plan, rel: str, text: str, n_tools: int) -> None:
    s, e = text.find(START), text.find(END)
    outside = text if s < 0 else text[:s] + text[e + len(END):]
    for ln_no, line in enumerate(outside.split("\n"), 1):
        for m in COUNT_RE.finditer(line):
            if m.group(2).lower() == "tools" and m.group(1) == str(n_tools):
                continue
            plan.note(f"NOTE {rel}:{ln_no}: free-text count claim '{m.group(0)}' (not rewritten;"
                      f" live: {n_tools} tools)")


# ---------------------------------------------------------------- skills


def safe_rel(path: str) -> str:
    if not isinstance(path, str) or not path or path.startswith("/") or "\\" in path:
        raise SyncError(f"skills manifest: unsafe asset path {path!r}")
    norm = posixpath.normpath(path)
    if norm != path or norm.startswith("..") or "/../" in "/" + norm + "/":
        raise SyncError(f"skills manifest: unsafe asset path {path!r}")
    return norm


def old_owned_paths(plan: Plan, old_manifest) -> set:
    """Paths under skills/ that the repo's current pack owns (candidates for deletion)."""
    owned: set = set()
    if not isinstance(old_manifest, dict):
        return owned
    assets = old_manifest.get("assets")
    if isinstance(assets, list):
        for a in assets:
            if isinstance(a, dict) and isinstance(a.get("path"), str):
                owned.add(a["path"])
        return owned
    # Older packs (<= 1.0.x) list no assets: own every file inside each listed skill dir
    # plus each skill's input schema.
    skills_root = plan.path("skills")
    for s in old_manifest.get("skills") or []:
        if not isinstance(s, dict):
            continue
        name = s.get("name")
        if isinstance(name, str) and re.fullmatch(r"[a-z0-9][a-z0-9._-]*", name):
            d = os.path.join(skills_root, name)
            for dirpath, _dirs, files in os.walk(d):
                for f in files:
                    full = os.path.join(dirpath, f)
                    owned.add(os.path.relpath(full, skills_root).replace(os.sep, "/"))
        schema = s.get("input_schema")
        if isinstance(schema, str):
            owned.add(schema)
    return owned


def sync_skills(plan: Plan, manifest_raw: bytes, manifest, card_version: str | None) -> str:
    version = manifest.get("version")
    if not isinstance(version, str) or not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise SyncError(f"skills manifest: bad version {version!r}")
    if card_version and card_version != version:
        plan.note(f"WARNING server card advertises skills v{card_version}, manifest is v{version}")
    assets = manifest.get("assets")
    if not isinstance(assets, list) or not assets:
        raise SyncError("skills manifest: no assets[]")
    http_base = manifest.get("http_base") or f"/skills/v{version}/"
    if not http_base.startswith("/"):
        raise SyncError(f"skills manifest: bad http_base {http_base!r}")
    if not http_base.endswith("/"):
        http_base += "/"

    old_raw = plan.read("skills/manifest.json")
    old = None
    if old_raw is not None:
        try:
            old = json.loads(old_raw.decode("utf-8"))
        except ValueError:
            plan.note("skills/manifest.json: unreadable, will be replaced")
    old_version = old.get("version") if isinstance(old, dict) else None

    new_paths = []
    in_sync = old_raw == manifest_raw
    for a in assets:
        if not isinstance(a, dict):
            raise SyncError("skills manifest: asset entry is not an object")
        rel = safe_rel(a.get("path"))
        if rel == "manifest.json":
            raise SyncError("skills manifest: asset may not be manifest.json")
        new_paths.append(rel)
        if in_sync:
            have = plan.read("skills/" + rel)
            want = a.get("sha256")
            if have is None or (want and hashlib.sha256(have).hexdigest() != want.lower()):
                in_sync = False
    if in_sync:
        return version

    plan.note(f"skills: v{old_version} -> v{version} ({len(assets)} assets)")
    downloaded = {}
    for a, rel in zip(assets, new_paths):
        url = BASE_URL + http_base + "/".join(urllib.parse.quote(p) for p in rel.split("/"))
        data = fetch(url)
        want = a.get("sha256")
        if want:
            got = hashlib.sha256(data).hexdigest()
            if got != want.lower():
                raise SyncError(f"skills: sha256 mismatch for {rel}: manifest {want}, downloaded {got}")
        else:
            plan.note(f"WARNING skills: {rel} has no sha256 in the manifest, not verified")
        size = a.get("size")
        if isinstance(size, int) and size != len(data):
            raise SyncError(f"skills: size mismatch for {rel}: manifest {size}, downloaded {len(data)}")
        downloaded[rel] = data
    # Everything verified before anything is written.
    for rel, data in downloaded.items():
        plan.write("skills/" + rel, data)
    plan.write("skills/manifest.json", manifest_raw)

    keep = set(new_paths)
    for rel in sorted(old_owned_paths(plan, old) - keep):
        try:
            rel = safe_rel(rel)
        except SyncError:
            continue
        if SKILLS_KEEP_RE.match(rel) or rel == "manifest.json":
            continue
        plan.delete("skills/" + rel)
    return version


def sync_plugins(plan: Plan, version: str) -> None:
    for rel in PLUGIN_FILES:
        raw = plan.read(rel)
        if raw is None:
            continue
        data = json.loads(raw.decode("utf-8"), object_pairs_hook=OrderedDict)
        if data.get("version") == version:
            continue
        data["version"] = version
        plan.write(rel, (json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))


def note_server_json(plan: Plan, card) -> None:
    raw = plan.read("server.json")
    if raw is None:
        return
    try:
        sj = json.loads(raw.decode("utf-8"))
    except ValueError:
        plan.note("server.json: unreadable (not touched)")
        return
    card_url = None
    tr = card.get("transport") if isinstance(card, dict) else None
    if isinstance(tr, dict):
        card_url = tr.get("url") or tr.get("endpoint")
    remotes = [r.get("url") for r in sj.get("remotes") or [] if isinstance(r, dict)]
    if card_url and card_url not in remotes:
        plan.note(f"NOTE server.json remotes {remotes} differ from card transport {card_url} (not touched)")
    plan.note(f"server.json not touched (registry version {sj.get('version')}; card serverInfo "
              f"{(card.get('serverInfo') or {}).get('version')})")


# ---------------------------------------------------------------- main


def run(repo_root: str, check: bool = False, out=sys.stdout) -> int:
    plan = Plan(os.path.abspath(repo_root))
    _card_raw, card = fetch_json(CARD_URL)
    tools = card.get("tools") if isinstance(card, dict) else None
    if not isinstance(tools, list) or not tools or not all(isinstance(t, dict) and t.get("name") for t in tools):
        raise SyncError("server card: tools[] missing or malformed")
    card_version = None
    for r in card.get("resources") or []:
        m = SKILLS_VERSION_RE.match(str(r.get("uri", "")) if isinstance(r, dict) else "")
        if m:
            card_version = m.group(1)
            break
    manifest_raw, manifest = fetch_json(MANIFEST_URL)

    sync_readme(plan, tools)
    sync_docs(plan, tools)
    version = sync_skills(plan, manifest_raw, manifest, card_version)
    sync_plugins(plan, version)
    note_server_json(plan, card)

    for n in plan.notes:
        print(n, file=out)
    for rel in plan.writes:
        existed = plan.read(rel) is not None
        print(f"{'would ' if check else ''}{'update' if existed else 'add'}: {rel}", file=out)
    for rel in plan.deletes:
        print(f"{'would ' if check else ''}delete: {rel}", file=out)
    print(f"summary: {len(tools)} tools, skills v{version}, "
          f"{len(plan.writes)} written, {len(plan.deletes)} deleted", file=out)
    if check:
        return 1 if plan.changed else 0
    plan.apply()
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--repo-root", default=".")
    ap.add_argument("--check", action="store_true", help="report pending changes, exit 1 if any")
    args = ap.parse_args(argv)
    try:
        return run(args.repo_root, args.check)
    except SyncError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
