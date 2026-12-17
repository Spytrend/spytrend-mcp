---
name: spytrend-startup-research
description: >-
  Research funded companies with Spytrend Startups data: a company profile with
  funding rounds, revenue and valuation figures, team size, website traffic and
  ads; a side-by-side comparison of 2 to 4 companies; and a lookup for a company
  the catalog does not show yet. Requires the Startups Business plan; billed in Startups objects, priced with the free
  estimate_cost before every paid call. Use when the user names a startup or a
  company domain and wants its funding, investors, traction or ads, or wants
  companies compared. Triggers: "profile this startup", "how much has X
  raised", "compare these startups"; RU «профиль стартапа», «сравни стартапы».
  Not for advertising research without a company
  in mind (use spytrend-vertical-intel) and not for one website's traffic and
  ads alone (use spytrend-website-review).
---

# Spytrend startup research

Read `references/spytrend-contract.md` before making any data call. The rules
below add what is specific to the Startups tools.

## Access and cost

- The Startups tools require the Startups Business plan. The Startups Trial and
  PRO plans do not include AI-agent access. A `startups_mcp_required` refusal is
  a plan matter: tell the user and stop; do not retry.
- Startups calls are billed in Startups objects, not advertising tokens:
  1 returned row = 1 object, a company card = 5 objects. The subscription has a
  monthly allowance shared by all its seats.
- Start with `get_usage` as the connection preflight. It does not show the
  Startups allowance; `estimate_cost` and every Startups response do.
- Before every paid Startups call, call `estimate_cost` (free) with exactly the
  tool name and arguments you are about to send. Tell the user the maximum
  objects it will charge and the objects remaining, and wait for confirmation
  when the user has not already agreed to that spend.
- After each call, report `objects_charged` and `objects_remaining` from the
  response. Sum the charged objects of this run for the spend line.
- At most 20 results per call. Page only when the user asks; never fire pages
  back to back. `startups_rate_limited` and `pagination_paused` carry
  `retry_after_seconds`: report the wait, do not loop.

## Inputs

- `mode` is one of `profile`, `compare` or `lookup`.
- `company` is a company name, domain or website URL (profile, lookup).
- `companies` is a comma-separated list of 2 to 4 domains (compare).
- `country` is an optional ISO-2 code that narrows a lookup or a name search.
- `include_people` defaults to `false`. Team members are public,
  privacy-filtered records; never present them as contacts and never guess an
  email or phone number.

## Workflow

### Profile one company

1. A domain or URL goes straight to step 2. A name goes first to
   `search_startups` with `q`, the optional `country` and `limit` 5 (estimate
   first). Present the candidates and let the user pick when more than one
   matches. When nothing matches, follow "Find a company outside the catalog".
2. Estimate, then call `get_startup` with the `domain`. Add `include=["people"]`
   only when `include_people` is `true`, and keep `limit` small.
3. Optional, each after its own estimate and only when the user wants it:
   `search_startup_news` with the `domain` and a small `limit` for recent
   events; `get_startup_ads` with the `domain`, `source` meta or tiktok and a
   small `limit` for the company's ads.

### Compare 2 to 4 companies

1. Normalize the list to 2 to 4 distinct domains; duplicates are compared once.
   Ask the user to cut a longer list.
2. Estimate, then call `compare_startups` with `domains` in the user's order.
   Add `include_cards=true` only when full cards are needed; it costs nothing
   extra.
3. Render field by field in the order of `domains`. Show each value with its
   status: `known`, `unknown` or `card_unavailable`, and the quality label when
   one is present (reported or estimate). Name a leader only where the response
   names `highest`; otherwise say that no company leads on that field.

### Investor questions about a company

1. Cover traffic growth alongside ads, new markets after a round, activity after funding, one product versus experiments, similar companies scaling with less funding, and observable commercial progress.
2. Resolve the company with the profile workflow. Call `estimate_cost` before every paid call.
3. Read `get_startup`: `history` for monthly visits, `ad_geo_history` for monthly Meta ad launches and countries, `rounds` for funding, and `news` for events. Add `include=["similar"]` when comparing similar companies.
4. Compare equal windows: the 3 months before the round month versus the round month and the 2 months after. Identify missing months; do not treat them as zero.
5. Match the evidence to the question:
   - Compare monthly visits with new Meta ads per month for traffic alongside ads.
   - Compare ad countries across the windows and list newly observed countries for new markets.
   - Compare ad launches across the windows for activity after funding.
   - Use `get_startup_ads` to inspect the company’s creatives and landing pages for one product versus experiments; treat the interpretation as a conclusion.
   - Compare similar companies’ total funding, last round, and current Meta ads; use comparable histories before concluding that one scales faster.
   - Summarize traffic, monthly ad launches, ARR with its quality label, rounds with sources, and news for commercial progress.
6. Separate observed facts, estimates, and conclusions. Preserve quality labels and make uncertainty explicit.
7. Do not equate ad counts with budgets, long-running ads with profit, or shared pixels or pages with common ownership. Do not claim funding caused later ads or traffic. Treat missing figures as unknown, never zero. Give no investment advice.

### Find a company outside the catalog

1. Estimate, then call `lookup_startup` with `q` and the optional `country`.
   The answer can take about 30 seconds.
2. Read `status`:
   - `visible`: the company is already in the catalog under `domain`; open it
     with the profile workflow.
   - `found`: a new company; its row is in `company`.
   - `collecting`: its profile is being assembled; tell the user to retry
     later. Do not poll.
   - `ambiguous`: show the candidates in `options` and ask which one is meant.
   - `not_found`: say so and give `retry_at` when present.
   - `unavailable`: report it; do not retry in a loop.

## Reading the numbers

- A missing figure is unknown, never zero. Write "unknown"; never fill a gap
  with 0 or with a number from memory.
- A round amount describes the whole round, not one investor's cheque.
- Reported figures and estimates are different measures; keep the quality label
  beside every revenue, ARR or valuation value.
- Website traffic is a monthly estimate, not a measurement.
- Ads appearing before or after a funding round is a correlation, not proof that
  one caused the other.

## Report

Show the mode, the companies covered, each section's coverage (returned rows,
`has_more`, unknown or unavailable values), and the spend in Startups objects.
A company card is a record of the catalog, not a verdict on the company; give
no investment advice.

Use `references/report-template.md` or the packaged renderer with
`references/report-template.html`; otherwise provide the complete result in
chat.
