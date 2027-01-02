---
title: "Facebook Ads Library Scraper API - Ad Copy, CTA, Impressions"
description: "Facebook Ads Library scraper API for Meta ad research. Compare Facebook and Instagram ad copy, headlines, CTA buttons and landing pages. Monitor changes by ad ID and check dates. $1.95 per 1,000 ads plus $0.001 per run and separate supplier fees. Optional scheduled checks cost $0.006 per target."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Facebook Ads Library Scraper API - Ad Copy, CTA, Impressions

Facebook Ads Library scraper API for Meta ad research. Compare Facebook and Instagram ad copy, headlines, CTA buttons and landing pages. Monitor changes by ad ID and check dates. $1.95 per 1,000 ads plus $0.001 per run and separate supplier fees. Optional scheduled checks cost $0.006 per target.

**Run it on Apify:** [https://apify.com/om_kh/facebook-ads-library-scraper](https://apify.com/om_kh/facebook-ads-library-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## Check where each ad sends a customer

Read the creative beside its landing page. The full export can also contain the call to action and publisher platforms. Active status does not show campaign profitability.

**Key results**

**Page name** (`page_name`) · **Creative** (`creative`) · **Button text** (`snapshot_cta_text`) · **Landing url** (`landing_url`) · **Platforms** (`publisher_platform`) · **Active?** (`is_active`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`ad_archive_id`, `ad_id`, `contains_digital_created_media`, `contains_sensitive_content`, `has_user_reported`, `page_id`. Availability depends on the selected mode and source.

## Additional export fields by mode

The following keys also appeared in our test. A different search or source may omit them.

- `page_is_deleted`, `start_date`, `collation_count`, `collation_id`, `categories`
- `change_type`, `creative_fingerprint`, `end_date`, `gated_type`, `impressions_with_index_impressions_index`
- `is_aaa_eligible`, `long_running_creative`, `regional_regulation_data_finserv_is_deemed_finserv`, `regional_regulation_data_finserv_is_limited_delivery`, `regional_regulation_data_tw_anti_scam_is_limited_delivery`
- `runs_seen`, `schema_version`, `snapshot_body_text`, `snapshot_caption`, `snapshot_cards_count`
- `snapshot_cards_title`, `snapshot_cta_type`, `snapshot_display_format`, `snapshot_is_reshared`, `snapshot_link_url`
- `snapshot_page_categories`, `snapshot_page_id`, `snapshot_page_is_deleted`, `snapshot_page_like_count`, `snapshot_page_name`
- `snapshot_page_profile_picture_url`, `snapshot_page_profile_uri`, `snapshot_title`, `why_it_matters`, `snapshot_branded_content_page_id`
- `snapshot_branded_content_page_is_deleted`, `snapshot_branded_content_page_name`, `snapshot_branded_content_page_profile_uri`, `snapshot_link_description`

## Try this example

**[Check where a competitor's Facebook ad sends shoppers](https://apify.com/om_kh/facebook-ads-library-scraper/examples/vigia-ads-library-monitor-quickstart)**

Start with Nike. Read the creative beside its landing URL. Save the ad ID before comparing next week's export.

**Fields to compare**

`page_name` · `creative` · `landing_url` · `start_date` · `is_active` · `ad_id`

The 2 December 2026 test returned 14 ad rows with text and landing links. The full export also contained the call to action. Availability varies by ad.

**Can I see which ad made the most sales?**

No. An active ad or a long run does not prove performance. This example shows creative and destination when available. Spend, clicks and conversions are not guaranteed.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Facebook page names |
| **We do** | Read the advertiser's ads in Meta's public Ad Library |
| **You get** | One row per ad: text, headline, call to action, landing page, format, platforms (Facebook, Instagram...), impressions band, page likes and dates, a direct link to the ad in Meta's library, plus every field the supplier returns (`source_data`) |
| **It costs** | $1.95 per 1,000 ads + $0.001 per run. Optional scheduled monitoring: +$0.006 per check (one-off runs never pay it). Apify also bills the supplier Actor `jmlp/meta-ad-library-scraper` that this robot runs for you, at its own price (about $0.15 per 1,000 results). Up to 10 results per run are exempt from the result fee (at most half, rounded down). The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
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
  "ad_library_url": "https://www.facebook.com/ads/library/?id=1077427058038979",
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
  "ends_at": "2026-10-26T07:00:00Z",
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

## Compare two full exports locally

Download the batch report REPORT.html and open it locally in a browser with JavaScript enabled. Select earlier and later complete JSON arrays from the same search. Do not use changes-only feeds. Match by ad_library_url and review creative, landing_url, is_active. Export the differences as CSV. The comparison runs locally and does not start another run. Missing keys and conflicting rows require review. A missing listing can reflect a collection limit.
