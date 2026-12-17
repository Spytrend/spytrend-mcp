---
name: spytrend-keyword-search
description: >-
  Search and analyze ads matching a keyword or phrase with Spytrend MCP data,
  with country breakdowns and exact creative-reuse ranking inside the selection,
  from a database of 1B+ tracked Meta ads. Works like an ad library search by
  text when the user does not know who runs the ads. Use when the user wants to
  find ads mentioning a product, brand, slogan or offer, pull ad examples for a
  topic, or measure how many ads use a phrase by market. Also use when the user
  mentions "facebook ads spy," "ad spy," "find ads with the word X," "ads
  mentioning a brand," "search the ad library for a phrase," "ad examples for a
  topic," "which ads use this slogan," "how many ads mention X," "break ads for
  this query down by country," or "which creatives repeat across these ads." Not
  for a whole vertical (use spytrend-vertical-intel), a known advertiser (use
  spytrend-advertiser-overview) or a known domain (use spytrend-website-review).
when_to_use: >-
  Триггеры на русском: «найди объявления со словом…», «покажи рекламу, где
  упоминается…», «поиск по библиотеке рекламы по ключу», «есть ли реклама с этим
  слоганом», «какие объявления упоминают мой бренд», «разбей объявления по
  странам», «какие креативы повторяются по этому ключу». Мультиязычные:
  «biblioteca de anúncios» (PT), «buscar anuncios por palabra clave» (ES),
  «広告ライブラリで検索» (JA), «meta ad library search» (EN/ID). Спай-триггеры: «спай
  рекламы по ключу», «espiar anuncios» (ES).
---

# Spytrend keyword advertising search

Read `references/spytrend-contract.md` before making any data call.

## Scope and preflight

- Required: keyword or short phrase.
- Optional: country, vertical and inclusive concrete dates.
- Ask whether the search is worldwide or country-specific when that choice is
  absent and materially affects the answer.
- Call `get_usage` once, present maximum row depth and keep media off by default.

## Workflow

1. Call `search_ads` with the exact query, selected filters and an explicit small
   limit. Pass every selected market in one `countries` list. Keep response
   order and date axis. Spelling variants of the query are separate calls: list
   them first and stop once the answer is clear.
2. When a market breakdown is requested, bound the selection first: a free-text
   query needs concrete `date_from`/`date_to` (a week or two is enough) on top of
   the country. An open-ended text selection does not settle — its sections stay
   `ready=false` no matter how many times the call is re-issued, and the advertised
   `retry_after_seconds` will not change that. Say that the window was added and
   why. Then call `get_ads_analytics` with the same
   query/country/category/date filters and an explicit
   `max_items_per_section`. If that tool is disabled or the account cannot use
   it, continue with the bounded ad rows and report the returned access state.
3. For each analytics section, read its own `status`, `ready`,
   `available_count`, `returned_count` and `truncated`. A section's
   `available_count` is bounded section inventory, not market breadth. Market
   breadth comes only from `total` with `total_status`.
4. When analytics return `pending=true`, wait `retry_after_seconds` before
   re-issuing the identical call, at most three times; never poll sooner. Then
   render ready sections and their coverage. Do not paid-poll after a response
   has delivered rows.
5. Use one-row counter calls only for explicitly requested exact slices and name
   the total status. Missing or unavailable is not zero.
6. For creative reuse inside the selected filters, use the server's selection
   reuse ordering and the response field that counts ads in that selection. Keep
   lifetime reuse as a separate labeled value when returned.
7. A representative ad is one example placement from a creative group; its copy
   and destination do not describe every ad in that group.
8. The ad rows already carry the card fields. Open full text only for the ads
   the user picks: one `get_ads` call with up to 50 ids when it is listed,
   `get_ad` for one or two.
9. With media confirmation, call `get_media` once for only the representative
   ads the user selected, skipping ads already opened. Do not fetch broad
   creative media automatically.

## Report

Show exact filters, axis, total status, returned rows, truncation, advertisers,
networks, destinations and top reused creative groups in the selection. State
which analytics sections were returned and which were unavailable. Do not call a
bounded item count a market total.

Use `references/report-template.md` or the packaged renderer with
`references/report-template.html`; otherwise provide the full report in chat.
