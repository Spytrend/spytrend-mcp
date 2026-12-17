---
name: spytrend-domain-audit
description: >-
  Audit the advertising of a list of competitor websites with Spytrend MCP
  data: for each landing domain its store profile, how many ads it runs and
  launched over time, the markets it targets and example live ads, from a
  database of 1B+ tracked Meta ads. Use when the user gives several competitor
  domains and wants to compare how they advertise, or names one site and wants
  its closest competitors found and checked the same way. Also use when the
  user mentions "audit these competitor sites," "compare the ads of these
  domains," "who advertises like this site," "which of my competitors runs the
  most ads," or pastes a list of shop URLs. Not for a single deep review of
  one website (use website review) or for ranking the top advertiser pages of
  a vertical (use advertiser overview).
---

# Spytrend competitor domain audit

Read `references/spytrend-contract.md` before making any data call.

## Trigger boundary

Use this skill for two or more domains, or for one seed domain whose
competitors the user wants audited. One domain in depth goes to
`$spytrend-website-review`; store discovery goes to `$spytrend-shop-discovery`.

## Inputs and preflight

- `domains`: comma-separated list; or `domain`: one seed to expand. Remove
  scheme, path and leading `www`, drop duplicates, reject IP literals. Cap the
  run at 25 domains; default 10.
- Optional ISO-2 country and inclusive concrete dates.
- Call `get_usage` once. State the domain list, the calls per domain and the
  worst-case spend before the first paid call.

## Workflow

1. Seed only: call `find_competitors` with the seed, `include_similar=false`
   and an explicit limit. An empty list means the site is not covered yet, not
   that it has no competitors. Show the list and let the user confirm or edit it
   before any per-domain call.
2. Per domain, call `get_shop` for the domain-wide ad counters and the
   first-discovery series `ads_monthly`. Label the open month incomplete.
3. Per domain, call `search_ads` once with `landing_domain`, a deliberate
   `landing_domain_exact` choice, every selected market in one `countries` list
   with `country_match=any`, the concrete dates when given and a small explicit
   limit. Read `pagination.total` only with `pagination.total_status`.
   `landing_domain` takes one domain: never put a domain in `query`, and never
   re-run the same domain changing one country or one keyword at a time.
4. When the user needs a per-market split, call `get_ads_analytics` once per
   domain with the same filters and an explicit `max_items_per_section` instead
   of one search per country. On `pending=true` wait `retry_after_seconds`
   before the identical retry, at most three times.
5. Open full text only for the ads the user picks: one `get_ads` call with up to
   50 ids when it is listed. With media confirmed, call `get_media` once for the
   final selected ids across all domains, up to 500 per call.
6. Work through the domains in order. On any limit refusal follow the contract;
   stop rather than skip ahead, and report "processed N of M".

## Report

One row per domain: active and total ads with their status, first-discovery
trend, top markets, leading advertisers and example ads. A shared advertiser or
creative is an observed overlap, not proof of common ownership. Include
coverage, unavailable sections and spend.

Use `references/report-template.md` or the packaged renderer with
`references/report-template.html`; otherwise provide the complete report in
chat.
