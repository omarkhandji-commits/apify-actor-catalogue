---
title: "AliExpress Scraper"
description: "Compare AliExpress product search results by seller price, list price, discount, rating and delivery estimate. Check product photos and shipping options. Units sold appear when disclosed. A missing count is not zero. $1.50 per 1,000 products + $0.001 per run."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# AliExpress Scraper

Compare AliExpress product search results by seller price, list price, discount, rating and delivery estimate. Check product photos and shipping options. Units sold appear when disclosed. A missing count is not zero. $1.50 per 1,000 products + $0.001 per run.

**Run it on Apify:** [https://apify.com/om_kh/aliexpress-search-scraper](https://apify.com/om_kh/aliexpress-search-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

[Check an existing JSON export](../read-results.html#aliexpress-search-scraper) in your browser. The original file stays unchanged.

## Reading incomplete results

Compare the same variant and destination. If the listing omits soldCount, the sales volume is unknown. A displayed zero is kept.

The optional `resultNote` explains a missing value or a different row type. A blank value is not proof of zero. Existing columns and the original export remain available.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Search words (`phone case`) or AliExpress search links |
| **We do** | Read AliExpress search results, logged out, with your price, rating and order filters |
| **You get** | One row per product (up to 3,000 per search): the seller's own price, the price displayed on the page, list price, discount, rating, units sold when disclosed, Choice flag, delivery days and dates when shown, badges, with ads flagged |
| **It costs** | $1.50 per 1,000 products, + $0.001 per run. Up to 10 products per run are exempt from the result fee (at most half, rounded down); searches with no product and AliExpress outages are not charged. The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Open product pages, so there are no variants and no reviews |
| **What others don't do** | Gives the seller's own price next to the displayed promotional price, and flags sponsored results, so a one-time deal does not distort your price research. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `searchTerms` | array | What you would type in the AliExpress search box, one per line. Default: `["phone case", "led strip"]`. |
| `searchUrls` | array | Paste AliExpress search links (aliexpress.com/w/wholesale-...html); the search words are read from the link. |
| `maxProductsPerSearch` | integer | Unique products per search (repeats removed). Default: `100`. |
| `sortBy` | string | The AliExpress sort orders. Default: `"best_match"`. |
| `minPrice` | number | Only products whose seller price (price, not displayedPrice) is at or above this. |
| `maxPrice` | number | Only products whose seller price (price, not displayedPrice) is at or below this. |
| `minRating` | number | Only products rated at least this (0 to 5). |
| `minOrders` | integer | Only products sold at least this many times. |
| `includeSponsored` | boolean | Keep the products AliExpress shows as ads. Default: `true`. |
| `maxTotalChargeUsd` | number | The run stops delivering once this amount is reached; you are never charged more. |

## Example output

A row as shown in the Actor's README:

```json
{
  "status": "ok",
  "productId": "1005013148549041",
  "title": "Night Light Liquid Quicksand TPU Soft Case for IPhone Air 17 16 15 13 12 11 Pro Max 14 Plus 17Pro I Phone Bling Glitter Cover",
  "url": "https://www.aliexpress.com/item/1005013148549041.html",
  "price": 4.88,
  "originalPrice": 4.96,
  "discountPercent": 2,
  "currency": "USD",
  "rating": 4.9,
  "soldCount": 307,
  "soldText": "307 sold",
  "isChoice": true,
  "isSponsored": false,
  "deliveryEstimate": "Fastest delivery in 6 days",
  "badges": [
    "Extra 2% off with coins"
  ],
  "listedAt": "2026-09-09",
  "categoryIds": [
    "202192403",
    "202228401"
  ],
  "imageUrl": "https://ae-pic-a1.aliexpress-media.com/kf/Sd82fe984877c4bc6b0afb388d5e031e0J.jpg",
  "images": [
    "https://ae-pic-a1.aliexpress-media.com/kf/Sd82fe984877c4bc6b0afb388d5e031e0J.jpg",
    "https://ae-pic-a1.aliexpress-media.com/kf/S0d3c5a0909954128946ba94043eb5ba93.jpg"
  ],
  "freeShipping": false,
  "localWarehouse": false,
  "position": 9,
  "page": 1,
  "searchTerm": "phone case",
  "sortBy": "best_match",
  "type": "product"
}
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/aliexpress-search-scraper").call(run_input={
    "searchTerms": [
        "phone case",
        "led strip"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~aliexpress-search-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"searchTerms": ["phone case", "led strip"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/aliexpress-search-scraper` as a tool.

Full documentation, pricing and the latest changes: [AliExpress Scraper](https://apify.com/om_kh/aliexpress-search-scraper).

## Nothing found

A search, page or account that does not exist, or that nothing matches, is not delivered as a result and not charged as one.
