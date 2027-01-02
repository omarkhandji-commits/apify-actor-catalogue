---
title: "TikTok Hashtag Posts Scraper - Views, Creator Bio, Music"
description: "TikTok hashtag analytics for public videos. Compare views, comments, shares, saves and engagement by clip. Export captions, URLs, duration, music and creator bios. Monitor new videos only. $0.25 per 1,000 videos + $0.001 per run + supplier fees. Monitoring adds $0.005 per check."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# TikTok Hashtag Posts Scraper - Views, Creator Bio, Music

TikTok hashtag analytics for public videos. Compare views, comments, shares, saves and engagement by clip. Export captions, URLs, duration, music and creator bios. Monitor new videos only. $0.25 per 1,000 videos + $0.001 per run + supplier fees. Monitoring adds $0.005 per check.

**Run it on Apify:** [https://apify.com/om_kh/vigia-tiktok-hashtag-monitor](https://apify.com/om_kh/vigia-tiktok-hashtag-monitor) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

[Check an existing JSON export](../read-results.html#vigia-tiktok-hashtag-monitor) in your browser. The original file stays unchanged.

## How the allowance works

With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | TikTok hashtags |
| **We do** | Read the videos posted under each hashtag |
| **You get** | One row per video: caption, link, views, comments, shares, saves, length and music, plus the creator's name, bio, total likes and verified badge, plus every field the supplier returns (`source_data`) |
| **It costs** | $0.25 per 1,000 videos + $0.001 per run. Optional scheduled monitoring: +$0.005 per check (one-off runs never pay it). Apify also bills the supplier Actor `apidojo/tiktok-scraper` that this robot runs for you, at its own price (about $0.30 per 1,000 results). Up to 10 results per run are exempt from the result fee (at most half, rounded down). The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Sign in, use your account, or read private content |
| **What others don't do** | Flags hashtags that are taking off, adds an engagement rate to each video and the creator's bio and followers. Monitor mode returns only new videos since your last run. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `hashtags` | array | Hashtags to monitor (with or without the # sign). |
| `maxResults` | integer | How many results to read for each hashtag: 1 to 500. Default: `20`. |
| `currentItems` | array | Skip the chained fetch and pass records directly (no upstream call, no fetch fee). |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
| `sources` | array | Kept for older integrations. You can ignore it. |
| `monitorEnabled` | boolean | The first monitored run saves a baseline and delivers no rows (the monitoring check fee still applies). An item published more than 7 days before your previous run is not counted as new. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice, so separate targets never share state. |

## Example output

A row as shown in the Actor's README:

```json
{
  "record_id": "7672826736773565718",
  "query_id": "tiktokmademebuyit",
  "title": "It just stays on the skin so much longer so no more filling in brows #browtint #eyebrowtint #eyebrows #makeuphacks",
  "url": "https://www.tiktok.com/@emilyruthc/video/7672826736773565718",
  "text": "It just stays on the skin so much longer so no more filling in brows #browtint #eyebrowtint #eyebrows #makeuphacks",
  "author": "(hidden here)",
  "published_at": "2026-08-11T17:26:33.000Z",
  "score": 17038,
  "engagement_rate": 0.0045,
  "hashtag_count": 4,
  "inputSource": "https://www.tiktok.com/tag/tiktokmademebuyit",
  "views": 5021888,
  "comments": 57,
  "shares": 1144,
  "bookmarks": 4318,
  "hashtags": [
    "browtint",
    "eyebrowtint"
  ],
  "uploadedAt": 1786469193,
  "channel_id": "6683923853058524166",
  "channel_name": "Emily Ruth",
  "channel_bio": "emilyruthc.contact@gmail.com\nyes it's me again x",
  "channel_avatar": "(hidden here)",
  "channel_verified": true,
  "channel_url": "https://www.tiktok.com/@emilyruthc",
  "channel_likes": 0,
  "video_width": 576,
  "video_height": 1024,
  "video_ratio": "540p",
  "video_duration": 12.734,
  "video_url": "https://v45-eu.tiktokcdn.com/a8ed545f5059ce41df083a51f13b744c/6ae0d48d/video/tos/no1a/tos-no1a-ve-0068c001-no/ow7BdEnyvl1BAQiWiTVIG7ztYEB...",
  "video_cover": "https://p16-common-sign.tiktokcdn.com/tos-no1a-p-0037-no/oYH9IgtgGNGOrDb2AIeTAkICNLbO4ULIeIsjet~tplv-tiktokx-origin.image?dr=1370&refresh...",
  "song_id": "7611931557393861392",
  "song_title": "âm thanh gốc - cent2_aep",
  "song_artist": "CENT",
  "song_duration": 23,
  "song_cover": "https://p16-common-sign.tiktokcdn.com/tos-alisg-avt-0068/f5068a609f9862a866d51849da480cc5~tplv-tiktokx-cropcenter-q:1080:1080:q70.webp?dr..."
}
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/vigia-tiktok-hashtag-monitor").call(run_input={
    "hashtags": [
        "tiktokmademebuyit",
        "yourbrand"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~vigia-tiktok-hashtag-monitor/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"hashtags": ["tiktokmademebuyit", "yourbrand"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/vigia-tiktok-hashtag-monitor` as a tool.

Full documentation, pricing and the latest changes: [TikTok Hashtag Posts Scraper - Views, Creator Bio, Music](https://apify.com/om_kh/vigia-tiktok-hashtag-monitor).

## Compare two full exports locally

Download the batch report REPORT.html and open it locally in a browser with JavaScript enabled. Select earlier and later complete JSON arrays from the same search. Do not use changes-only feeds. Match by url and review views, score. Export the differences as CSV. The comparison runs locally and does not start another run. Missing keys and conflicting rows require review. A missing listing can reflect a collection limit.
