---
title: "eBay Sold Listing Prices Scraper - Sold Price, Date, Title"
description: "eBay sold listing prices scraper: scrape completed eBay sales for any search: sold price, shipping, condition, sale date, listing type and URL. Real sale prices, not asking prices. Monitor mode flags new sales and price moves, with the lowest price seen. $2/1K listings."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# eBay Sold Listing Prices Scraper - Sold Price, Date, Title

eBay sold listing prices scraper: scrape completed eBay sales for any search: sold price, shipping, condition, sale date, listing type and URL. Real sale prices, not asking prices. Monitor mode flags new sales and price moves, with the lowest price seen. $2/1K listings.

**Run it on Apify:** [https://apify.com/om_kh/ebay-sold-listings-scraper](https://apify.com/om_kh/ebay-sold-listings-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | eBay searches |
| **We do** | Read eBay's completed (sold) listings, and compare with your last run |
| **You get** | One row per sale: title, sold price, shipping, total, sale date, condition, listing type, best offer accepted, seller and feedback, item ID and link |
| **It costs** | $2 per 1,000 sold listings + $0.001 per run. Optional scheduled monitoring: +$0.005 per check (one-off runs never pay it). Apify also bills the supplier Actor `caffein.dev/ebay-sold-listings` that this robot runs for you, at its own price (about $4 per 1,000 results), so about **$6 per 1,000 in total**. Up to 10 results per run are exempt from the result fee (at most half, rounded down). The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Sign in to eBay, buy or bid. These are real sale prices, not asking prices |
| **What others don't do** | Watches a search for new sold listings and sold-price moves, with the size of each move and whether it is the lowest price seen so far. Monitor mode returns only what changed since your last run. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `searchKeywords` | array | Search keywords (e.g. a product name) to monitor eBay sold listings for. |
| `maxResults` | integer | How many recent sold listings to get for each keyword (1 to 500). Default: `50`. |
| `ebaySite` | string | Which eBay to search. Default: `"ebay.com"`. |
| `currentProducts` | array | Skip the chained fetch and pass listing data directly. |
| `previousProducts` | array | Prior-run records; used to compute changes when not in persistent monitor mode. |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
| `sources` | array | Declare every upstream source before this run. Default: `[{"name": "Chained eBay sold-listings actor", "authorization`. |
| `monitorEnabled` | boolean | The first monitored run stores a free baseline. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice. |

## Example output

A row as shown in the Actor's README:

```json
{
  "product_id": "117473877410",
  "name": "(hidden here)",
  "price": 365,
  "currency": "USD",
  "in_stock": true,
  "source_url": "https://www.ebay.com/itm/117473877410?nordt=true",
  "source": "ebay",
  "search_query": "nintendo switch oled",
  "title": "Nintendo Switch Mario Red OLED 64gb Console Bundle with 9 Games 256mb SD Card",
  "soldPrice": "365.00",
  "soldCurrency": "USD",
  "shippingPrice": "9.89",
  "shippingCurrency": "USD",
  "totalPrice": "374.89",
  "endedAt": "2026-10-23",
  "itemId": "117473877410",
  "url": "https://www.ebay.com/itm/117473877410?nordt=true",
  "keyword": "nintendo switch oled",
  "categoryId": "0",
  "shippingType": "paid",
  "condition": "Pre-Owned",
  "conditionId": 3000,
  "sellerUsername": "(hidden here)",
  "sellerPositivePercent": 100,
  "sellerFeedbackPercent": 100,
  "sellerFeedbackScore": 2100,
  "scrapedAt": "2026-10-24T21:35:08.137Z",
  "updatedAt": "2026-10-24T21:35:08.194Z",
  "listingType": "auction",
  "isBestOfferAccepted": false,
  "thumbnailUrl": "https://i.ebayimg.com/images/g/avgAAeSwe8tq1WM8/s-l140.webp",
  "fullResThumbnailUrl": "https://i.ebayimg.com/images/g/avgAAeSwe8tq1WM8/s-l1600.webp",
  "buyingFormat": "auction",
  "bidCount": 14,
  "record_id": "117473877410",
  "change_type": "new",
  "why_it_matters": "New listing at 365.00 USD."
}
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/ebay-sold-listings-scraper").call(run_input={
    "searchKeywords": [
        "nintendo switch oled",
        "dyson v15"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~ebay-sold-listings-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"searchKeywords": ["nintendo switch oled", "dyson v15"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/ebay-sold-listings-scraper` as a tool.

Full documentation, pricing and the latest changes: [eBay Sold Listing Prices Scraper - Sold Price, Date, Title](https://apify.com/om_kh/ebay-sold-listings-scraper).
