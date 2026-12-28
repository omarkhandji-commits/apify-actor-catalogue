---
title: "YouTube Creator Lead Finder - Views, Niche, Email"
description: "Find YouTube creators by niche via API. Shortlist channels by median recent views, subscribers and posting frequency. Check public contacts at the source. No YouTube login. $4 per 1,000 qualified creators + $0.002 per verified contact + $0.002 per run. Supplier fees apply."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# YouTube Creator Lead Finder - Views, Niche, Email

Find YouTube creators by niche via API. Shortlist channels by median recent views, subscribers and posting frequency. Check public contacts at the source. No YouTube login. $4 per 1,000 qualified creators + $0.002 per verified contact + $0.002 per run. Supplier fees apply.

**Run it on Apify:** [https://apify.com/om_kh/youtube-creator-lead-finder](https://apify.com/om_kh/youtube-creator-lead-finder) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## Check creator fit before contacting anyone

Compare subscriber count and recent median views. Unavailable channels are excluded from qualified results. A public contact is not guaranteed.

**Key results**

**Title** (`title`) · **Subscribers** (`subscriber_count`) · **Median views** (`median_recent_views`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`business_contact`, `channel_url`, `country`, `engagement_rate`, `qualification_score`, `social_links`. Availability depends on the selected mode and source.

## Additional export fields by mode

The following keys also appeared in our test. A different search or source may omit them.

- `channel_id`, `evidence`, `joined_at`, `last_video_at`, `posting_cadence_days`
- `score_reasons`, `subscriber_band`, `total_views`, `video_count`, `videos_last_90d`
- `website_links`

## Try this example

**[Find mid-sized YouTube channels for an app launch](https://apify.com/om_kh/youtube-creator-lead-finder/examples/find-youtube-creators-by-niche)**

Search for productivity apps, request 10,000 to 100,000 subscribers and check up to five channels. Compare median views before considering a partnership.

**Fields to compare**

`subscriber_count` · `median_recent_views` · `engagement_rate` · `channel_url`

The subscriber limits are inclusive. Both the standard run and API request check them before charging the creator fee. Supplier costs for discovery can still apply. Leave the language field empty unless you want to exclude channels without a declared language.

**Will five candidates give me five contacts?**

No. The limit counts candidates checked. A channel outside the range or with an unknown subscriber count cannot pass the subscriber filter. A matching channel may have no public contact.

## In short

| | |
|---|---|
| **You give** | A niche or a list of YouTube channels |
| **We do** | Measure each creator and keep only the ones worth contacting |
| **You get** | One row per creator: exact subscribers, country, engagement rate, median recent views, posting cadence, last video, social links and a public business contact with its source link, plus a score with its reasons |
| **It costs** | $4 per 1,000 qualified creators + $0.002 per verified contact + $0.002 per run (Apify charges the start fee of $0.001 per GB of memory, and this robot uses 2 GB by default: measured on 26 December 2026, 10 creators in 21 to 29 seconds instead of 62 to 107 with 512 MB). Apify also bills the supplier Actor `streamers/youtube-channel-scraper` that this robot runs for you, at its own price (about $1.30 per 1,000 results). An item that returns an error is never charged. The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Read emails hidden behind YouTube's "View email address" button, or send messages. It also does not squeeze a very long list into one run: when under about 7 minutes of run time remain, it stops starting new channels (see the FAQ) |
| **What others don't do** | Gives each creator a score, median recent views, posting cadence, language and a public business contact with the page where it was found. Monitor mode returns only new creators. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `keywords` | array | Niches to search for creators in, e.g. 'home coffee roasting'. Default: `["productivity apps"]`. |
| `channelUrls` | array | Channels you already have. Default: `["https://www.youtube.com/@mkbhd"]`. |
| `minSubscribers` | integer | Include channels with at least this many subscribers. |
| `maxSubscribers` | integer | Include channels up to and including this subscriber count. |
| `minMedianRecentViews` | integer | Skip channels whose recent videos median below this view count. Default: `0`. |
| `languages` | array | Match declared languages by ISO code, e.g. en, fr, es. |
| `activeWithinDays` | integer | Exclude channels with no video published in this many days. Default: `90`. |
| `requireContact` | boolean | Off (default): deliver every qualified channel, contact or not -- 'contact-verified' is billed only when one is actually found. Default: `false`. |
| `maxResults` | integer | Maximum channels to check before filters. Default: `100`. |
| `monitorEnabled` | boolean | On later runs with the same Monitor ID, deliver only creators not seen before. Default: `false`. |
| `monitorId` | string | Groups runs into one monitored target. |
| `maxTotalChargeUsd` | number | Hard ceiling on what this run can bill you. |

## Example output

A row as shown in the Actor's README:

```json
{
  "status": "ok",
  "channel_id": "UC8raOG7HXJoCUygx219fU4A",
  "channel_url": "http://www.youtube.com/@ChrisLawley",
  "title": "Christopher Lawley",
  "subscriber_band": "macro",
  "subscriber_count": 206000,
  "median_recent_views": 23183,
  "engagement_rate": 0.0316,
  "videos_last_90d": 15,
  "posting_cadence_days": 9.7,
  "country": "United States",
  "total_views": 40432232,
  "video_count": 450,
  "joined_at": "2015-10-15",
  "last_video_at": "2026-09-14T18:28:20Z",
  "topics": [
    "Technology",
    "Tech"
  ],
  "social_links": [
    "https://instagram.com/chrislawley_"
  ],
  "website_links": [
    "https://chrislawley.me",
    "https://theuntitled.site"
  ],
  "business_contact": {
    "email": "(hidden here)",
    "kind": "business_email",
    "source": "https://www.youtube.com/channel/UC8raOG7HXJoCUygx219fU4A",
    "verification_level": "mx_valid"
  },
  "qualification_score": 98,
  "score_reasons": [
    "median recent views 23,183 (30 pts)",
    "engagement rate 3.16% (20 pts)"
  ]
}
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/youtube-creator-lead-finder").call(run_input={
    "keywords": [
        "productivity apps"
    ],
    "channelUrls": [
        "https://www.youtube.com/@mkbhd"
    ],
    "maxResults": 10
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~youtube-creator-lead-finder/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["productivity apps"], "channelUrls": ["https://www.youtube.com/@mkbhd"], "maxResults": 10}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/youtube-creator-lead-finder` as a tool.

Full documentation, pricing and the latest changes: [YouTube Creator Lead Finder - Views, Niche, Email](https://apify.com/om_kh/youtube-creator-lead-finder).
