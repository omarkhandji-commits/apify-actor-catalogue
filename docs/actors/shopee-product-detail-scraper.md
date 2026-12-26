---
title: "Shopee Price Tracker - Variants, Seller, Price When Shown"
description: "Shopee products by URL: price, SKU variants, description, images, seller profile. Price read on 14 of 15 test products (Dec 26, 2026); our fee is not charged on rows without a price. Our fee $3 per 1,000 products + suppliers (up to ~$9.10)."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Shopee Price Tracker - Variants, Seller, Price When Shown

Shopee products by URL: price, SKU variants, description, images, seller profile. Price read on 14 of 15 test products (Dec 26, 2026); our fee is not charged on rows without a price. Our fee $3 per 1,000 products + suppliers (up to ~$9.10).

**Run it on Apify:** [https://apify.com/om_kh/shopee-product-detail-scraper](https://apify.com/om_kh/shopee-product-detail-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

[Check an existing JSON export](../read-results.html#shopee-product-detail-scraper) in your browser. The original file stays unchanged.

## In short

| | |
|---|---|
| **You give** | Shopee product links or item IDs |
| **We do** | Read each product's page |
| **You get** | One row per product: title, SKU variants, description, category, images, specifications, option lists (colours, sizes), ship-from location, delivery estimate and the seller's profile (rating, followers, response rate, official shop), plus every field the supplier returns (`source_data`). The price Shopee shows for the product, with `price_verified` and `price_source` (14 of 15 test products on 26 Dec 2026). Rating, units sold and favourites only when Shopee shows them |
| **It costs** | $0.003 per product + $0.002 per priced SKU variant, + $0.001 per run. Apify also bills the two supplier Actors that this robot runs for you, at their own prices: `lergassy/shopee-scraper` (up to $3.20 per 1,000 products) and `memo23/shopee-scraper` (about $3.90 per 1,000), each + $0.005 per batch of up to 5. An item that returns an error is never charged. The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Sign in to Shopee or place orders |
| **What others don't do** | Combines two sources (list plus detail), removes duplicates, and sets a price_verified flag so you never mistake a missing price for a real one. Our own fee is not charged on rows without a price. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `productUrls` | array | Shopee product URLs to fetch. Default: `["https://shopee.sg/-SG-STOCK-Logitech-M331-SILENT-PLUS-Wire`. |
| `itemIds` | array | Shopee item IDs, if you have them instead of URLs. |
| `countries` | array | Shopee marketplace country codes to match against a URL, e.g. sg, my, th, ph, vn, id, tw. |
| `includeVariants` | boolean | Include each SKU variant (id and name; price and stock are usually not public). Default: `true`. |
| `includeReviews` | boolean | Include a review count summary where available. Default: `false`. |
| `monitorEnabled` | boolean | On later runs with the same Monitor ID, deliver only products not seen before. Default: `false`. |
| `monitorId` | string | Groups runs into one monitored target. |
| `maxTotalChargeUsd` | number | Hard ceiling on what this run can bill you. |

## Example output

A row as shown in the Actor's README:

```json
{
  "status": "ok",
  "input_ref": "https://shopee.sg/product-i.131198971.6646421738",
  "item_id": "6646421738",
  "shop_id": "131198971",
  "product_url": "https://shopee.sg/product-i.131198971.6646421738",
  "title": "Baseus WM01 TWS Bluetooth Earphones Stereo Wireless 5.3 Bluetooth Headphones Tou...",
  "brand": "BASEUS",
  "description": "Hey~ Welcome to Baseus Official Store!!! Please read the product description cle...",
  "category_path": [
    "Mobile & Gadgets",
    "Audio"
  ],
  "image_urls": [
    "https://down-sg.img.susercontent.com/file/cn-11134207-7r98o-lt3ijo9b9xwde3",
    "https://down-sg.img.susercontent.com/file/cn-11134207-820l4-mu77or6cjll4da"
  ],
  "condition": "NewCondition",
  "listed_at": "2020-08-13T07:07:52.000Z",
  "list_price": null,
  "exact_price": 16.29,
  "price_verified": true,
  "price_verification_reason": null,
  "price_source": "memo23/shopee-scraper",
  "currency": "SGD",
  "variants": [
    {
      "sku_id": "411327162466",
      "attrs": "WM02S Pink",
      "price": null,
      "stock": null
    },
    {
      "sku_id": "50598177669",
      "attrs": "Purple",
      "price": null,
      "stock": null
    }
  ],
  "stock_total": null,
  "rating": 4.86,
  "seller": {
    "name": "(hidden here)",
    "rating": 4.89,
    "url": "https://shopee.sg/baseus.official.store.sg",
  ...
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/shopee-product-detail-scraper").call(run_input={
    "productUrls": [
        "https://shopee.sg/-SG-STOCK-Logitech-M331-SILENT-PLUS-Wireless-Mouse-2.4GHz-with-USB-Receiver-Optical-Tracking-1-YEAR-LOCAL-WARRANTY-i.12496837.29695565289"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~shopee-product-detail-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"productUrls": ["https://shopee.sg/-SG-STOCK-Logitech-M331-SILENT-PLUS-Wireless-Mouse-2.4GHz-with-USB-Receiver-Optical-Tracking-1-YEAR-LOCAL-WARRANTY-i.12496837.29695565289"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/shopee-product-detail-scraper` as a tool.

Full documentation, pricing and the latest changes: [Shopee Price Tracker - Variants, Seller, Price When Shown](https://apify.com/om_kh/shopee-product-detail-scraper).
