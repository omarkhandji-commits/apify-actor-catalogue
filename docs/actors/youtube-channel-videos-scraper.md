---
title: "YouTube Playlist & Channel Videos Scraper - Exact Views"
description: "Monitor YouTube playlists and channel uploads. Export videos, Shorts and live streams with exact views, likes, comments and dates. No YouTube API key required. $1.50/1,000 videos ($0.50 from Jan 4, 2027) + $0.001/run. Up to 10 free, capped at half rounded down."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# YouTube Playlist & Channel Videos Scraper - Exact Views

Monitor YouTube playlists and channel uploads. Export videos, Shorts and live streams with exact views, likes, comments and dates. No YouTube API key required. $1.50/1,000 videos ($0.50 from Jan 4, 2027) + $0.001/run. Up to 10 free, capped at half rounded down.

**Run it on Apify:** [https://apify.com/om_kh/youtube-channel-videos-scraper](https://apify.com/om_kh/youtube-channel-videos-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## Compare videos within a playlist

Check publication date before sorting by views. Playlist position and video popularity are different measures.

**Key results**

**Title** (`title`) · **Views** (`view_count`) · **Open source** (`url`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`channel`, `comment_count`, `like_count`, `published_at`, `change_type`, `channel_avatar_url`. Availability depends on the selected mode and source.

## Additional export fields by mode

The following keys also appeared in our test. A different search or source may omit them.

- `channel_banner_url`, `channel_country`, `channel_description`, `channel_handle`, `channel_id`
- `channel_is_verified`, `channel_joined_at`, `channel_links`, `channel_subscribers`, `channel_title`
- `channel_total_views`, `channel_url`, `channel_video_count`, `description`, `description_links`
- `duration`, `duration_seconds`, `is_live_stream`, `is_short`, `like_count_rounded`
- `position`, `thumbnail_url`, `type`, `video_id`, `why_it_matters`

## Try this example

**[Export a channel's uploads for a content audit](https://apify.com/om_kh/youtube-channel-videos-scraper/examples/vigia-youtube-video-watch-quickstart)**

Open the MKBHD example. Sort by publication date and compare videos of similar age. Save the video URLs to match a later export.

**Fields to compare**

`title` · `view_count` · `like_count` · `published_at` · `url`

**How do I compare a playlist with channel uploads?**

Use the playlist URL for a curated set or the channel for uploads. Match rows by video URL so the same release is counted once.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | YouTube channels, playlists or single video links |
| **We do** | Read the channel's videos, Shorts and live streams, newest, most popular or oldest first, and keep that order |
| **You get** | One row per video: exact views, likes and comments, publish date, length, description, hashtags and thumbnail, plus the channel's subscribers, country, links and join date |
| **It costs** | **$1.50 per 1,000 videos** ($0.50 from 4 January 2027) + $0.001 per run. Up to 10 eligible results per run are free, capped at half rounded down. The $0.001 start fee applies. No supplier fee. The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Need a YouTube API key, download videos, or give transcripts (for those, use our YouTube Transcript Scraper) |
| **You also get, at the same price** | `views_per_day` and `views_vs_median` (3.0 = three times the channel's usual views), to spot the videos that did better than the rest. Monitor mode returns only what is new since your last run |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `channels` | array | YouTube channel handles (@name), channel URLs or channel IDs to scrape the latest videos from. |
| `videos` | array | Video links or 11-character IDs (watch, youtu.be, Shorts and live links). |
| `maxVideos` | integer | How many videos to return per channel (0 to 5,000). Default: `30`. |
| `maxShorts` | integer | How many Shorts to return per channel (0 to 2,000). Default: `0`. |
| `maxStreams` | integer | How many live streams (past and current) to return per channel (0 to 1,000). Default: `0`. |
| `sortBy` | string | YouTube's own order on the channel page, applied to videos, Shorts and live streams. Default: `"newest"`. |
| `oldestVideoDate` | string | A date (YYYY-MM-DD) or an age such as "30 days" or "2 weeks". |
| `includeDetails` | boolean | Adds the license. Default: `true`. |
| `includeChannelInfo` | boolean | Add the channel's profile to every row: description, links, country, join date, subscribers, total views, video count, avatar, banner and verified badge. Default: `true`. |
| `currentVideos` | array | Optional: pass video data you already have instead of fetching it from YouTube. |
| `previousVideos` | array | Videos from the prior run; used to identify changes when not using persistent monitor mode. |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
| `sources` | array | Declare every upstream source before this run. Default: `[{"name": "YouTube channel RSS feed (first-party)", "authori`. |
| `monitorEnabled` | boolean | The first monitored run sets a baseline. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice, so separate targets never share state. |

## Example output

A row as shown in the Actor's README:

```json
{
  "type": "video",
  "channel_subscribers": 28100000,
  "channel_handle": "@TED",
  "description": "In a job market where AI filters out resumes, floods hiring teams' inboxes and makes it hard to tell who's even real, a personal referral ca...",
  "hashtags": [
    "Business",
    "TED"
  ],
  "description_links": [
    "https://tedtalks.social/events",
    "https://ted.com/membership"
  ],
  "duration": "16:48",
  "duration_seconds": 1008,
  "thumbnail_url": "https://i.ytimg.com/vi/BydWNvvUuqA/hqdefault.jpg",
  "position": 1,
  "channel_id": "UCAuUUnT6oDeKwE6v1NGQxug",
  "channel_url": "https://www.youtube.com/@TED",
  "is_short": false,
  "is_live_stream": false,
  "tags": [],
  "license": "Standard YouTube License",
  "channel_title": "TED",
  "channel_description": "The TED Talks channel features the best talks and performances from the TED Conference, where the world's leading thinkers and doers give th...",
  "channel_links": [
    "https://ted.com/membership",
    "https://ted.com"
  ],
  "channel_country": "United States",
  "channel_joined_at": "2006-12-06",
  "channel_total_views": 3320286959,
  "channel_video_count": 5962,
  "channel_avatar_url": "https://yt3.googleusercontent.com/ytc/AIdro_koIFcCOrvh0KThLNOiazAIDu6hcs8bjkGNwe1f6A_OYm8=s900-c-k-c0x00ffffff-no-rj",
  "channel_banner_url": "https://yt3.googleusercontent.com/adIKivZUcMRwB1R_YzS6l7vMPSxWxeuSQW_4oQ54Li65Glrf0iQboUh3xw3ei5c10iJSqr5zFrk=w2560-fcrop64=1,00005a57ffffa5a8-k-c0xffffffff-no-nd-rj",
  "channel_is_verified": true,
  "video_id": "BydWNvvUuqA",
  "channel": "https://www.youtube.com/@TED",
  "title": "How to Build the Network That Will Land You a Job | Stephen Oommen | TED",
  "view_count": 36586,
  "like_count": 278,
  "comment_count": 13,
  "like_count_rounded": false,
  "published_at": "2026-12-31T00:00:00+00:00",
  "url": "https://www.youtube.com/watch?v=BydWNvvUuqA",
  ...
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/youtube-channel-videos-scraper").call(run_input={
    "channels": [
        "@MrBeast",
        "@mkbhd"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~youtube-channel-videos-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"channels": ["@MrBeast", "@mkbhd"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/youtube-channel-videos-scraper` as a tool.

Full documentation, pricing and the latest changes: [YouTube Playlist & Channel Videos Scraper - Exact Views](https://apify.com/om_kh/youtube-channel-videos-scraper).
