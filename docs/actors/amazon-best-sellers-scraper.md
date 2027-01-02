---
title: "Amazon Bestsellers Scraper - Best Sellers Rank, Price, Prime"
description: "Track Amazon Best Sellers Rank by category. Spot new ASINs and rank changes across runs. Compare prices, stars and review counts. Export titles, Prime and Choice flags. No login. $0.50 per 1,000 products + $0.001 per run + supplier fees. Monitoring adds $0.005 per check."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Amazon Bestsellers Scraper - Best Sellers Rank, Price, Prime

Track Amazon Best Sellers Rank by category. Spot new ASINs and rank changes across runs. Compare prices, stars and review counts. Export titles, Prime and Choice flags. No login. $0.50 per 1,000 products + $0.001 per run + supplier fees. Monitoring adds $0.005 per check.

**Run it on Apify:** [https://apify.com/om_kh/amazon-best-sellers-scraper](https://apify.com/om_kh/amazon-best-sellers-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## How the allowance works

With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Amazon Best Sellers category links |
| **We do** | Read the category's best-seller list |
| **You get** | One row per product: rank, title, ASIN, price, stars, review count, Prime, Amazon's Choice and deal flags, category path, image and link, plus every field the supplier returns (`source_data`). **Added by us:** in monitor mode, only the new entrants since your last run, and how many places each product moved up or down |
| **It costs** | $0.50 per 1,000 products + $0.001 per run. Optional scheduled monitoring: +$0.005 per check (one-off runs never pay it). Apify also bills the supplier Actor `santamaria-automations/amazon-bestsellers-scraper` that this robot runs for you, at its own price (about $1 per 1,000 results). Up to 10 results per run are exempt from the result fee (at most half, rounded down). Products re-delivered because they moved (only when you ask for them) cost the same per result. |
| **It does not** | Sign in to Amazon or give sales numbers |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `categoryUrls` | array | Amazon Best Sellers category URLs to monitor for new entrants. |
| `maxResults` | integer | How many results to read for each category: 1 to 100. Default: `20`. |
| `includeRankMovers` | boolean | With monitoring on: besides the new entrants, also deliver products already seen whose rank moved by at least the number of places below. Default: `false`. |
| `minRankMove` | integer | Used with the option above: a product is delivered again when it moved up or down by at least this many places. Default: `3`. |
| `currentItems` | array | Skip the chained fetch and pass records directly (no upstream call, no fetch fee). |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
| `sources` | array | Kept for older integrations. Default: `[{"name": "Chained upstream actor", "authorization": "public`. |
| `monitorEnabled` | boolean | The first monitored run stores a free baseline. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice, so separate targets never share state. |

## Example output

A row as shown in the Actor's README:

```json
{
  "record_id": "https://www.amazon.com/dp/B08JHCVHTY",
  "query_id": "https://www.amazon.com/Best-Sellers-Electronics/zgbs/electronics",
  "title": "blink plus plan with monthly auto-renewal",
  "url": "https://www.amazon.com/dp/B08JHCVHTY",
  "score": 1,
  "asin": "B08JHCVHTY",
  "marketplace": "US",
  "categoryName": "Best Sellers in Electronics",
  "categoryBreadCrumbs": [
    "Electronics"
  ],
  "listType": "bestseller",
  "thumbnailImage": "https://images-na.ssl-images-amazon.com/images/I/31YHGbJsldL._AC_UL300_SR300,200_.png",
  "stars": 4.4,
  "reviewsCount": 281429,
  "isAmazonChoice": false,
  "isPrime": false,
  "isLimitedDeal": false,
  "scrapedAt": "2026-10-24T18:59:26Z",
  "price_value": 11.99,
  "price_currency": "$",
  "price_raw": "$11.99",
  "rank": 1,
  "previous_rank": null,
  "rank_change": null,
  "rank_move": null
}
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/amazon-best-sellers-scraper").call(run_input={
    "categoryUrls": [
        "https://www.amazon.com/Best-Sellers-Electronics/zgbs/electronics"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~amazon-best-sellers-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"categoryUrls": ["https://www.amazon.com/Best-Sellers-Electronics/zgbs/electronics"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/amazon-best-sellers-scraper` as a tool.

Full documentation, pricing and the latest changes: [Amazon Bestsellers Scraper - Best Sellers Rank, Price, Prime](https://apify.com/om_kh/amazon-best-sellers-scraper).

## Compare two full exports locally

Download the batch report REPORT.html and open it locally in a browser with JavaScript enabled. Select earlier and later complete JSON arrays from the same search. Do not use changes-only feeds. Match by asin and review rank, stars, reviewsCount. Export the differences as CSV. The comparison runs locally and does not start another run. Missing keys and conflicting rows require review. A missing listing can reflect a collection limit.
