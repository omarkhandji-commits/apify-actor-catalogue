---
title: "Monitor Shopify stock and compare product feedback"
description: "Track price and availability, group complaints from available reviews and check minimum order quantities before comparing suppliers."
---

[All examples](../examples-by-need.md) · [Catalogue home](../index.md)

# Monitor Shopify stock and compare product feedback

A shop manager needs to tell a restock from a different product variant. Record the URL, variant, currency and availability. Run the same check later and compare like with like. Save evidence for each change before adjusting your own listing.

## What to record

[Compare two JSON exports](../compare-exports.html) in your browser. Use a unique field and keep the same search settings for both runs. Only matched rows can show a field change.

For sourcing, compare the tier for your actual order quantity. For feedback, read several reviews behind each complaint label. These are separate checks. A price change cannot tell you why a customer returned an item.

## Check a Shopify product for a restock

Open the Allbirds example. Keep the product URL fixed, save a baseline and check the same item again before acting on a change.

**Fields to compare**

`name` · `price` · `in_stock` · `change_type` · `source_url`

**Can I see prices from before my first check?**

The tracker builds a history from your observations. A first price is a baseline. Compare the same variant and currency when reviewing later changes.

$0.50 per 1,000 products + supplier fees. Monitoring adds $0.005 per check.

**[Open the example on Apify](https://apify.com/om_kh/amazon-price-stock-tracker/examples/vigia-price-stock-delta-quickstart)** · [Review inputs and pricing](../actors/amazon-price-stock-tracker.md)

## Triage product complaints on Amazon

Start with the sample ASIN. Sort by severity and read the original wording before grouping repeated complaints for your product team.

**Fields to compare**

`asin` · `topic` · `severity` · `verified` · `text`

**Does a common topic measure the defect rate?**

No. The available reviews are a sample. Use them to identify issues to investigate and keep the ASIN with every excerpt.

$0.45 per 1,000 reviews + $0.001 per run + supplier fees. Monitoring adds $0.008 per check.

**[Open the example on Apify](https://apify.com/om_kh/amazon-reviews-scraper/examples/vigia-amazon-review-intelligence-quickstart)** · [Review inputs and pricing](../actors/amazon-reviews-scraper.md)

## Compare minimum orders for wholesale phone cases

Search for phone cases. Check the minimum order against your target quantity before comparing prices in the same currency.

**Fields to compare**

`title` · `min_order_qty` · `currency` · `supplier_type` · `product_url`

**Does the lowest tier include shipping and customs?**

A listed quantity price is only one part of the cost. Check the tier, delivery, duties and seller terms before comparing quotes.

$0.0028 per product + $0.002 per verified supplier + $0.0008 per tier + $0.001 per run + supplier fees.

**[Open the example on Apify](https://apify.com/om_kh/1688-wholesale-supplier-scraper/examples/1688-wholesale-supplier-scraper-phone-case)** · [Review inputs and pricing](../actors/1688-wholesale-supplier-scraper.md)

## Before scaling up

Check a few source links and compare the number of usable rows with the amount charged. Missing fields and incomplete results should be reviewed separately.
