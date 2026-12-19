---
title: "Facebook Ads Library Scraper API - Ad Copy, CTA, Impressions"
description: "Search Meta Ad Library for Facebook and Instagram ads. Pair ad text with destination, start date and active status. Compare ad IDs across exports. $1.95 per 1,000 ads plus $0.001 per run and separate supplier fees. Optional scheduled checks cost $0.006 per target."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Facebook Ads Library Scraper API - Ad Copy, CTA, Impressions

Search Meta Ad Library for Facebook and Instagram ads. Pair ad text with destination, start date and active status. Compare ad IDs across exports. $1.95 per 1,000 ads plus $0.001 per run and separate supplier fees. Optional scheduled checks cost $0.006 per target.

**Run it on Apify:** [https://apify.com/om_kh/facebook-ads-library-scraper](https://apify.com/om_kh/facebook-ads-library-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## Try this example

**[Check where a competitor's Facebook ad sends shoppers](https://apify.com/om_kh/facebook-ads-library-scraper/examples/vigia-ads-library-monitor-quickstart)**

Start with Nike. Read the creative beside its landing URL. Save the ad ID before comparing next week's export.

**Fields to compare**

`page_name` · `creative` · `landing_url` · `start_date` · `is_active` · `ad_id`

The 2 December 2026 test returned 14 ad rows with text and landing links. The full export also contained the call to action. Availability varies by ad.

**Can I see which ad made the most sales?**

No. An active ad or a long run does not prove performance. This example shows creative and destination when available. Spend, clicks and conversions are not guaranteed.

## In short

| | |
|---|---|
| **You give** | Facebook page names |
| **We do** | Read the advertiser's ads in Meta's public Ad Library |
| **You get** | One row per ad: text, headline, call to action, landing page, format, platforms (Facebook, Instagram...), impressions band, page likes and dates, plus every field the supplier returns (`source_data`) |
| **It costs** | $1.95 per 1,000 ads + $0.001 per run. Optional scheduled monitoring: +$0.006 per check (one-off runs never pay it). Apify also bills the supplier Actor `jmlp/meta-ad-library-scraper` that this robot runs for you, at its own price (about $0.15 per 1,000 results). The first 10 results of every run are free of this robot's fee. The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Sign in to Facebook |
| **What others don't do** | Monitor mode compares each run with the last one: new ads, edited creatives, ads that stopped, and a long-running ad flag (a likely winner), instead of a one-off dump. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `pageNames` | array | Meta Page names (or Page URLs) whose public Ad Library entries you want monitored. |
| `currentAds` | array | Skip the chained Meta Ad Library fetch and pass ad data directly. |
| `previousAds` | array | Ads from the prior run; used to identify changes when not using persistent monitor mode. |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
| `sources` | array | Declare every upstream source before this run. Default: `[{"name": "Chained Meta Ad Library actor", "authorization": `. |
| `monitorEnabled` | boolean | The first monitored run stores a free baseline. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice, so separate targets never share state. |

## Example output

A row as shown in the Actor's README:

```json
{
  "ad_id": "1077427058038979",
  "page_name": "Nike",
  "creative": "Meus looks favoritos são a combinação perfeita entre o esportivo e o casual 😮‍💨 @nikesportswear \nAs fotos são do melhor fotógrafo do mund...",
  "landing_url": "https://www.nike.com.br/busca?term=initiator",
  "is_active": true,
  "start_date": "2026-08-14T07:00:00Z",
  "ad_archive_id": "1077427058038979",
  "page_id": "15087023444",
  "has_user_reported": "(hidden here)",
  "page_is_deleted": false,
  "categories": [
    "UNKNOWN"
  ],
  "collation_count": 1,
  "collation_id": "1617744163243628",
  "contains_digital_created_media": false,
  "contains_sensitive_content": false,
  "end_date": 1792998000,
  "gated_type": "ELIGIBLE",
  "hide_data_status": "NONE",
  "is_aaa_eligible": false,
  "publisher_platform": [
    "FACEBOOK",
    "INSTAGRAM"
  ],
  "snapshot_branded_content_page_id": "15087023444",
  "snapshot_branded_content_page_is_deleted": false,
  "snapshot_branded_content_page_profile_uri": "https://www.facebook.com/nike/",
  "snapshot_branded_content_page_name": "Nike",
  "snapshot_page_id": "15087023444",
  "snapshot_page_is_deleted": false,
  "snapshot_page_profile_uri": "https://www.facebook.com/nike/",
  "snapshot_page_name": "Nike",
  "snapshot_page_profile_picture_url": "(hidden here)",
  "snapshot_body_text": "Meus looks favoritos são a combinação perfeita entre o esportivo e o casual 😮‍💨 @nikesportswear \nAs fotos são do melhor fotógrafo do mund...",
  "snapshot_is_reshared": false,
  "snapshot_caption": "nike.com.br",
  "snapshot_cards_count": 8,
  "snapshot_cards_title": [
    "initiator - Nike",
    "initiator - Nike"
  ],
  "snapshot_cta_text": "Shop now",
  "snapshot_cta_type": "SHOP_NOW",
  ...
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/facebook-ads-library-scraper").call(run_input={
    "pageNames": [
        "Nike",
        "Allbirds"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~facebook-ads-library-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"pageNames": ["Nike", "Allbirds"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/facebook-ads-library-scraper` as a tool.

Full documentation, pricing and the latest changes: [Facebook Ads Library Scraper API - Ad Copy, CTA, Impressions](https://apify.com/om_kh/facebook-ads-library-scraper).
