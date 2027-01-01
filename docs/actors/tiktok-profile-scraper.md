---
title: "TikTok Profile Videos Scraper - Views, Followers, Music"
description: "Check TikTok engagement by creator. Compare public profile videos by views, likes, shares and comments. Review posting frequency and export captions and links. No TikTok login. $0.25 per 1,000 videos + $0.001 per run + supplier fees. Monitoring adds $0.005 per check."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# TikTok Profile Videos Scraper - Views, Followers, Music

Check TikTok engagement by creator. Compare public profile videos by views, likes, shares and comments. Review posting frequency and export captions and links. No TikTok login. $0.25 per 1,000 videos + $0.001 per run + supplier fees. Monitoring adds $0.005 per check.

**Run it on Apify:** [https://apify.com/om_kh/tiktok-profile-scraper](https://apify.com/om_kh/tiktok-profile-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## Identify strong videos on one profile

Compare views and comments on similar publication dates. Older videos have had more time to accumulate views.

**Key results**

**Open source** (`url`) · **Views** (`views`) · **Comments** (`comments`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`author`, `bookmarks`, `channel_bio`, `channel_id`, `channel_name`, `creator_engagement_rate_pct`. Availability depends on the selected mode and source.

## Additional export fields by mode

The following keys also appeared in our test. A different search or source may omit them.

- `creator_last_video_at`, `creator_videos_per_week`, `published_at`, `score`, `text`
- `title`, `uploadedAt`, `shares`, `channel_avatar`, `channel_followers`
- `channel_following`, `channel_likes`, `channel_links`, `channel_verified`, `channel_videos`
- `creator_videos_analyzed`, `engagement_rate`, `hashtag_count`, `inputSource`, `isPinned`
- `locationCreated`, `song_id`, `song_isCommerceMusic`, `song_isCopyrighted`, `song_original`
- `song_title`, `video_cover`, `video_duration`, `video_height`, `video_ratio`
- `video_url`, `video_width`, `song_duration`, `subtitle_languages`, `subtitle_urls`
- `collabInfo_collaborators_name`, `collabInfo_collaborators_username`, `collabInfo_shouldDisplayTag`, `mentions`, `collabInfo_collaborators_count`
- `channel_url`, `hashtags`, `song_cover`, `poi_address`, `poi_cityCode`
- `poi_cityName`, `poi_latitude`, `poi_longitude`, `poi_poiName`, `poi_regionCode`

## Try this example

**[Compare a creator's posting rhythm and video performance](https://apify.com/om_kh/tiktok-profile-scraper/examples/vigia-tiktok-profile-monitor-quickstart)**

Start with the example creator. Compare a group of recent uploads with similar publication dates, then open the strongest examples.

**Fields to compare**

`uploadedAt` · `views` · `comments` · `shares` · `url`

**Can one viral video predict the next campaign?**

No. Review a group of recent videos and look for consistent engagement. Public counts cannot establish sales or unique reach.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | TikTok usernames or profile links |
| **We do** | Read the videos of each public profile |
| **You get** | One row per video: caption, link, views, likes, comments, shares, saves, length, music and hashtags, plus the creator's followers, bio and verified badge, plus every field the supplier returns (`source_data`). **Added by us:** the creator's engagement rate, videos per week and last video date, on every row |
| **It costs** | $0.25 per 1,000 videos + $0.001 per run. Optional scheduled monitoring: +$0.005 per check (one-off runs never pay it). Apify also bills the supplier Actor `apidojo/tiktok-scraper` that this robot runs for you, at its own price (about $0.30 per 1,000 results). Up to 10 results per run are exempt from the result fee (at most half, rounded down). The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Sign in, use your account, or read private content |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `profiles` | array | TikTok usernames or profile URLs to monitor for new videos (with or without @). |
| `maxResults` | integer | How many results to read for each profile: 1 to 500. Default: `15`. |
| `currentItems` | array | Skip the chained fetch and pass records directly (no upstream call, no fetch fee). |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
| `sources` | array | Kept for older integrations. Default: `[{"name": "Chained upstream actor", "authorization": "public`. |
| `monitorEnabled` | boolean | The first monitored run stores a free baseline. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice, so separate targets never share state. |

## Example output

A row as shown in the Actor's README:

```json
{
  "record_id": "7699192373955284238",
  "query_id": "nike",
  "title": "Rise and shine. #JaMorant",
  "url": "https://www.tiktok.com/@nike/video/7699192373955284238",
  "text": "Rise and shine. #JaMorant",
  "author": "(hidden here)",
  "published_at": "2026-10-21T18:39:08.000Z",
  "score": 4691,
  "engagement_rate": 0.1099,
  "hashtag_count": 1,
  "inputSource": "https://www.tiktok.com/@nike",
  "views": 47642,
  "comments": 60,
  "shares": 186,
  "bookmarks": 301,
  "hashtags": [
    "jamorant"
  ],
  "uploadedAt": 1792607948,
  "channel_id": "208464585232822272",
  "channel_name": "Nike",
  "channel_bio": "Just Do It.",
  "channel_avatar": "(hidden here)",
  "channel_verified": false,
  "channel_followers": 9330767,
  "channel_following": "(hidden here)",
  "channel_videos": 1128,
  "channel_likes": 50305509,
  "video_width": 720,
  "video_height": 1280,
  "video_ratio": "720p",
  "video_duration": 12.654,
  "video_url": "https://v45.tiktokcdn-us.com/b5259fdd9c7aab9f791379c1ed55dbf1/6adfd76d/video/tos/useast5/tos-useast5-pve-0068-tx/oYLi2BqtIt5CpWbAaZwBfBlI...",
  "video_cover": "https://p16-common-sign.tiktokcdn-us.com/tos-useast5-p-0068-tx/oMvZYGaMIyg8E4kAVkDgLQBBoiAAtBsiIE6AP~tplv-tiktokx-cropcenter-q:300:400:q7...",
  "song_id": "7573330551328622609",
  "song_title": "Moment of Peace",
  "song_artist": "vozes da natureza & Sons da Natureza & Nature in the world & sublime vocal",
  "song_album": "Magical Nature",
  "song_duration": 56,
  "song_cover": "https://p16-common.tiktokcdn-us.com/tos-alisg-v-2774/oICRFwCMEFAAPaeAISEDsJfiIAf6ABqMDgzP9z~tplv-tiktokx-cropcenter:720:720.jpeg?dr=9584&...",
  "poi_poiName": "Portland Oregon White Stag Sign",
  "poi_address": "70 NW Couch St, Portland, OR, 97209, United States",
  "poi_cityCode": "5746545",
  "poi_cityName": "Portland",
  ...
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/tiktok-profile-scraper").call(run_input={
    "profiles": [
        "nike",
        "khaby.lame"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~tiktok-profile-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"profiles": ["nike", "khaby.lame"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/tiktok-profile-scraper` as a tool.

Full documentation, pricing and the latest changes: [TikTok Profile Videos Scraper - Views, Followers, Music](https://apify.com/om_kh/tiktok-profile-scraper).

## Compare two full exports locally

Download the batch report REPORT.html and open it locally in a browser with JavaScript enabled. Select earlier and later complete JSON arrays from the same search. Do not use changes-only feeds. Match by url and review views, comments. Export the differences as CSV. The comparison runs locally and does not start another run. Missing keys and conflicting rows require review. A missing listing can reflect a collection limit.
