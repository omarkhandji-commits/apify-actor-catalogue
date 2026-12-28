---
title: "Google Maps Reviews Scraper API - Rating, Text, Reviewer"
description: "Use the Google Maps reviews scraper API to compare ratings, dates, reviewers, text and owner replies. Rating-only rows are marked. No login to Google. Monitor mode tracks new reviews. $0.30 per 1,000 reviews + supplier fees. Monitoring adds $0.005 per check."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Google Maps Reviews Scraper API - Rating, Text, Reviewer

Use the Google Maps reviews scraper API to compare ratings, dates, reviewers, text and owner replies. Rating-only rows are marked. No login to Google. Monitor mode tracks new reviews. $0.30 per 1,000 reviews + supplier fees. Monitoring adds $0.005 per check.

**Run it on Apify:** [https://apify.com/om_kh/google-maps-reviews-scraper](https://apify.com/om_kh/google-maps-reviews-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

[Check an existing JSON export](../read-results.html#google-maps-reviews-scraper) in your browser. The original file stays unchanged.

## Reading incomplete results

Count stars for ratings and text for written opinions. Reviewers can leave stars without writing a comment. Keep owner replies separate from guest reviews.

The optional `resultNote` explains a missing value or a different row type. A blank value is not proof of zero. Existing columns and the original export remain available.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Google Maps places (business names or links) |
| **We do** | Read each place's Google Maps reviews |
| **You get** | One row per review: stars, text, date, likes, reviewer (Local Guide or not, number of reviews), the owner's reply, plus the place's score, review count, address and category, plus every field the supplier returns (`source_data`) |
| **It costs** | $0.30 per 1,000 reviews, no start fee. Optional scheduled monitoring: +$0.005 per check (one-off runs never pay it). Apify also bills the supplier Actor `compass/Google-Maps-Reviews-Scraper` that this robot runs for you, at its own price (about $0.60 per 1,000 results). Up to 10 results per run are exempt from the result fee (at most half, rounded down). The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Need a Google API key, sign in, or reply to reviews |
| **What others don't do** | Tags every review with a topic, a severity and a "needs a reply" flag, says why it matters, warns when review volume surges suddenly, and keeps the rating trend between runs. Monitor mode returns only the reviews that are new since your last run. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `placeUrls` | array | Google Maps place URLs (or place IDs) to monitor for new reviews. |
| `maxReviewsPerPlace` | integer | How many of the most recent reviews to read for each link, up to 1,000. Default: `50`. |
| `currentReviews` | array | Skip the chained fetch and pass review data directly, e.g. from your own export. |
| `previousReviews` | array | Reviews from the prior run; used to identify new feedback when not using persistent monitor mode. |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
| `sources` | array | Declare every upstream source before this run. Default: `[{"name": "Chained Google Maps reviews actor", "authorizatio`. |
| `monitorEnabled` | boolean | The first monitored run stores a free baseline. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice, so separate targets never share state. |

## Example output

A row as shown in the Actor's README:

```json
{
  "review_id": "Ci9DQUlRQUNvZENodHljRjlvT21sVGNqVlVhemhGZEhFMlJUTk5Ramh5Wm14cmNGRRAB",
  "subject_id": "https://www.google.com/maps/place/?q=place_id:ChIJN1t_tDeuEmsRUsoyG83frY4",
  "author": "(hidden here)",
  "rating": 1,
  "text": "perfecto",
  "published_at": "3 days ago",
  "searchString": "Direct Detail URL: https://www.google.com/maps/place/?q=place_id:ChIJN1t_tDeuEmsRUsoyG83frY4",
  "reviewerId": "(hidden here)",
  "reviewerUrl": "(hidden here)",
  "name": "(hidden here)",
  "reviewerNumberOfReviews": "(hidden here)",
  "isLocalGuide": false,
  "reviewerPhotoUrl": "(hidden here)",
  "textTranslated": "perfect",
  "publishAt": "3 days ago",
  "publishedAtDate": "2026-10-21T14:03:02.822Z",
  "likesCount": 0,
  "reviewId": "Ci9DQUlRQUNvZENodHljRjlvT21sVGNqVlVhemhGZEhFMlJUTk5Ramh5Wm14cmNGRRAB",
  "reviewUrl": "https://www.google.com/maps/reviews/data=!4m8!14m7!1m6!2m5!1sCi9DQUlRQUNvZENodHljRjlvT21sVGNqVlVhemhGZEhFMlJUTk5Ramh5Wm14cmNGRRAB!2m1!1s0...",
  "reviewOrigin": "Google",
  "stars": 1,
  "originalLanguage": "es",
  "translatedLanguage": "en",
  "isAdvertisement": false,
  "placeId": "ChIJN1t_tDeuEmsRUsoyG83frY4",
  "address": "Ground Floor/48 Pirrama Rd, Pyrmont NSW 2009, Australia",
  "street": "Ground Floor/48 Pirrama Rd",
  "city": "Pyrmont",
  "postalCode": "2009",
  "state": "New South Wales",
  "countryCode": "AU",
  "categoryName": "Corporate office",
  "categories": [
    "Corporate office",
    "Software company"
  ],
  "title": "Google Sydney - Pirrama Road",
  "totalScore": 4.1,
  "permanentlyClosed": false,
  "temporarilyClosed": false,
  "reviewsCount": 1220,
  "url": "https://www.google.com/maps/search/?api=1&query=Google%20Sydney%20-%20Pirrama%20Road&query_place_id=ChIJN1t_tDeuEmsRUsoyG83frY4",
  "cid": "10281119596374313554",
  "fid": "0x6b12ae37b47f5b37:0x8eaddfcd1b32ca52",
  ...
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/google-maps-reviews-scraper").call(run_input={
    "placeUrls": [
        "https://www.google.com/maps/place/?q=place_id:ChIJN1t_tDeuEmsRUsoyG83frY4"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~google-maps-reviews-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"placeUrls": ["https://www.google.com/maps/place/?q=place_id:ChIJN1t_tDeuEmsRUsoyG83frY4"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/google-maps-reviews-scraper` as a tool.

Full documentation, pricing and the latest changes: [Google Maps Reviews Scraper API - Rating, Text, Reviewer](https://apify.com/om_kh/google-maps-reviews-scraper).
