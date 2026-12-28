---
title: "TikTok Influencer Search - Find Creators by Niche"
description: "Find TikTok creators by niche or username. Shortlist influencers by median recent views, engagement, follower count and posting frequency. See score reasons. No TikTok login. $1.60 per 1,000 qualified creators + $0.002 per verified business contact. Supplier fees apply."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# TikTok Influencer Search - Find Creators by Niche

Find TikTok creators by niche or username. Shortlist influencers by median recent views, engagement, follower count and posting frequency. See score reasons. No TikTok login. $1.60 per 1,000 qualified creators + $0.002 per verified business contact. Supplier fees apply.

**Run it on Apify:** [https://apify.com/om_kh/tiktok-creator-search-scraper](https://apify.com/om_kh/tiktok-creator-search-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## Compare creators on recent performance

Use median views with audience size and posting cadence. A score cannot predict campaign results.

**Key results**

**URL** (`profile_url`) · **Median views** (`median_recent_views`) · **Engagement** (`engagement_rate`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`follower_band`, `nickname`, `qualification_score`, `posting_cadence_days`, `avatar_url`, `avg_comments_per_video`. Availability depends on the selected mode and source.

## Additional export fields by mode

The following keys also appeared in our test. A different search or source may omit them.

- `avg_likes_per_video`, `avg_shares_per_video`, `avg_views_per_video`, `evidence`, `followers`
- `following`, `last_video_at`, `likes_total`, `matched_keywords`, `recent_videos`
- `score_reasons`, `top_hashtags`, `top_video_url`, `username`, `verified`
- `videos_count`, `videos_sampled`

## Try this example

**[Shortlist cooking creators using recent views](https://apify.com/om_kh/tiktok-creator-search-scraper/examples/tiktok-creator-search-task)**

Start with cooking and open profiles with consistent recent views. Check the last few videos before choosing a creator for a recipe brief.

**Fields to compare**

`nickname` · `follower_band` · `median_recent_views` · `posting_cadence_days` · `profile_url`

**Why look at median views instead of the best video?**

A single viral upload can skew the average. The median helps compare typical recent performance when enough videos are available.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 3 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | A niche (`skincare routine`) or creators' usernames |
| **We do** | Find creators and measure their recent videos |
| **You get** | One row per creator: followers, median views of recent videos, engagement rate, how often they post, last video date, average views, likes, comments and shares per video, the hashtags they use most, their 5 latest videos found, their photo, and a score with its reasons, plus every field the supplier returns (`source_data`) |
| **It costs** | $1.60 per 1,000 qualified creators + $0.002 per verified business contact. Apify also bills the supplier Actor this robot runs for you, at its own price (about $0.30 per 1,000 results). Up to 3 creators per run are exempt from the result fee (at most half, rounded down). The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Sign in to TikTok or send messages to creators |
| **What others don't do** | Gives each creator a score with the reasons behind it, plus median views, engagement rate and posting cadence, so you rank creators without opening profiles. Monitor mode returns only new creators. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `keywords` | array | Niches or hashtags to search for creators in, e.g. 'home coffee roasting'. Default: `["productivity apps"]`. |
| `usernames` | array | Creators you already have. Default: `["khaby.lame"]`. |
| `minFollowers` | integer | Skip creators below this follower count. |
| `maxFollowers` | integer | Skip creators above this follower count. |
| `minMedianRecentViews` | integer | Skip creators whose recent videos median below this view count. Default: `0`. |
| `languages` | array | Keep only creators in these languages, e.g. en, fr, es. |
| `activeWithinDays` | integer | Exclude creators with no video published in this many days. Default: `90`. |
| `requireContact` | boolean | Only deliver creators where a public business contact was found (TikTok bios rarely carry one — default off). Default: `false`. |
| `maxResults` | integer | Stop after this many qualified creators. Default: `100`. |
| `monitorEnabled` | boolean | On later runs with the same Monitor ID, deliver only creators not seen before. Default: `false`. |
| `monitorId` | string | Groups runs into one monitored target. |
| `maxTotalChargeUsd` | number | Hard ceiling on what this run can bill you. |

## Example output

A row as shown in the Actor's README:

```json
{
  "status": "ok",
  "username": "(hidden here)",
  "profile_url": "https://www.tiktok.com/@khaby.lame",
  "nickname": "(hidden here)",
  "followers": 163000000,
  "follower_band": "mega",
  "following": "(hidden here)",
  "likes_total": 2700000000,
  "videos_count": 1357,
  "verified": true,
  "median_recent_views": 87500000,
  "engagement_rate": 0.0514,
  "posting_cadence_days": 385,
  "last_video_at": "2026-08-06T16:32:00Z",
  "videos_sampled": 5,
  "top_video_url": "https://www.tiktok.com/@khaby.lame/video/6965122051178892549",
  "qualification_score": 65,
  "score_reasons": [
    "median recent views 87,500,000 (30 pts)",
    "engagement rate 5.14% (20 pts)",
    "posting cadence 385d (0 pts)",
    "active within window (15 pts)",
    "no public business contact found (0 pts)"
  ]
}
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/tiktok-creator-search-scraper").call(run_input={
    "keywords": [
        "productivity apps"
    ],
    "usernames": [
        "khaby.lame"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~tiktok-creator-search-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["productivity apps"], "usernames": ["khaby.lame"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/tiktok-creator-search-scraper` as a tool.

Full documentation, pricing and the latest changes: [TikTok Influencer Search - Find Creators by Niche](https://apify.com/om_kh/tiktok-creator-search-scraper).

## Nothing found

A search, page or account that does not exist, or that nothing matches, is not delivered as a result and not charged as one.
