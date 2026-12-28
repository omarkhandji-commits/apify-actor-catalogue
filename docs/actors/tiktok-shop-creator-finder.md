---
title: "TikTok Shop Creator Finder"
description: "Find TikTok Shop creators worth an affiliate invite: estimated sales and units sold in 30 days, followers, bio and public e-mail, by product word and country, or check your own username list. Our fee $0.005 per creator + supplier. All supplier fields included."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# TikTok Shop Creator Finder

Find TikTok Shop creators worth an affiliate invite: estimated sales and units sold in 30 days, followers, bio and public e-mail, by product word and country, or check your own username list. Our fee $0.005 per creator + supplier. All supplier fields included.

**Run it on Apify:** [https://apify.com/om_kh/tiktok-shop-creator-finder](https://apify.com/om_kh/tiktok-shop-creator-finder) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## In short

| | |
|---|---|
| **You give** | A product word ("skincare") and a country, or a list of TikTok usernames |
| **We do** | Find creators who sell that kind of product on TikTok Shop, or check the shop activity of the creators you have |
| **You get** | One row per creator. For a product word: estimated sales, units sold, growth, video and LIVE sales over the last 30 days, content views, followers, following, total likes, video count, bio, bio link, e-mails and social links written in the bio, avatar and account creation date. For usernames, or with **Add video statistics**: engagement, median views, average likes, posting rhythm, category fit and the link of a video that shows a TikTok Shop product. Every row also carries every field the supplier returns (`source_data`) |
| **It costs** | $0.005 per qualified creator + $0.002 per shop activity signal, + $0.001 per run. Apify also bills the supplier Actor that this robot runs for you, at its own price: for product words, `lergassy/tiktok-shop-creators-scraper` ($0.025 per run + $0.004 per creator, at least 25 creators per word); for usernames and video statistics, `clockworks/tiktok-scraper` (about $0.02 per creator). Example: 25 creators for one word = about $0.28 in total. An item that returns an error is never charged. The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Sign in to TikTok or send invitations. Sales figures are the supplier's estimates, not TikTok's official numbers |
| **What others don't do** | Scores each creator with its reasons, and gives their public contact with the page it came from. Monitor mode returns only new creators. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `keywords` | array | Up to 5 product words, e.g. 'skincare', 'kitchen gadgets', 'protein'. Default: `["skincare"]`. |
| `country` | string | The TikTok Shop to search for product words. Default: `"US"`. |
| `usernames` | array | Creators you already have. |
| `includeVideoStats` | boolean | For product words, also read each creator's recent videos: engagement, median views, posting rhythm, link of a shop video. Default: `false`. |
| `categories` | array | Score each creator on how much their recent hashtags overlap with these categories, e.g. 'beauty', 'fitness'. |
| `hasShopActivity` | boolean | For usernames: only deliver creators with at least one recent video flagged as TikTok Shop content. Default: `true`. |
| `minFollowers` | integer | Skip creators below this follower count. |
| `minMedianRecentViews` | integer | Skip creators whose recent videos median below this view count. Default: `0`. |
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
  "profile_url": "(hidden here)",
  "nickname": "(hidden here)",
  "follower_band": "mid",
  "followers": 74800,
  "following": 5704,
  "likes_total": 2006500,
  "videos_count": 4984,
  "shop_active": true,
  "affiliate_signal": "observed",
  "estimated_revenue_usd": 94098.68,
  "estimated_units_sold": 3886,
  "estimated_revenue_growth_pct": -44.04,
  "estimated_video_revenue_usd": 93141.46,
  "estimated_live_revenue_usd": 0,
  "content_views": 2911597,
  "sales_period": "last 30 days",
  "shop_country": "US",
  "found_by_keyword": "skincare",
  "public_contact": {
    "email": "(hidden here)",
    "kind": "business_email",
    "source": "(hidden here)",
    "verification_level": "published"
  },
  "qualification_score": 100,
  "score_reasons": [
    "estimated sales $94,099 in 30 days (50 pts)",
    "content views 2,911,597 in 30 days (30 pts)",
    "public e-mail in the bio (20 pts)"
  ],
  "account_created_at": "2020-03-13T02:04:58.000Z"
}
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/tiktok-shop-creator-finder").call(run_input={
    "keywords": [
        "skincare"
    ],
    "maxResults": 25
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~tiktok-shop-creator-finder/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["skincare"], "maxResults": 25}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/tiktok-shop-creator-finder` as a tool.

Full documentation, pricing and the latest changes: [TikTok Shop Creator Finder](https://apify.com/om_kh/tiktok-shop-creator-finder).
