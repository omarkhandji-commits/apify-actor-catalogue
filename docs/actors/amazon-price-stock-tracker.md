---
title: "Amazon Price & Stock Scraper - Price, Stock, Drops"
description: "Amazon price and stock tracker for ASINs and Shopify products. See which items dropped in price or came back in stock with monitor mode. Check store, URL and previous availability. $0.50 per 1,000 products + supplier fees. Monitoring adds $0.005 per check."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Amazon Price & Stock Scraper - Price, Stock, Drops

Amazon price and stock tracker for ASINs and Shopify products. See which items dropped in price or came back in stock with monitor mode. Check store, URL and previous availability. $0.50 per 1,000 products + supplier fees. Monitoring adds $0.005 per check.

**Run it on Apify:** [https://apify.com/om_kh/amazon-price-stock-tracker](https://apify.com/om_kh/amazon-price-stock-tracker) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## Spot an Amazon price or stock change

Check the product link, price and stock flag together. Keep the same marketplace and variant across observations.

**Key results**

**Name** (`name`) · **Price** (`price`) · **In stock** (`in_stock`) · **Source url** (`source_url`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`change_type`, `source`, `why_it_matters`, `product_id`. Availability depends on the selected mode and source.

## Try this example

**[Check a Shopify product for a restock](https://apify.com/om_kh/amazon-price-stock-tracker/examples/vigia-price-stock-delta-quickstart)**

Open the Allbirds example. Keep the product URL fixed, save a baseline and check the same item again before acting on a change.

**Fields to compare**

`name` · `price` · `in_stock` · `change_type` · `source_url`

**Can I see prices from before my first check?**

The tracker builds a history from your observations. A first price is a baseline. Compare the same variant and currency when reviewing later changes.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Amazon ASINs or Shopify product links |
| **We do** | Read each product's current price and stock, and compare with your last run |
| **You get** | One row per product: name, price, in stock or not, store, link, and what changed (price drop, restock). Shopify rows add the price before discount, discount %, photo, brand, product type and SKU when the store publishes them, plus every field the supplier returns (`source_data`) |
| **It costs** | **$0.50 per 1,000 products** ($0.0005 each), no start fee. Optional scheduled monitoring: +$0.005 per check (one-off runs never pay it). Apify also bills the supplier Actor `delicious_zebu/amazon-product-details-scraper` that this robot runs for you, at its own price ($2.50 per 1,000 products on the free plan, $1.50 on paid plans). Up to 10 results per run are exempt from the result fee (at most half, rounded down). The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Sign in to Amazon or buy anything. A price history builds up only if you run it on a schedule |
| **What others don't do** | Amazon and Shopify products in the same run. Monitor mode builds the price history for you: price drops and rises with the percentage, back in stock, out of stock, and whether the price is the lowest ever seen. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `productUrls` | array | Public product page URLs to read. |
| `shopifyStores` | array | Shopify store domains (e.g. https://shop.example). |
| `amazonAsins` | array | Amazon product ASINs to track (price, stock and Best Sellers Rank). |
| `previousProducts` | array | Products from the prior run; used to return only what changed. |
| `currentProducts` | array | Products you supply directly (product_id, name, price, in_stock). |
| `monitorEnabled` | boolean | The first monitored run stores a free baseline. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice. |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
| `sources` | array | Declare every upstream source before this run. Default: `[{"name": "Public product page", "authorization": "public_st`. |

## Example output

A row as shown in the Actor's README:

```json
{
  "product_id": "mens-golf-dasher-blizzard-burnt-olive:41271028416592",
  "name": "Men's Golf Dasher - Blizzard/Burnt Olive (Medium Gum Sole) — 8",
  "price": 105.0,
  "currency": "USD",
  "in_stock": false,
  "source_url": "https://allbirds.com/products/mens-golf-dasher-blizzard-burnt-olive",
  "source": "shopify",
  "compare_at_price": 150.0,
  "discount_pct": 30,
  "on_sale": true,
  "image_url": "https://cdn.shopify.com/s/files/1/1104/4168/files/A12456_26Q1_Golf-Dasher-Blizzard-Burnt-Olive-Medium-Gm_PDP_LEFT_b0afba41-32ae-4837-8cd2-0458cac0c22b.png?v=1765238044",
  "brand": "Allbirds",
  "product_type": "Shoes",
  "sku": "A12457M080",
  "record_id": "mens-golf-dasher-blizzard-burnt-olive:41271028416592",
  "change_type": "new",
  "why_it_matters": "New listing at 105.00."
}
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/amazon-price-stock-tracker").call(run_input={
    "shopifyStores": [
        "allbirds.com"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~amazon-price-stock-tracker/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"shopifyStores": ["allbirds.com"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/amazon-price-stock-tracker` as a tool.

Full documentation, pricing and the latest changes: [Amazon Price & Stock Scraper - Price, Stock, Drops](https://apify.com/om_kh/amazon-price-stock-tracker).

## Compare two full exports locally

Download the batch report REPORT.html and open it locally in a browser with JavaScript enabled. Select earlier and later complete JSON arrays from the same search. Do not use changes-only feeds. Match by source_url, name and review price, in_stock. Export the differences as CSV. The comparison runs locally and does not start another run. Missing keys and conflicting rows require review. A missing listing can reflect a collection limit.

With monitoring enabled, a price or stock change cut off by the budget remains eligible if still present on a later run.

If Amazon returns no usable product row, check source_errors for PRODUCT_DATA_MISSING and the ASIN in RUN_SUMMARY.json or the API response. Missing source data does not prove a product was removed. Monitoring keeps previous entries on partial source failures and suppresses removal alerts for that run. An available listing can still lack a price or stock value.
