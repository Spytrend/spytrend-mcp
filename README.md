# Spytrend MCP Server

[![Claude](https://img.shields.io/badge/Claude-Set%20up-1f1f1f?style=flat-square)](docs/quickstart.md#claude)
[![ChatGPT](https://img.shields.io/badge/ChatGPT-Set%20up-1f1f1f?style=flat-square)](docs/quickstart.md#chatgpt)
[![Cursor](https://img.shields.io/badge/Cursor-Set%20up-1f1f1f?style=flat-square)](docs/quickstart.md#cursor)
[![VS Code](https://img.shields.io/badge/VS%20Code-Set%20up-1f1f1f?style=flat-square)](docs/quickstart.md#vs-code)

**Spytrend is an advertising analytics platform.** This repository is the official home of its MCP
server: one URL, a browser sign-in, and your AI assistant works with Meta and TikTok advertising
data directly — ads, the images and videos behind them, advertisers, and whoever is running them.
There is nothing to install and no key to paste: the server runs on our side and you sign in with
your Spytrend account, the same one you use on the site. The connection works on every plan,
including the free one; usage is metered in tokens, and you pay for results, not for asking — a call
that returns nothing costs nothing. One ad is a single frame. Here you see everything a competitor
runs.

---

## What this repository is

This repository holds the public catalogue metadata for a server we host (see `server.json`), plus
setup instructions and recipes. The server itself is part of the Spytrend platform and its source
is not open. There is no package here to download and no code to run — connecting is a URL and a
sign-in button.

---

## Connect

**Endpoint**

```
https://mcp.spytrend.com/mcp
```

**Sign-in:** your Spytrend account, in the browser. No API key, no token to paste.

**Where to find it in your account:** Settings → AI / MCP, or the connection page at
<https://spytrend.com/mcp/?utm_source=github&utm_medium=repo&utm_campaign=mcp-launch>.

Three steps, whichever client you use:

1. Open your client's connector settings.
2. Add a remote MCP server and give it the URL above.
3. Sign in when the browser window opens, and start asking.

Per-client instructions: **[docs/quickstart.md](docs/quickstart.md)**.

One-click install: [![Install in VS Code](https://img.shields.io/badge/VS_Code-Install_Server-0098FF?style=flat-square&logo=visualstudiocode&logoColor=white)](https://insiders.vscode.dev/redirect/mcp/install?name=spytrend&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fmcp.spytrend.com%2Fmcp%22%7D)

<details>
<summary><b>Claude</b> — desktop, CLI and web</summary>

Add a custom connector in Settings → Connectors, paste the endpoint URL, and complete the sign-in
in the browser window that opens. Full walkthrough: [docs/quickstart.md#claude](docs/quickstart.md#claude).
</details>

<details>
<summary><b>ChatGPT</b></summary>

Add the endpoint as a connector in Settings, then sign in with your Spytrend account.
Full walkthrough: [docs/quickstart.md#chatgpt](docs/quickstart.md#chatgpt).
</details>

<details>
<summary><b>Cursor · Codex · VS Code</b></summary>

Add the endpoint above as a remote MCP server of type `streamable-http`, then sign in through the
browser when prompted. Full walkthrough: [docs/quickstart.md](docs/quickstart.md).
</details>

Any client that speaks Streamable HTTP will work — the four above are simply the ones we have
written up.

---

## What you get

**Search.** Ask what is being advertised in a market, a category or a country — by keyword, by
business category, by format, by run dates. Search the advertising material itself, too: the images
and videos a person actually sees.

**One record, in full.** Open a single ad, an advertiser, or the account behind a group of ads, and
get the whole record: the text, the material, the pages, the domains, the countries, the run dates.

**Rankings.** See what is newly picking up in a country, a category or an app — a starting point
when you have no specific competitor in mind.

**Folders and balance.** Save what you find to a folder and pull it back later. Check your balance,
for free, at any time.

**Autonomous agents.** An agent can register itself and start sampling the database before anyone
signs up: archive results, market-level rankings, ten rows a call, no media. Linking it to a
Spytrend account opens the rest. See [docs/quickstart.md](docs/quickstart.md#autonomous-agents).

---

## Everything a competitor runs

One ad is a single frame. Here you see the whole body of work: every ad, every video, every page,
every domain, every country and every run date, gathered into one record. Open the account behind
the advertising once and the whole picture is already assembled — you are not clicking through tabs
building it yourself.

Most services answer one question: *show me this ad.* This one answers a different question:
*who is running it, and what else are they running?*

---

## Tools

<!-- spytrend:tools:start -->
53 tools, generated from the live server card (https://mcp.spytrend.com/.well-known/mcp/server-card.json) — the authoritative list is `tools/list`.

| Tool | What it does | Cost |
|---|---|---|
| `add_to_favorites` | Save an ad or creative to a folder. | 1 MCP credit per ad including multilang, 10 per creative; already-saved items are free |
| `analyze_video` | Transcript, hook, beats, shot list, call to action and hashtags of one Instagram, TikTok or YouTube video. | 40 MCP credits per delivered analysis; cached results free |
| `budget_aggregates` | Modelled monthly ad budget of 1-3 sites: change, acceleration, country shares, spread over creatives. | 1 MCP credit |
| `compare_startups` | Side-by-side comparison of 2-4 companies: funding, revenue, team, traffic, ads. | Startups Business plan; 5 objects per company card |
| `download_instagram_video` | A direct file link of one Instagram Reel or post video by its link. | 5 MCP credits per delivered download link; cached results free |
| `download_youtube_video` | A direct file link of one YouTube video or Short by its link. | 10 MCP credits per delivered download link; cached results free |
| `enrich_startups` | Company cards for a list of up to 20 domains, per-item status. | Startups Business plan; 5 objects per company card |
| `find_competitors` | Direct competitors of a site: its saved paid analysis where it exists, otherwise rules and an AI judge; plus look-alike sites by site profile. | 1 MCP credit |
| `find_similar_ads` | Ads that re-use one creative. | 1 MCP credit per delivered row |
| `find_similar_creatives` | Creatives visually close to a given one. | 1 MCP credit per delivered row |
| `find_similar_webmasters` | Accounts whose footprint resembles a given one. | 1 MCP credit per delivered row |
| `get_ad` | Full ad and media. Multilang: primary creative and all available slides; unavailable primary media is not charged. | 50 MCP credits per multilang-upload ad per new call (all returned slides included); 1 per ordinary ad; 10 per TikTok ad |
| `get_ad_video_transcript` | The spoken text of an ad's video by ad or creative id, optionally translated. | 0 MCP credits; $0.10 from the dollar balance per new transcript or translation language |
| `get_ads` | Up to 50 ads by id in one call, each exactly as get_ad returns it; a missing id fails alone. | the sum of the get_ad prices of the delivered ads |
| `get_ads_analytics` | Get bounded Meta-only totals and status, country, category, domain, advertiser and account breakdowns for an ad selection. | Pro+; 1 MCP credit per delivered row |
| `get_advertiser` | One advertiser page in full: volume, geos, categories, recent creatives. | 1 MCP credit per delivered row |
| `get_creative` | One creative in full, with the ads and advertisers re-using it. | 1 MCP credit per delivered row |
| `get_creative_family_monthly_share` | Monthly shares of a category's top creative families per country beside the same months a year earlier. | 1 MCP credit |
| `get_influencer` | One creator card from the directory: audience, activity, country, niche; optionally recent videos/posts. No contacts. | 1 MCP credit; +1 with include_content |
| `get_instagram_video_markup` | Summary, keywords, brands, on-screen text and scenes of one Instagram video. | 5 MCP credits per delivered markup; cached results free |
| `get_investor` | One investor card with optional rounds, holdings, funds, links or filings. | Startups Business plan; 1 object per card or row |
| `get_media` | The image or video behind an ad or creative. Multilang ads use the same primary creative and full carousel as get_ad. | 50 MCP credits per multilang-upload ad per new call (all returned slides included); 1 per ordinary ad; 10 per creative |
| `get_shop` | One site in full: traffic estimate, commerce stack, advertising rollup. | 1 MCP credit |
| `get_startup` | One company card by domain, with optional public team and similar companies. | Startups Business plan; 5 objects per card, 1 per included row |
| `get_startup_ads` | Meta and TikTok ads of Startups catalog companies, or of one company by domain. | Startups Business plan; 1 object per ad |
| `get_startup_ads_growth` | Funding volume, investor activity and ad launches around funding rounds. | Startups Business plan; 1 object per row |
| `get_trends` | Aggregated rankings by country, advertiser, account, app, destination domain or launch acceleration. | 1 MCP credit per delivered row |
| `get_usage` | MCP credits left this period and what the plan allows. | free |
| `get_webmaster` | One account in full: domains, pages, tracking ids, destinations. | 1 MCP credit per delivered row |
| `get_webmaster_similarity_facets` | What two accounts actually share: domains, pages, tracking ids, geos. | 1 MCP credit per delivered row |
| `list_favorites` | What is saved, by folder. | free |
| `lookup_startup` | Find a company outside the catalog by name or domain. | Startups Business plan; 1 object per found company |
| `search_ads` | Find ads by keyword, country, category, status, advertiser, destination domain or exact creative match. | 1 MCP credit per delivered row |
| `search_advertisers` | Find advertiser pages by name, category, country or volume. | 1 MCP credit per delivered row |
| `search_content` | Find short-video content ideas (Reels, TikTok, Shorts) by meaning, with engagement numbers. | 1 MCP credit per delivered row |
| `search_creatives` | Find unique creatives and how widely each one is re-used across advertisers. | 1 MCP credit per delivered row |
| `search_funding_rounds` | Funding rounds by country, category, round type, amount and date. | Startups Business plan; 1 object per row |
| `search_hubs` | Browse where ads send traffic, grouped by destination type. | catalog free; 1 MCP credit per profile row |
| `search_influencers` | Find YouTube channels and Instagram accounts by country, niche, audience size and activity. No contacts. | 1 MCP credit per row with statistics |
| `search_investors` | Investors by name and by the rounds they joined; facets and summaries. | Startups Business plan; 1 object per row |
| `search_products` | Find the products ads lead to, with each product's own ad counts, launch dates and shop. | 1 MCP credit per delivered row |
| `search_shops` | Find online shops (the /shops catalogue) by country, active ads, traffic and growth, with commerce signals. | 1 MCP credit per delivered row |
| `search_startup_news` | Startup news by keyword, company, event type and date. | Startups Business plan; 1 object per row |
| `search_startups` | Funded companies by sector, country, stage, funding, traffic and investor; facets and summaries. | Startups Business plan; 1 object per row |
| `search_webmasters` | Find the account behind a group of ads by its domains, pages or tracking ids. | 1 MCP credit per delivered row |
| `transcribe_instagram_video` | The spoken text of one Instagram video by its link, with language and timed subtitles. | 20 MCP credits per delivered transcript; cached results free |
| `transcribe_tiktok_video` | The spoken text of one TikTok video by its link, with language and timed subtitles. | 20 MCP credits per delivered transcript; cached results free |
| `transcribe_youtube_video` | The spoken text of one YouTube video or Short by its link. | 10 MCP credits per delivered transcript; cached results free |
| `accept_pricing_terms` | Show the MCP pricing terms and record the account's consent once the user agrees. | free |
| `estimate_cost` | What a tool call would charge and what remains, before making it. | free |
| `get_web2app_market` | Web2App funnels market: categories, brands and the week's funnels (annual Web2App plan). | 1 token per call |
| `search_affiliate_offers` | Nutra and crypto affiliate offers with their ads (annual Nutra / Crypto plan). | 1 token per delivered row |
| `get_affiliate_celebrities` | Celebrities nutra and crypto landing pages use, with their ads and sites (annual Nutra / Crypto plan). | 1 token per call |
<!-- spytrend:tools:end -->

> A page returns 20 rows unless you ask for more, and never more than 200. You are charged for rows
> actually delivered — a short page refunds the difference automatically. The TikTok corpus
> (`source=tiktok`, Pro plan and above) is priced separately at 100 tokens per delivered row.

Each tool with its *use when* / *do not use* guidance, its return shape and an example request:
**[docs/tools.md](docs/tools.md)**.

**One word explained.** In this product, a *webmaster* is the company or person behind a group of
ads: one account running many ads across different pages, domains and countries. The tool names keep
the original word; the descriptions do not depend on it.

---

## Skills

Ready-made workflows for Claude Code and Codex live in [skills/](skills/): map a vertical,
profile an advertiser or the account behind a group of ads, review a website, search by keyword,
discover shops. Each skill is a plain folder — copy it into your assistant's skills directory and ask
in plain language; the skill decides which tools to call and renders a report. Install steps and the
shared contract: [skills/README.md](skills/README.md).

One-command install: `/plugin marketplace add Spytrend/spytrend-mcp` then `/plugin install spytrend-mcp-skills@spytrend-mcp` for Claude Code; `npx skills add Spytrend/spytrend-mcp` for Claude Code, Codex, Cursor, Copilot, Gemini CLI and 70+ more.

---

## Scenario adapters

Smaller stdio adapters over this same hosted server, each exposing one research scenario with
its own tool names. Use them when an assistant should only see one slice of the catalog.

- [facebook-ads-library-mcp](https://github.com/Spytrend/facebook-ads-library-mcp) — Meta / Facebook ads library search, source pinned to Meta.
- [tiktok-ads-library-mcp](https://github.com/Spytrend/tiktok-ads-library-mcp) — TikTok ad research, source pinned to TikTok (Pro plan).
- [competitor-ads-mcp](https://github.com/Spytrend/competitor-ads-mcp) — Competitor domain research: all Meta ads linking to it, related creatives, site traffic and ad footprint.

All adapters connect to `https://mcp.spytrend.com/mcp` and share the same account, plan and tokens.

---

## Community

Built by the community — not maintained by the Spytrend team:

- [dvygolov/spytrend-cli](https://github.com/dvygolov/spytrend-cli) by Daniel Vygolov — a standalone
  Python CLI and a drop-in agent skill that call this server over Streamable HTTP with OAuth2
  client credentials, for agents and scripts that run without an MCP host.

Built something on top of Spytrend MCP? Open an issue with a link and we will add it here.

---

## Recipes

These are the things people ask their assistant on day one. Type the request in your own words — the
assistant picks the tools.

| Recipe | What you ask for |
|---|---|
| [Find who else is advertising in your market](examples/find-competitors.md) | Who is advertising in your space right now, and what are they running |
| [Match to a business type](examples/by-business-type.md) | Advertising from businesses like yours — no competitor names needed |
| [Top ads in one market](examples/top-of-niche.md) | What is running in a category, sorted by how long it has been up |
| [What's running right now in an industry](examples/running-now.md) | What is new and picking up, and what has been running for a while |

---

## Credits and plans

Usage is metered in **tokens**, from one balance. **You pay for results, not for asking:** a call
that returns nothing costs nothing, and a page shorter than you asked for refunds the difference.

- One delivered row or record — **1 token**. That covers a row of search results, a row of rankings,
  and an advertiser, account, destination or creative opened in full.
- Downloading the material itself — **1 token** for an ad, **10** for a creative.
- The TikTok corpus (`source=tiktok`, Pro and above) — **100 tokens** per delivered row.
- Checking your balance, listing your folders, and the catalogue of destinations — **free**.

The free Starter plan comes with **500 tokens, and they do not expire**. Every paid plan comes with
**40,000 tokens a month** — about 2,000 default-sized searches. Enterprise limits are set with
support.

The connection works on every plan, including the free one. **On the free Starter plan results are
limited to the archive — nothing from the last 90 days.** Fresh advertising is what the paid plans
provide; it is the same boundary as the free tier on the site. Your assistant can always ask
`get_usage` — it is free and it answers from the server itself. Current pricing:
<https://spytrend.com/pricing/?utm_source=github&utm_medium=repo&utm_campaign=mcp-launch>

Details, along with what the assistant sees when the balance runs out:
**[docs/limits.md](docs/limits.md)**.

---

## Documentation

| File | What is in it |
|---|---|
| [docs/quickstart.md](docs/quickstart.md) | Connecting in five minutes, per client |
| [docs/tools.md](docs/tools.md) | Every tool: what it does, when to use it, when not to, what comes back |
| [docs/limits.md](docs/limits.md) | Credits, limits, plans, and what an error looks like |
| [examples/](examples/) | Four recipes: what to ask, what comes back, how to read it |
| [skills/](skills/) | Ready-made workflows for Claude Code and Codex, with install steps and the shared contract |
| [server.json](server.json) | Catalogue metadata, published to the official MCP registry |
| [llms.txt](llms.txt) | A short machine-readable map of this connection for AI assistants |

---

## Support

Questions about connecting, access or your account: <https://spytrend.com/contact/>

Something wrong in this repository — a broken link, an instruction that does not match what you see
on screen: open an issue.

Security reports go through a separate route, never through issues: see [SECURITY.md](SECURITY.md).

---

## License

MIT — see [LICENSE](LICENSE). The licence covers the contents of this repository: documentation,
metadata and examples. The server itself is part of the Spytrend platform.
