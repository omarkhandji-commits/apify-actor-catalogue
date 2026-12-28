---
title: "App Store & Google Play Reviews Scraper - Ratings"
description: "App reviews from the App Store and Google Play in one run: find apps by keyword, several countries, filter by stars, dates and words, sort, developer replies, app rating, new-review monitoring. $0.19 per 1,000 actionable reviews, others free. Topic, severity and needs-a-reply flag per review."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# App Store & Google Play Reviews Scraper - Ratings

App reviews from the App Store and Google Play in one run: find apps by keyword, several countries, filter by stars, dates and words, sort, developer replies, app rating, new-review monitoring. $0.19 per 1,000 actionable reviews, others free. Topic, severity and needs-a-reply flag per review.

**Run it on Apify:** [https://apify.com/om_kh/app-store-google-play-reviews-scraper](https://apify.com/om_kh/app-store-google-play-reviews-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Apple App Store and Google Play app IDs or links, or keywords to find the apps |
| **We do** | Read the reviews from both stores, in the countries you choose, and filter them before billing |
| **You get** | One row per review: store, rating, title, text, author, app version, helpful votes, country and date, with a topic and severity |
| **It costs** | $0.00019 per actionable review ($0.19 per 1,000) + $0.001 per run; other reviews are free. Optional scheduled monitoring: +$0.03 per check (one-off runs never pay it). Up to 10 results per run are exempt from the result fee (at most half, rounded down). For App Store reviews in bulk at $0.10 per 1,000, see our App Store Reviews API. The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Sign in to the stores or reply to reviews |
| **What others don't do** | App Store and Google Play in one run, with developer replies and the app's rating. Each review gets a topic, severity and "needs a reply" flag, and monitor mode returns only reviews that are new since your last run. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `appStoreApps` | array | iOS App Store apps. |
| `playStoreApps` | array | Google Play apps. |
| `apps` | array | One list of app ids, package names or store links: each one is sent to its own store. |
| `searchKeywords` | array | Each keyword is searched in both stores and the apps found are read. |
| `maxAppsPerSearch` | integer | How many apps each search returns, per store. Default: `10`. |
| `searchStores` | array | Empty = both. |
| `maxReviewsPerApp` | integer | How many reviews to read per app and country (1 to 5,000; Apple's public feed stops at 500 per country). Default: `50`. |
| `countries` | array | Two-letter store countries (us, gb, de, jp...). Default: `["us"]`. |
| `language` | string | Two-letter code, default en. |
| `sortBy` | string | Order of the delivered reviews. |
| `minScore` | integer | Keep reviews with at least this many stars. |
| `maxScore` | integer | Keep reviews with at most this many stars, e.g. 2 for complaints. |
| `keywords` | array | Keep reviews whose title or text contains one of these. |
| `dateFrom` | string | A date (YYYY-MM-DD) or an age such as 30 days. |
| `dateTo` | string | A date (YYYY-MM-DD). |
| `developerReplyFilter` | string | Keep reviews by whether the developer answered. Default: `"all"`. |
| `minThumbsUp` | integer | Keep reviews with at least this many helpful votes. |
| `minReviewLength` | integer | Keep reviews with at least this many characters. |
| `includeAppInfo` | boolean | Adds app_name, app_developer, app_rating and app_rating_count. Default: `true`. |
| `currentReviews` | array | Skip the chained fetch and pass review data directly. |
| `previousReviews` | array | Reviews from the prior run; used to identify new reviews when not using persistent monitor mode. |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
| `sources` | array | Declare every upstream source before this run. Default: `[{"name": "Chained App Store reviews actor", "authorization"`. |
| `monitorEnabled` | boolean | The first monitored run stores a free baseline. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice. |

## Example output

A row as shown in the Actor's README:

```json
{
  "review_id": "04d9f75e-f910-449d-a896-729388e16b9d",
  "subject_id": "com.spotify.music",
  "author": "(hidden here)",
  "rating": 4,
  "text": "i hate ads",
  "published_at": "2026-10-23T20:56:01Z",
  "type": "review",
  "reviewId": "04d9f75e-f910-449d-a896-729388e16b9d",
  "appId": "com.spotify.music",
  "url": "https://play.google.com/store/apps/details?id=com.spotify.music&hl=en&gl=us&reviewId=04d9f75e-f910-449d-a896-729388e16b9d",
  "userName": "(hidden here)",
  "userImage": "(hidden here)",
  "score": 4,
  "thumbsUp": 0,
  "appVersion": "9.1.92.3058",
  "date": "2026-10-23T20:56:01Z",
  "replyText": "Hey. We hear you and we'll pass your feedback along to the Ads team. For an ad-free experience, we'd recommend checking out our Premium p...",
  "replyDate": "2026-10-23T21:06:06Z",
  "country": "us",
  "language": "en",
  "record_id": "04d9f75e-f910-449d-a896-729388e16b9d",
  "change_type": "new",
  "actionable": false,
  "topic": "other",
  "severity": "minor",
  "why_it_matters": "New positive review — no action needed."
}
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/app-store-google-play-reviews-scraper").call(run_input={
    "appStoreApps": [
        "389801252"
    ],
    "playStoreApps": [
        "com.spotify.music"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~app-store-google-play-reviews-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"appStoreApps": ["389801252"], "playStoreApps": ["com.spotify.music"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/app-store-google-play-reviews-scraper` as a tool.

Full documentation, pricing and the latest changes: [App Store & Google Play Reviews Scraper - Ratings](https://apify.com/om_kh/app-store-google-play-reviews-scraper).
