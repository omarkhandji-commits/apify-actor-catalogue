---
title: "Amazon Review Details Scraper - Ratings, Text, Verified"
description: "Scrape Amazon reviews by ASIN and compare low ratings by verified purchase status. Check complaint topics and severity, titles, authors and dates. Rating-only rows are marked. Monitor new reviews. $0.45 per 1,000 reviews + $0.001 per run + supplier fees. Monitoring adds $0.008 per check."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Amazon Review Details Scraper - Ratings, Text, Verified

Scrape Amazon reviews by ASIN and compare low ratings by verified purchase status. Check complaint topics and severity, titles, authors and dates. Rating-only rows are marked. Monitor new reviews. $0.45 per 1,000 reviews + $0.001 per run + supplier fees. Monitoring adds $0.008 per check.

**Run it on Apify:** [https://apify.com/om_kh/amazon-reviews-scraper](https://apify.com/om_kh/amazon-reviews-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

[Check an existing JSON export](../read-results.html#amazon-reviews-scraper) in your browser. The original file stays unchanged.

## Reading incomplete results

Use rating and verified for all available reviews. Only include entries with written feedback in a text analysis. A product title is not the review.

The optional `resultNote` explains a missing value or a different row type. A blank value is not proof of zero. Existing columns and the original export remain available.

## Find complaints behind a product rating

Group ratings by ASIN and review text. A product's overall rating is different from the rating left by an individual reviewer.

**Key results**

**ASIN** (`asin`) · **Rating** (`rating`) · **Text** (`text`) · **Verified** (`verified`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`countRatings`, `countReviews`, `numberOfHelpful`, `productRating`, `productTitle`, `published_at`. Availability depends on the selected mode and source.

## Additional export fields by mode

The following keys also appeared in our test. A different search or source may omit them.

- `severity`, `topic`, `vine`, `why_it_matters`, `title`
- `imageUrlList`, `actionable`, `author`, `change_type`, `currentPage`
- `date`, `domainCode`, `profilePath`, `reviewId`, `reviewSummary_fiveStar_percentage`
- `reviewSummary_fourStar_percentage`, `reviewSummary_oneStar_percentage`, `reviewSummary_threeStar_percentage`, `reviewSummary_twoStar_percentage`, `review_country`
- `review_id`, `schema_version`, `sortStrategy`, `statusCode`, `statusMessage`
- `userName`, `locale_country`, `locale_language`, `signals`, `videoUrlList`

## Try this example

**[Triage product complaints on Amazon](https://apify.com/om_kh/amazon-reviews-scraper/examples/vigia-amazon-review-intelligence-quickstart)**

Start with the sample ASIN. Sort by severity and read the original wording before grouping repeated complaints for your product team.

**Fields to compare**

`asin` · `topic` · `severity` · `verified` · `text`

**Does a common topic measure the defect rate?**

No. The available reviews are a sample. Use them to identify issues to investigate and keep the ASIN with every excerpt.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Amazon ASINs or product links |
| **We do** | Read each product's reviews and flag unusual review spikes |
| **You get** | One row per review: rating, title, text, date, verified purchase, Vine, helpful votes and photos, plus the product's rating and review counts, plus every field the supplier returns (`source_data`) |
| **It costs** | $0.45 per 1,000 reviews + $0.001 per run. Optional scheduled monitoring: +$0.008 per check (one-off runs never pay it). Apify also bills the supplier Actor `axesso_data/amazon-reviews-scraper` that this robot runs for you, at its own price (about $1.50 per 1,000 results). Up to 10 results per run are exempt from the result fee (at most half, rounded down). The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Sign in to Amazon or write reviews |
| **What others don't do** | Tags every review with a topic, a severity and a "needs a reply" flag, says why it matters, warns when review volume surges suddenly, and flags unusual review spikes. Monitor mode returns only the reviews that are new since your last run. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `asins` | array | Amazon product IDs (ASINs) to monitor for new reviews. |
| `currentReviews` | array | Skip the chained Amazon fetch and pass review data directly, e.g. from your own export. |
| `previousReviews` | array | Reviews from the prior run; used to identify new feedback when not using persistent monitor mode. |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
| `sources` | array | Declare every upstream source before this run. Default: `[{"name": "Chained Amazon reviews actor", "authorization": "`. |
| `monitorEnabled` | boolean | The first monitored run stores a free baseline. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice, so separate targets never share state. |

## Example output

A row as shown in the Actor's README:

```json
{
  "review_id": "R10FATQKUW2H5Z",
  "asin": "B0BDHWDR12",
  "author": "(hidden here)",
  "rating": 5,
  "text": "Si ya has tenido uno de estos sabes que son lo máximo, si lo estás pensando COmPRALOs!",
  "published_at": "2026-10-05",
  "review_country": "United States",
  "statusCode": 200,
  "statusMessage": "FOUND",
  "productTitle": "Apple AirPods Pro (2nd Gen) Wireless Earbuds, Up to 2X More Active Noise Cancelling, Adaptive Transparency, Personalized Spatial Audio Ma...",
  "currentPage": 1,
  "sortStrategy": "recent",
  "countReviews": 6074,
  "domainCode": "com",
  "countRatings": 57974,
  "productRating": "4.7 out of 5",
  "reviewId": "R10FATQKUW2H5Z",
  "date": "Reviewed in the United States on October 5, 2026",
  "title": "Comrpalos",
  "userName": "(hidden here)",
  "numberOfHelpful": 0,
  "imageUrlList": [
    "https://m.media-amazon.com/images/I/71CroD+vt1L._SY88.jpg"
  ],
  "verified": true,
  "vine": false,
  "profilePath": "/gp/profile/amzn1.account.AFUAA7ALWFOUW5LZQTW5C3C5IBFA/ref=cm_cr_arp_d_gw_btm",
  "reviewSummary_fiveStar_percentage": 87,
  "reviewSummary_fourStar_percentage": 8,
  "reviewSummary_threeStar_percentage": 2,
  "reviewSummary_twoStar_percentage": 0,
  "reviewSummary_oneStar_percentage": 3,
  "locale_language": "es",
  "locale_country": "US",
  "record_id": "R10FATQKUW2H5Z",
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
run = client.actor("om_kh/amazon-reviews-scraper").call(run_input={
    "asins": [
        "B08JHCVHTY"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~amazon-reviews-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"asins": ["B08JHCVHTY"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/amazon-reviews-scraper` as a tool.

Full documentation, pricing and the latest changes: [Amazon Review Details Scraper - Ratings, Text, Verified](https://apify.com/om_kh/amazon-reviews-scraper).

## Compare two full exports locally

Download the batch report REPORT.html and open it locally in a browser with JavaScript enabled. Select earlier and later complete JSON arrays from the same search. Do not use changes-only feeds. Match by asin, author, published_at, title and review text, rating. Export the differences as CSV. The comparison runs locally and does not start another run. Missing keys and conflicting rows require review. A missing listing can reflect a collection limit.
