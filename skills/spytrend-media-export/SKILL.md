---
name: spytrend-media-export
description: >-
  Collect the downloadable media of selected ads or creatives with Spytrend
  MCP data: image and video file links with thumbnails, gathered in batches of
  up to 500 per request from a database of 1B+ tracked Meta ads. Use when the
  user wants the actual creative files of the ads they found, needs a swipe
  file or a mood board of a niche, a competitor or a keyword, or asks to
  download the images and videos behind a search. Also use when the user
  mentions "download these creatives," "get the video files," "export the
  images," "build a swipe file," or "save the media of these ads." Not for
  finding or ranking ads (use keyword search or vertical intelligence first)
  or for metrics about a creative.
---

# Spytrend creative media export

Read `references/spytrend-contract.md` before making any data call.

## Trigger boundary

Use this skill when the user wants the image or video files of many ads or
creatives. Research questions go to the other skills; they fetch media only for
a few final picks.

## Inputs and preflight

- At least one of keyword, domain or vertical; optional ISO-2 country and
  inclusive concrete dates.
- `entity`: `ad` (default) or `creo`. `max_items`: 20, 100 or 500; default 100.
- Call `get_usage` once. Media is the paid delivery step: an ordinary ad costs
  1, a multilang-upload ad 50, a creative 10, plus 1 per search row. State the
  item cap and the worst-case spend, and wait for the user's confirmation.
  When `estimate_cost` is listed, estimate the final `get_media` call once.

## Workflow

1. Collect ids. For ads, call `search_ads` with the scope filters (`query`,
   `landing_domain`, `categories`, every market in one `countries` list,
   concrete dates), `dedupe=true` and `limit=20`; follow
   `pagination.next_cursor` until `max_items` ids are collected or no page is
   left. For creatives, call `search_creatives` with the same scope and an
   explicit limit, paging with its cursor. Keep server order.
2. Drop ids already opened with `get_ads` or `get_ad`: their media was
   delivered with the card.
3. Call `get_media` once with `entity_type` and all collected ids, up to 500 per
   call. Never split the list into small batches; more than 500 ids means
   consecutive calls of 500.
4. Read `failures`. A quota-limited item means stop and follow the contract; an
   unavailable item is reported, not retried. An unexamined tail may be
   requested once more only if the balance allows it.
5. Links may be issued for a limited time: download promptly. When a `url`
   returns an HTTP error, try its `fallback_urls` in order. Re-request only the
   ids that failed, in one call.

## Report

A table of id, advertiser, landing domain, media type and file or link, with
delivered, failed and skipped counts, the filters used and spend.

Use `references/report-template.md` or the packaged renderer with
`references/report-template.html`; otherwise provide the complete list in chat.
