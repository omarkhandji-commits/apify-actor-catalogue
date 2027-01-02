---
layout: exercise
lang: en
title: "Compare Google Hotels rates in Google Sheets without counting blanks as zero"
description: "Use a sample CSV to compare hotel prices for the same stay, handle empty rates and avoid mixing currencies, taxes or cancellation terms."
---

[SilentCoreTech](https://silentcoretech.com/products/data-robots/) · [Guides](index.md)

# Compare Google Hotels rates in Google Sheets without counting blanks as zero

[See sample fields and inputs](../actors/google-hotels-scraper.html)

The cheapest quoted night in [this four-row CSV](../sheet-kit/csv/google-hotels-scraper.csv) is **112 USD**. Park Inn has no quote and Harbour House appears twice. Treating a missing quote as zero would pick the wrong hotel.

[Inspect the fictional rates](../sheet-kit/?src=guide#google-hotels-scraper)

## Check what a price includes

Use a separate tab for each set of dates. Record the destination, check-in, check-out, occupancy, room type, refund terms and whether taxes are included. These are comparison notes to keep yourself. The practice file has only `name`, `pricePerNight` and `currency`.

With those fields in columns A to C, this formula finds the lowest positive numeric USD rate. A missing result remains explicit.

```
=IFERROR(MIN(FILTER(B2:B,ISNUMBER(B2:B),B2:B>0,C2:C="USD")),"No comparable quote")
```

Check the winning row against the booking source. A hotel name alone cannot identify a room or a specific quote.

## Compare the same stay again

Choose [n8n](../workflows/n8n/google-hotels-prices-to-google-sheets.json) or [Make](../workflows/make/google-hotels-prices.make-blueprint.json). Save the collection date separately and compare like-for-like offers. A new cheapest room may reflect different inventory.

[Review Google Hotels fees and available inputs](https://apify.com/om_kh/google-hotels-scraper) before running a live search. Downloading the practice file is free.
