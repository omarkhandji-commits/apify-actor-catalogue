---
title: "1688 (阿里巴巴) Wholesale Supplier Scraper - Factory or Trader"
description: "Compare 1688 suppliers by MOQ and price tier before requesting a quote. Check minimum orders, currency and supplier type against the original wholesale listing. $0.0028 per product + $0.002 per verified supplier + $0.0008 per tier + $0.001 per run + supplier fees."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# 1688 (阿里巴巴) Wholesale Supplier Scraper - Factory or Trader

Compare 1688 suppliers by MOQ and price tier before requesting a quote. Check minimum orders, currency and supplier type against the original wholesale listing. $0.0028 per product + $0.002 per verified supplier + $0.0008 per tier + $0.001 per run + supplier fees.

**Run it on Apify:** [https://apify.com/om_kh/1688-wholesale-supplier-scraper](https://apify.com/om_kh/1688-wholesale-supplier-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## Check whether an order fits your budget

Compare the minimum order with your target quantity. Check the listing before relying on a supplier classification or shipping quote.

**Key results**

**Title** (`title`) · **MOQ** (`min_order_qty`) · **URL** (`product_url`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`currency`, `category_id`, `category_name`, `category_path`, `city`, `customization_supported`. Availability depends on the selected mode and source.

## Additional export fields by mode

The following keys also appeared in our test. A different search or source may omit them.

- `delivery_days`, `delivery_hours`, `description_images`, `description_url`, `dropship_enabled`
- `evidence`, `free_sample`, `images`, `is_cross_border`, `is_out_of_stock`
- `is_promoted`, `is_wholesale`, `offer_id`, `orders`, `price_max`
- `price_min`, `price_tiers`, `price_type`, `province`, `repurchase_rate`
- `return_rate`, `review_count`, `review_positive_rate`, `review_rating`, `search_keyword`
- `service_labels`, `specs`, `stock`, `supplier`, `supports_mixed_wholesale`
- `supports_sampling`, `tags`, `unit`, `unit_weight_kg`, `units_sold_recent`
- `units_sold_text`

## Try this example

**[Compare minimum orders for wholesale phone cases](https://apify.com/om_kh/1688-wholesale-supplier-scraper/examples/1688-wholesale-supplier-scraper-phone-case)**

Search for phone cases. Check the minimum order against your target quantity before comparing prices in the same currency.

**Fields to compare**

`title` · `min_order_qty` · `currency` · `supplier_type` · `product_url`

**Does the lowest tier include shipping and customs?**

A listed quantity price is only one part of the cost. Check the tier, delivery, duties and seller terms before comparing quotes.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 3 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | 1688 product links, or product keywords such as `phone case` |
| **We do** | Read each product's wholesale offer and check the seller with evidence, never a guess |
| **You get** | One row per product: the real price for each minimum order quantity (MOQ) and whether the seller is a factory or a trader, with the proof, plus every field the supplier returns (`source_data`) |
| **It costs** | $0.0028 per product + $0.002 per verified supplier + $0.0008 per price tier, + $0.001 per run. Apify also bills the supplier Actor this robot runs for you, at its own price (about $4.99 per 1,000 results). Up to 3 results per run are exempt from the result fee (at most half, rounded down); an item that returns an error is never charged. The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Sign in to 1688, place orders or contact sellers |
| **What others don't do** | Gives a factory-or-trader verdict, the real price for each MOQ tier, and a source link behind each field. Duplicates are removed. Monitor mode returns only new products. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `productUrls` | array | 1688 product URLs to fetch. |
| `keywords` | array | Product or supplier keywords, if you don't have exact URLs. Default: `["phone case"]`. |
| `supplierUrls` | array | 1688 supplier/shop URLs, if you have them. |
| `includePriceTiers` | boolean | Include minimum-order-quantity price tiers. Default: `true`. |
| `includeSupplierType` | boolean | Include a factory-or-trader verdict with its evidence basis. Default: `true`. |
| `monitorEnabled` | boolean | On later runs with the same Monitor ID, deliver only products not seen before. Default: `false`. |
| `monitorId` | string | Groups runs into one monitored target. |
| `maxTotalChargeUsd` | number | Hard ceiling on what this run can bill you. |

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/1688-wholesale-supplier-scraper").call(run_input={
    "keywords": [
        "phone case"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~1688-wholesale-supplier-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["phone case"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/1688-wholesale-supplier-scraper` as a tool.

Full documentation, pricing and the latest changes: [1688 (阿里巴巴) Wholesale Supplier Scraper - Factory or Trader](https://apify.com/om_kh/1688-wholesale-supplier-scraper).

## Compare two full exports locally

Download the batch report REPORT.html and open it locally in a browser with JavaScript enabled. Select earlier and later complete JSON arrays from the same search. Do not use changes-only feeds. Match by product_url and review price, min_order_qty. Export the differences as CSV. The comparison runs locally and does not start another run. Missing keys and conflicting rows require review. A missing listing can reflect a collection limit.
