# Tools

Every tool below is written the same way: what it does, when to use it, when **not** to use it, what
comes back, and an example of the kind of request that leads to it.

You never call these by name. You ask your assistant a question in your own words and it picks the
tool. The reference is here so you know what is possible — and so your assistant has something
precise to work from.

**One word explained before we start.** In this product, a *webmaster* is the company or person
behind a group of ads: one account running many ads across different pages, domains and countries.
The tool names keep the original word; the descriptions do not depend on it.

> Every tool the server exposes is listed in the generated table at the end of this page. Costs are given per tool; `get_usage` is
> free and always answers from the server itself, so it is the one place that cannot go stale.

**Contents**

- Search — [`search_ads`](#search_ads) · [`search_creatives`](#search_creatives) · [`search_advertisers`](#search_advertisers) · [`search_webmasters`](#search_webmasters) · [`search_hubs`](#search_hubs) · [`search_shops`](#search_shops)
- One record in full — [`get_ad`](#get_ad) · [`get_advertiser`](#get_advertiser) · [`get_webmaster`](#get_webmaster) · [`get_creative`](#get_creative) · [`get_shop`](#get_shop) · [`get_media`](#get_media)
- Rankings — [`get_trends`](#get_trends) · [`get_ads_analytics`](#get_ads_analytics)
- Look-alikes — [`find_similar_ads`](#find_similar_ads) · [`find_similar_creatives`](#find_similar_creatives) · [`find_similar_webmasters`](#find_similar_webmasters) · [`get_webmaster_similarity_facets`](#get_webmaster_similarity_facets)
- Folders and balance — [`add_to_favorites`](#add_to_favorites) · [`list_favorites`](#list_favorites) · [`get_usage`](#get_usage)

---

## Search

### `search_ads`

**What it does.** Searches Meta and TikTok ads by keyword, country, business category, format and
run dates.

**Use when** the user asks what is being advertised in a market, a category or a country, or by a
named brand — or wants to explore a category without knowing a single competitor yet.

**Do not use** when the user already has one ad and wants its full record; that is
[`get_ad`](#get_ad). Or when the question is about the image or video itself rather than the
placement; that is [`search_creatives`](#search_creatives).

**What comes back.** A list of matching ads. For each: its text, the material behind it, who is
advertising, the countries it runs in and the dates it has been running. Enough to decide which ones
are worth opening in full.

**Example request**

> Show me what is being advertised for online language courses in Poland this month.

**Cost.** 1 token per row returned. A page is 20 rows unless you ask for more (200 maximum), and a short page refunds the difference. Ask for five and you pay five.

---

### `search_creatives`

**What it does.** Searches the advertising material itself — the images and videos a person actually
sees — by category, country and format.

**Use when** the question is about the material rather than the placement: which images and videos
are running in a market, and which ones are run again most often.

**Do not use** when the question is about who advertises or where the traffic goes; that is
[`search_ads`](#search_ads) or [`search_advertisers`](#search_advertisers).

**What comes back.** A list of the images and videos running in the market you asked about, with
where each one ran and how often it has been run again.

**Example request**

> What images and videos are running for fitness apps in Italy? Give me the ones that keep getting
> run again.

**Cost.** 1 token per row returned. Downloading a file is a separate step — see [`get_media`](#get_media).

---

### `search_advertisers`

**What it does.** Finds advertisers by name, domain, country or business category.

**Use when** the user names a brand, a company or a site and wants to know whether and how it
advertises.

**Do not use** when the user wants the wider network behind a group of ads rather than one named
advertiser; that is [`search_webmasters`](#search_webmasters).

**What comes back.** Matching advertisers with their pages, the countries they advertise in and the
business categories they fall under.

**Example request**

> Does Acme Furniture advertise anywhere outside the UK? Show me what I can find on them.

**Cost.** 1 token per row returned.

---

### `search_webmasters`

**What it does.** Finds the company or person behind a group of ads — one account running many ads
across pages, domains and countries at once.

**Use when** the user asks who is behind a set of ads, wants the whole operation rather than one
placement, or is mapping who is active in a market.

**Do not use** when a single named brand is the subject; use
[`search_advertisers`](#search_advertisers).

**What comes back.** The accounts running ads in the market you asked about.

**Example request**

> Who is behind the ads for solar panel installation in Spain? I want the accounts behind them, not
> the individual ads.

**Cost.** 1 token per row returned.

---

### `search_hubs`

**What it does.** Explores where advertising sends people, grouped by destination — social
platforms, app stores, marketplaces, shops and other places a link can land.

**Use when** the question is about the destination rather than the ad: which shops or app listings
a market advertises towards, or which profiles on a given platform are being promoted.

**Do not use** to find the ads themselves; that is [`search_ads`](#search_ads). Or when you already
know the domain and want its traffic picture; that is [`search_shops`](#search_shops).

**What comes back.** Asked without a destination, the catalogue itself: what kinds of destination
exist and what they are called. Asked with one, the profiles inside it, filtered by name, business
category and country.

**Example request**

> Which Telegram channels are being advertised for crypto education in Brazil?

**Cost.** The catalogue of destinations is free. Profiles inside a destination cost 1 token per row.

---

### `search_shops`

**What it does.** Looks up domains as traffic surfaces — how much traffic a site gets in a month,
where it comes from, and how much confidence the estimate deserves.

**Use when** you have a domain or want to compare several, and the question is about the site rather
than the advertising that points at it.

**Do not use** for the ads that lead to a site; that is [`search_ads`](#search_ads) with the landing
domain. A row here is a domain, and a domain is not always a company or a product.

**What comes back.** For each domain: a monthly visit estimate, when it was measured, where the
traffic comes from, and flags saying how reliable that estimate is — small sites and sparse data are
marked as such rather than being quietly rounded.

**Example request**

> Compare the traffic of these three online pharmacies and tell me which estimates are solid.

**Cost.** 1 token per row returned.

**A note on the numbers.** Monthly visits are estimates, not measurements taken from the sites themselves. Treat them as a scale, not a meter reading — the reliability flags in the answer are
there to be read.

---

## One record in full

### `get_ad`

**What it does.** Returns the full record of one ad: its text, its image or video, the advertiser,
the countries, the run dates and the page it sends people to.

**Use when** an ad has already been found and the user wants its details, or asks a follow-up about
a specific ad from a previous answer.

**Do not use** to browse or compare; searching many ads is [`search_ads`](#search_ads).

**What comes back.** One ad, complete: the text as written, the material behind it, who is paying
for it, where it runs, how long it has been up and where it sends people.

**Example request**

> Tell me everything about the second ad in that list — where it runs and where it sends people.

**Cost.** 1 token. The ad's material comes with the record.

---

### `get_advertiser`

**What it does.** Returns one advertiser in full: their pages, the countries they advertise in and
the business categories they fall under.

**Use when** the user wants a profile of one named advertiser, or is preparing a summary about a
specific company.

**Do not use** to find advertisers you do not know yet; that is
[`search_advertisers`](#search_advertisers).

**What comes back.** One advertiser, assembled: their pages, which countries their advertising
reaches, and which categories they fall under.

**Example request**

> Give me a profile of that advertiser — which countries, which categories.

**Cost.** 1 token.

---

### `get_webmaster`

**What it does.** Returns everything the company or person behind a group of ads runs: all their
ads, videos, pages, domains, countries and run dates in a single record.

**Use when** the user wants the full picture behind whoever is running the ads, rather than
individual placements. This is the natural follow-up to
[`search_webmasters`](#search_webmasters).

**Do not use** when only one specific ad or one named advertiser is in question.

**What comes back.** The whole body of work in one record: every ad, every video, every page, every
domain, every country and every run date. This is the tool behind *everything a competitor runs* —
you open the account once and the picture is already assembled.

**Example request**

> Take the one running the most ads of those three and show me everything they run — pages,
> domains, countries, and how long each ad has been up.

**Cost.** 1 token, however much the account turns out to run.

---

### `get_creative`

**What it does.** Returns the record of one image or video used in advertising: where it ran and how
often it was run again.

**Use when** the user is working with a specific image or video and wants its record.

**Do not use** to browse material across a market; that is
[`search_creatives`](#search_creatives).

**What comes back.** One image or video: which countries it ran in, the dates, and how many times it
has been put back into rotation.

**Example request**

> That third video — where has it run, and how many times has it been run again?

**Cost.** 1 token.

---

### `get_media`

**What it does.** Downloads the image or video file itself. **Costs 10 credits for an image or video
file, and 1 credit for an ad.**

**Use when** the user explicitly asks to download, save or work with the file.

**Do not use** when the user only wants to know where the material ran — the record from
[`get_creative`](#get_creative) answers that without spending credits.

**What comes back.** The file.

**Example request**

> Download those two videos so I can put them in the deck.

**Cost.** 1 token per ad, 10 per creative. Check your balance first if you are about to work through a batch.

---

### `get_shop`

**What it does.** Returns one domain's full profile.

**Use when** a domain from [`search_shops`](#search_shops) is worth a closer look — its traffic
history, sources and the rest of the record.

**Do not use** to discover domains you do not know yet; that is
[`search_shops`](#search_shops).

**What comes back.** The domain's record: the monthly visit estimate and when it was taken, traffic
sources, history and the reliability flags that go with them.

**Example request**

> Give me the full picture for this shop's domain, including how its traffic moved this year.

**Cost.** 1 token.

---

## Rankings

### `get_trends`

**What it does.** Returns rankings for a country, category or app, including what is newly picking
up.

**Use when** the user asks what is rising, what is new in a category or a country, or wants a
starting point without a specific competitor in mind.

**Do not use** for the history of one known advertiser; that is
[`get_advertiser`](#get_advertiser) or [`get_webmaster`](#get_webmaster).

**What comes back.** Rankings for whatever you scoped it to, with what has recently started picking
up called out separately.

**Example request**

> What is picking up in advertising for meal delivery in France right now?

**Cost.** 1 token per row of rankings returned.

**One thing this is not.** A ranking is a ranking. It says what is running and what is rising. It
does not say what is profitable and it does not recommend what you should run — that call is yours.

---

### `get_ads_analytics`

**What it does.** Takes the same filters you would use to search ads and, instead of the ads,
returns the shape of that selection: how many there are, and how they break down by status,
country, business category, destination domain, advertiser and account.

**Use when** the question is about a market rather than about particular ads — "how much of this
is still running", "which countries does this category go to", "who are the biggest destinations
here". One call answers what would otherwise take pagination and counting by hand.

**Do not use** to list the ads themselves — that is [`search_ads`](#search_ads) with the same
filters. And do not use it on the free tier: this is a Pro-or-higher surface.

**What comes back.** A total, a displayable total, and up to twenty rows per section, each row
tagged with which breakdown it belongs to. Sections say whether they are complete or truncated.

**Two things the numbers mean literally.** A total that comes back empty with a *pending* or
*unavailable* status is **not zero** — it means the count did not settle in time; re-issue the
same call after the wait it names. A real zero arrives as the number 0 with an *exact* status.
And only the status breakdown drops its own filter; every other section describes the same
filtered selection you asked for.

**Example request**

> Of the gambling ads running in Brazil this month, how many are still active, and where do they
> send people?

**Cost.** 1 token per delivered breakdown row. A response that comes back pending or failed
refunds what it reserved.

---

## Look-alikes

These four answer "find me more like this one". They tell you **what** they found and how strong the
match is; how the comparison is made is not part of the answer.

### `find_similar_ads`

**What it does.** Finds other ads carrying the same material as an ad you already have.

**Use when** you have one ad and want to know who else is running the same image or video, and
where.

**Do not use** to search a market from scratch; that is [`search_ads`](#search_ads).

**What comes back.** A list of ads built on the same material, with who runs each one, the countries
and the run dates.

**Example request**

> Who else is running this exact video, and in which countries?

**Cost.** 1 token per row returned.

---

### `find_similar_creatives`

**What it does.** Finds images and videos that look the same as one you already have.

**Use when** you want the family a creative belongs to: the same visual reworked, recut or
re-uploaded.

**Do not use** to browse the material in a market; that is
[`search_creatives`](#search_creatives).

**What comes back.** A list of matching images and videos with where each one ran.

**Example request**

> Find every version of this creative that is running anywhere.

**Cost.** 1 token per row returned.

---

### `find_similar_webmasters`

**What it does.** Finds accounts that advertise like one you already have.

**Use when** you have found one operator worth watching and want the others working the same way.

**Do not use** as a first step — you need a starting account, which comes from
[`search_webmasters`](#search_webmasters).

**What comes back.** A list of accounts with what makes each one comparable.

**Example request**

> This account looks interesting. Who else operates like it?

**Cost.** 1 token per row returned.

---

### `get_webmaster_similarity_facets`

**What it does.** Shows on what grounds accounts can be compared to a given one, and how many
matches each ground would produce — before you ask for the list itself.

**Use when** you want to narrow the comparison before spending anything on results.

**Do not use** to get the accounts themselves; that is
[`find_similar_webmasters`](#find_similar_webmasters).

**What comes back.** The available grounds for comparison with a count against each.

**Example request**

> On what grounds could I compare other accounts to this one, and how many would each give?

**Cost.** Free.

---

## Folders and balance

### `add_to_favorites`

**What it does.** Saves an ad, an image or video, an advertiser or an account to a folder.

**Use when** the user says to keep, save or come back to something later.

**Do not use** as a substitute for returning the answer. Saving is *in addition* to answering, not
instead of it.

**What comes back.** Confirmation of what was saved and where.

**Example request**

> Save the ten most interesting of those to a folder called Q4 research.

**Cost.** 1 token for an ad, 10 for a creative — the same as downloading its material, because saving it fetches it. Saving anything else is free.

---

### `list_favorites`

**What it does.** Returns what is in your folders.

**Use when** the user refers to something they saved earlier, or wants to work through a saved set.

**Do not use** to search the whole platform — folders hold only what was saved.

**What comes back.** The contents of your folders.

**Example request**

> What is in my Q4 research folder? Walk me through it.

**Cost.** Free.

---

### `get_usage`

**What it does.** Shows how many credits are left.

**Use when** the user asks about their limit, or before a large batch of downloads.

**Do not use** before every single call — it is a check, not a routine step.

**What comes back.** Your plan, your balance and what each kind of call costs.

**Example request**

> How many tokens do I have left?

**Cost.** Free. Checking your balance never costs anything.

---

## If a tool is not doing what you expect

Ask your assistant to tell you which tool it used and what it passed. Most surprises come down to a
question that could be read two ways — "show me their ads" can mean the placements or the images and
videos inside them, and the two live in different tools.

Anything that looks like a genuine fault: <https://spytrend.com/contact/>.

---

<!-- spytrend:tools:start -->
## Full tool list (generated)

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
