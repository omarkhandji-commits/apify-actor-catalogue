---
title: "Product Hunt Leaderboard Scraper - Daily Launches, Upvotes"
description: "Search Product Hunt launches by day or topic. Compare maker links, taglines, scores, votes and available rankings. Launch-day votes need a separate source field. Monitor mode tracks new launches. $1 per 1,000 launches + $0.001 per run + supplier fees. Monitoring adds $0.006 per check."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Product Hunt Leaderboard Scraper - Daily Launches, Upvotes

Search Product Hunt launches by day or topic. Compare maker links, taglines, scores, votes and available rankings. Launch-day votes need a separate source field. Monitor mode tracks new launches. $1 per 1,000 launches + $0.001 per run + supplier fees. Monitoring adds $0.006 per check.

**Run it on Apify:** [https://apify.com/om_kh/product-hunt-scraper](https://apify.com/om_kh/product-hunt-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

[Check an existing JSON export](../read-results.html#product-hunt-scraper) in your browser. The original file stays unchanged.

## Reading incomplete results

Read votesCount as the reported vote count. launchDayScore is a separate score. Only launchDayVotes identifies votes specifically on launch day. dailyRank, weeklyRank and monthlyRank are shown for periods supplied. No period is inferred from another.

The optional `resultNote` explains a missing value or a different row type. A blank value is not proof of zero. Existing columns and the original export remain available.

## Compare launches on the same leaderboard

Check the rank period before comparing. Launch-day votes did not appear in our sample. A general score is not a verified launch-day total.

**Key results**

**Title** (`title`) · **Tagline** (`tagline`) · **Daily rank** (`dailyRank`) · **Weekly rank** (`weeklyRank`) · **Product site** (`websiteUrl`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`addonsCount`, `cleanUrl`, `firstLaunch`, `followersCount`, `founderDetailedReviewsCount`, `isNoLongerOnline`. Availability depends on the selected mode and source.

## Additional export fields by mode

The following keys also appeared in our test. A different search or source may omit them.

- `isTopProduct`, `latestLaunch_id`, `latestLaunch_isHunter`, `latestLaunch_isMaker`, `latestLaunch_launchState`
- `latestLaunch_launchedThisWeek`, `launches_id`, `launches_name`, `logoUuid`, `media_id`
- `postsCount`, `reviewsCount`, `reviewsRating`, `rowType`, `scrapedAt`
- `searchContext_discoveryUrl`, `searchContext_leaderboardDate_year`, `slug`, `text`, `url`
- `wasInYCombinator`, `categoriesCount`, `categories_id`, `categories_name`, `hunter_avatarUrl`
- `hunter_headline`, `hunter_id`, `hunter_name`, `hunter_profileUrl`, `hunter_username`
- `media_count`, `published_at`, `score`, `commentsCount`, `makersEnriched_name`
- `makersEnriched_username`, `searchContext_resultPosition`, `searchContext_leaderboardDate_month`, `twitterUrl`, `launchDayScore`
- `latestLaunch_primaryLinkUrl`, `latestLaunch_slug`, `linkedinUrl`, `firstPost_createdAt`, `firstPost_id`
- `instagramUrl`, `iosUrl`, `latestLaunch_name`, `latestLaunch_tagline`, `proConTags_count`
- `proConTags_id`, `proConTags_name`, `androidUrl`, `githubUrl`, `latestLaunch_thumbnailImageUuid`
- `makersEnriched_count`, `categories_count`, `launches_count`, `angellistUrl`, `facebookUrl`
- `latestLaunch_createdAt`, `mediumUrl`, `proConTags_AI_design_features`, `proConTags_AI_infrastructure`, `proConTags_Apple_Silicon`
- `proConTags_CMS_features`, `proConTags_animation_capabilities`, `proConTags_closed_ecosystem`, `proConTags_complex_setup`, `proConTags_cost_effective_solutions`
- `proConTags_easy_to_use`, `proConTags_ecosystem_connectivity`, `proConTags_high_pricing`, `proConTags_no_code_platform`, `proConTags_responsive_design`
- `proConTags_seamless_integration`

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | A day or a topic on Product Hunt |
| **We do** | Read the launches of that day or topic |
| **You get** | One row per launch: name, tagline, description, link, launch-day votes only if supplied, daily / weekly / monthly rank, makers and launch date, plus every field the supplier returns (`source_data`) |
| **It costs** | $1 per 1,000 launches + $0.001 per run. Optional scheduled monitoring: +$0.006 per check (one-off runs never pay it). Apify also bills the supplier used in your mode (`memo23/producthunt-scraper` for the daily board or `logiover/product-hunt-daily-launches-scraper` for a topic), at its own rate. Up to 10 results per run are exempt from the result fee (at most half, rounded down). The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Sign in to Product Hunt or upvote |
| **What others don't do** | Reads launches by day or by topic, using the Pacific-time launch day that Product Hunt uses. Monitor mode returns only new launches since your last run. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `targets` | array | Each target is either 'daily' (today's leaderboard) or a Product Hunt topic slug: artificial-intelligence, developer-tools, productivity, saas, marketing, design-tools, no-code, fintech, web3, social-media, e-commerce, analytics,…. Default: `["daily"]`. |
| `maxResults` | integer | How many results to read for each target: 1 to 100. Default: `30`. |
| `currentItems` | array | Skip the chained fetch and pass records directly (no upstream call, no fetch fee). |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
| `sources` | array | Kept for older integrations. Default: `[{"name": "Chained upstream actor", "authorization": "public`. |
| `monitorEnabled` | boolean | The first monitored run stores a free baseline. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice, so separate targets never share state. |

## Example output

A row as shown in the Actor's README:

```json
{
  "record_id": "113249",
  "query_id": "daily",
  "title": "Tower – Git client for Mac and Windows",
  "url": "https://www.producthunt.com/products/tower",
  "text": "Over 100,000 developers and designers are more productive with Tower - the most powerful Git client for Mac and Windows.",
  "published_at": "2026-10-25T00:01:00-07:00",
  "score": 134,
  "slug": "tower",
  "tagline": "Build Better Software",
  "logoUuid": "f4448d0e-c748-49f7-ab3b-b686693f9f52.png",
  "websiteUrl": "https://www.git-tower.com",
  "cleanUrl": "git-tower.com",
  "twitterUrl": "https://x.com/gittower",
  "facebookUrl": "https://www.facebook.com/gittower",
  "instagramUrl": "https://www.instagram.com/gittower",
  "linkedinUrl": "https://www.linkedin.com/company/gittower",
  "reviewsCount": 16,
  "reviewsRating": 4.88,
  "followersCount": 452,
  "addonsCount": 0,
  "founderDetailedReviewsCount": 9,
  "categoriesCount": 4,
  "wasInYCombinator": false,
  "isNoLongerOnline": false,
  "isTopProduct": false,
  "firstLaunch": false,
  "rowType": "product",
  "launchDayScore": 132,
  "commentsCount": 2,
  "dailyRank": 5,
  "weeklyRank": 47,
  "monthlyRank": 160,
  "scrapedAt": "2026-10-26T16:45:50.282Z",
  "categories_name": [
    "Team collaboration software",
    "Git clients"
  ],
  "categories_id": [
    "37",
    "82"
  ],
  "latestLaunch_id": "1285452",
  "latestLaunch_slug": "git-flow-next",
  "latestLaunch_tagline": "Your favorite Git workflow. Reimagined.",
  ...
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/product-hunt-scraper").call(run_input={
    "targets": [
        "daily",
        "artificial-intelligence"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~product-hunt-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"targets": ["daily", "artificial-intelligence"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/product-hunt-scraper` as a tool.

Full documentation, pricing and the latest changes: [Product Hunt Leaderboard Scraper - Daily Launches, Upvotes](https://apify.com/om_kh/product-hunt-scraper).
