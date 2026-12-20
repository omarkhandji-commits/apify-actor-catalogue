---
title: "Best Google Hotels Scraper in 2026 — Success Rates, Prices and a 3-City Test"
description: "Which Google Hotels scraper works reliably and returns every booking site's price? Store success rates, price per 1,000 hotels, and a dated test on Paris, New York and Tokyo."
---

[← All guides](index.md) · [All Actors](../all-actors.md)

# Best Google Hotels Scraper in 2026 — Success Rates, Prices and a 3-City Test

*Written by the maker of the Google Hotels Scraper (om_kh). Store figures are public and anyone can check them.*

## Compare five hotels for the same stay

A low nightly rate is useful only when the dates, occupancy, currency and fees match. Start with one destination and two adults. In our October 17, 2026 comparison, both tools returned 90 properties. Our detailed search averaged about 20 offers per hotel and took 92 seconds. The other tool returned one rate per hotel in 24 seconds. Check the offers on the booking site before making a decision.

[Try three fictional rows without a run](../read-results.html?demo=1#google-hotels-scraper) · [See the current terms and fields](../actors/google-hotels-scraper.md#in-short) · [Open Google Hotels on Apify](https://apify.com/om_kh/google-hotels-scraper)

## Three real results from one public search

**Which stay costs less after tax?** One night in Lisbon, February 9 to 10, 2027, two adults, USD. The December 20, 2026 UTC local test returned five properties. Here are three of those results with the names removed. For property B, the nightly figure was $75.19 and the stay total including taxes was $88.25. That is a $13.06 difference. Compare the total for the same stay, then check cancellation terms and any fees due at the property.

These are recorded search results, not current offers. Prices and room availability can change.

| Property | Guest rating | Nightly USD before tax | Stay total USD incl. tax |
| --- | --- | --- | --- |
| A | 4.6 | 130.50 | 146.59 |
| B | 4.4 | 75.19 | 88.25 |
| C | 4.3 | 13.86 | 23.24 |

[Download these three rows as CSV](../examples/google-hotels-scraper-sample.csv) · [Check live pricing and run on Apify](https://apify.com/om_kh/google-hotels-scraper)

**Cost of the example.** This search was run locally, with no Apify execution charge. At the December 20, 2026 base rate for a standard Apify search, five results would cost $0.007 including the $0.001 start fee. Two of the five are free under the half-run limit. The other three are $0.002 each. Detailed booking offers, discounts and later rates can change that estimate. Check the live pricing tab before running.

**Reproduce the search**

Replace both dates with a future stay before running. Use the same currency, occupancy and dates for each comparison.

```json
{
  "locations": [
    "Lisbon, Portugal"
  ],
  "adults": 2,
  "currency": "USD",
  "language": "en",
  "country": "us",
  "maxHotelsPerLocation": 5,
  "checkInDate": "2027-02-09",
  "checkOutDate": "2027-02-10",
  "includePrices": false
}
```

1. Add your check-in and check-out dates in the form. Confirm the dates on the results and check the price shown on Apify before starting. Up to 20 properties are included, limited to half the results rounded down. A $0.001 start fee applies.
2. Export full JSON and [open it in the local reader](../read-results.html#google-hotels-scraper). Choose **All key fields present** for rows with a property name, nightly rate and currency. Save that selection as CSV. A blank rate is unknown.
3. Check **Missing or unconfirmed fields** and **Reported errors** separately. For a comparison of booking sites, turn on `includePrices` and review the different rate before running.

The figures below are dated comparisons. Rates, availability and Store reliability can change.

## Which Google Hotels scraper is the most reliable?

On 2026-10-17, the most-used Google Hotels Actor on the Apify Store (zerobreak/google-hotels-scraper, 522 users a month) had **67% of its runs succeed** over the last 30 days: 28,281 of 42,495, with 14,207 failed. All runs of the **[Google Hotels Scraper (om_kh)](https://apify.com/om_kh/google-hotels-scraper)** succeeded over the same period. In a test that day it returned **90 of 90 hotels in 92 seconds**, with about **20 booking-site offers per hotel**.

## The main Google Hotels scrapers on Apify

Store figures read on 2026-10-17. Prices are the free-plan prices.

| Actor | Users (30 days) | Rating | Runs that succeed (30 days) | Price |
|---|---|---|---|---|
| zerobreak / Google Hotels Scraper | 522 | 5.0 (7 reviews) | 67% | $4.99 per 1,000 results |
| kestrel / Google Hotels Prices | 67 | — | 99% | $4 per 1,000 hotels + $2 per 1,000 offers |
| johnvc / Google Hotels Search Scraper | 60 | 5.0 (5 reviews) | 100% | $0.02 per run + $0.02 per page, plus photos and reviews |
| **om_kh / Google Hotels Scraper** | new | — | **100%** | **$0.40 per 1,000 hotels, $0.80 with every site's prices, from 5 January 2027** (before: $2 / $4) |

## The 3-city test

Paris, New York and Tokyo, 30 hotels each, 2 adults, 20 to 22 November 2026, prices in USD, with every booking site's price on.

| | Result |
|---|---|
| Hotels returned | 90 of 90 |
| With a price for these dates | 88 (2 had no offer) |
| Booking-site offers per hotel | about 20, with the cheapest site marked |
| Hotel's own website price | 54 hotels |
| Rating, review count, nearby places | 89 or 90 of 90 |
| Time | 92 s |

## Head to head, same input

Run on 2026-10-17 with both tools, same evening.

| | om_kh | zerobreak/google-hotels-scraper |
|---|---|---|
| Hotels | 90 of 90 | 90 of 90 |
| Prices per hotel | **about 20, one per booking site** | 1 |
| Hotel's own website price | **54 hotels** | no |
| Time | 92 s | **24 s** |
| Cost (prices of 17 October 2026) | **$0.36** with every site's prices | $0.39 |

## Which one should I pick?

- **Rate shopping, price parity or travel apps:** you need every site's price and runs that do not fail. In these figures that is the [Google Hotels Scraper (om_kh)](https://apify.com/om_kh/google-hotels-scraper).
- **A one-off list of hotels:** any tool with a high success rate works.

## Does it work with n8n, Make or an AI agent?

[Download the n8n workflow for Google Sheets](../workflows/n8n/google-hotels-prices-to-google-sheets.json) · [Inspect the JSON on GitHub](https://github.com/omarkhandji-commits/apify-actor-catalogue/blob/master/docs/workflows/n8n/google-hotels-prices-to-google-sheets.json)

Import the file into n8n and leave scheduling off while you review it. Connect your own header credential inside n8n and choose a test sheet. Set your destination, occupancy and dates before running. Use the same currency for every stay. Recheck taxes and the final booking page. The template sets a $0.50 input limit for **each run**. Review current charges before starting. Never share credentials or include them in exported workflows.


Yes, through the Apify API. It also works as an MCP tool: add `om_kh/google-hotels-scraper` at `https://mcp.apify.com`.

<script type="application/ld+json">
{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": "Which Google Hotels scraper is the most reliable?", "acceptedAnswer": {"@type": "Answer", "text": "On 2026-10-17 the most-used Google Hotels Actor on the Apify Store had 67% of its runs succeed over 30 days, with 14,207 failed. All runs of the Google Hotels Scraper by om_kh succeeded, and a test on Paris, New York and Tokyo returned 90 of 90 hotels in 92 seconds with about 20 booking-site offers per hotel."}}, {"@type": "Question", "name": "Can I get prices from every booking site on Google Hotels?", "acceptedAnswer": {"@type": "Answer", "text": "Yes. With prices on, each hotel row lists one offer per booking site (Booking.com, Expedia, Agoda, the hotel's own site...), nightly and total, with the cheapest site marked. $0.80 per 1,000 hotels from 5 January 2027 (before: $4)."}}]}
</script>

<small>Anonymous totals for demo views, sample downloads and clicks to Apify. No tracking cookies. <a href="/apify-actor-catalogue/measurement.html">How counting works</a></small>
<script defer src="/apify-actor-catalogue/events.js" data-endpoint="https://omkh-catalogue-count.catalogue-stats.workers.dev/count"></script>
