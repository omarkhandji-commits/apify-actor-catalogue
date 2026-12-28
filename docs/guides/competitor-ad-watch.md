---
title: "How to compare a competitor’s LinkedIn ads week by week"
description: "Compare creative, formats and ad links by advertiser in LinkedIn’s public library. Keep a weekly record of what changed without guessing spend."
---

[All examples](../examples-by-need.md) · [Catalogue home](../index.md)

# How to compare a competitor’s LinkedIn ads week by week

A paid media team wants to know which messages a competitor has started testing in Germany. Start with one advertiser and keep the same country each week. Record the search date and compare each ad URL with the previous export.

## Which LinkedIn ads should I check this week?

[Compare three fictional ads and download the CSV](../read-results.html?demo=1#linkedin-ad-library-scraper). This opens a sample in your browser without starting a paid run.

Choose **All original rows** and **Save visible columns as CSV**. The workshop ad asks for registrations. The video asks people to watch. The checklist asks for downloads. The checklist has no impression range. Keep that cell blank when reporting reach.

For your own two exports, match rows by `adUrl`. Mark a new URL as *first seen in this sample*. A five-ad limit can hide an older ad. An impression range cannot tell you the budget, clicks or sales.

## What to record

[Compare two JSON exports](../compare-exports.html) in your browser. Use a unique field and keep the same search settings for both runs. Only matched rows can show a field change.

The HubSpot check on 18 December 2026 returned five rows for a broad name match. A partner’s name contained HubSpot. Applying the exact name returned three HubSpot ads, with image and video formats. All three had dates and impression data in this German sample. Coverage varies.

## Compare HubSpot ads in Germany

Use HubSpot as the exact advertiser in Germany, with the last 30 days and a five-ad limit. Compare ad links between weekly exports to spot creative you have not seen before.

**Fields to compare**

`advertiser` · `format` · `callToAction` · `adUrl` · `totalImpressions`

**Why use an exact advertiser match?**

A broad HubSpot search can include partners. Exact matching keeps the selected advertiser. Delivery data varies by region. Spend and clicks are unavailable.

$1 per 1,000 ads at the base rate, no start fee. Up to 20 eligible ads per run are exempt from the result fee, capped at half rounded down.

**[Open the example on Apify](https://apify.com/om_kh/linkedin-ad-library-scraper/examples/linkedin-ad-library-scraper-crm)** · [Review inputs and pricing](../actors/linkedin-ad-library-scraper.md)

## Build a publisher list for a news briefing

Replace artificial intelligence with your topic. Group stories by publisher and inspect the original links before counting independent coverage.

**Fields to compare**

`title` · `sourceDomain` · `sourceUrl` · `published_at`

**How can I avoid counting syndicated stories twice?**

Compare the publisher URLs and headlines. Multiple articles can repeat one announcement, so check the source before treating each as independent reporting.

$3 per 1,000 articles.

**[Open the example on Apify](https://apify.com/om_kh/google-news-scraper/examples/google-news-single-topic-search)** · [Review inputs and pricing](../actors/google-news-scraper.md)

## Spot requests for alternatives on X

Replace OpenAI with your product or category. Sort by signal score and review the original conversation before counting an opportunity.

**Fields to compare**

`text` · `buying_signal_type` · `buying_signal_score` · `buying_signal_reason` · `url`

**Is a high score a confirmed buyer?**

No. A complaint can be a request for support. Review the linked post and count only explicit requests for a product or alternative.

$0.32 per 1,000 posts + supplier fees. Monitoring adds $0.005 per check.

**[Open the example on Apify](https://apify.com/om_kh/twitter-x-search-scraper/examples/vigia-x-keyword-monitor-quickstart)** · [Review inputs and pricing](../actors/twitter-x-search-scraper.md)

## Before scaling up

Check a few source links and compare the number of usable rows with the amount charged. Missing fields and incomplete results should be reviewed separately.

<small>Anonymous totals for demo views, sample downloads and clicks to Apify. No tracking cookies. <a href="/apify-actor-catalogue/measurement.html">How counting works</a></small>
<script defer src="/apify-actor-catalogue/events.js" data-endpoint="https://omkh-catalogue-count.catalogue-stats.workers.dev/count"></script>
