---
title: "YouTube Search Scraper API - Videos, Views, $0.50/1K"
description: "Search YouTube Shorts, videos and live streams by keyword with the YouTube search scraper API. Filter by upload date or length. Compare channels, links, views, dates and duration. No YouTube API key required. $0.50 per 1,000 videos + $0.001 per run."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# YouTube Search Scraper API - Videos, Views, $0.50/1K

Search YouTube Shorts, videos and live streams by keyword with the YouTube search scraper API. Filter by upload date or length. Compare channels, links, views, dates and duration. No YouTube API key required. $0.50 per 1,000 videos + $0.001 per run.

**Run it on Apify:** [https://apify.com/om_kh/vigia-youtube-search-monitor](https://apify.com/om_kh/vigia-youtube-search-monitor) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## Build a video shortlist for one topic

Check title, duration and views, then open the original video. Rankings can vary across searches.

**Key results**

**Title** (`title`) · **Views** (`viewCount`) · **Open source** (`url`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`author`, `duration`, `publishedTimeText`, `thumbnailUrl`, `channelAvatarUrl`, `channelIsVerified`. Availability depends on the selected mode and source.

## Additional export fields by mode

The following keys also appeared in our test. A different search or source may omit them.

- `durationSeconds`, `extra_channelIsVerified`, `extra_hasCaptions`, `extra_is4K`, `extra_isLive`
- `hasCaptions`, `is4K`, `isLive`, `published_at`, `scrapedAt`
- `searchQuery`, `searchRank`, `text`, `type`, `videoId`
- `channelHandle`, `channelId`, `channelUrl`, `badges`, `extra_badges`

## Try this example

**[Compare videos covering the same search topic](https://apify.com/om_kh/vigia-youtube-search-monitor/examples/vigia-youtube-search-monitor-quickstart)**

Search for AI agents tutorials. Separate short clips from longer tutorials before comparing views and opening examples for your brief.

**Fields to compare**

`title` · `author` · `viewCount` · `duration` · `url`

**Can I read the position as a permanent ranking?**

No. Search results change. Save the query, retrieval date and video link with each export.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Keywords, with optional filters (upload date, length, HD, 4K, subtitles) |
| **We do** | Search YouTube |
| **You get** | One row per video: exact views, length, channel, handle, verified badge, 4K / CC / live badges, date and rank, plus Shorts and live streams |
| **It costs** | **$0.50 per 1,000 videos** + $0.001 per run. Up to 10 results per run are exempt from the result fee (at most half, rounded down). No supplier fee. The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Need a YouTube API key. YouTube stops one search after a few hundred results: split the search for more |
| **What others don't do** | Up to 1,000 videos per keyword with exact views, 4K, CC and live badges, plus Shorts and live streams, with no API key. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `searchTerms` | array | Words to search on YouTube, one search per line. |
| `startUrls` | array | Paste youtube.com/results links: the words and the filters of each link are used as they are. |
| `maxResults` | integer | Videos per search term, in YouTube's order. Default: `50`. |
| `maxShorts` | integer | Also return Shorts for the same words (YouTube's own Shorts filter). Default: `0`. |
| `maxLiveStreams` | integer | Also return streams that are live now for the same words. Default: `0`. |
| `sortBy` | string | YouTube no longer offers 'upload date' and 'rating' orders. 'Newest first' reorders the results this run read; combine it with Upload date. Default: `"relevance"`. |
| `uploadDate` | string | Only videos uploaded in the last hour, today, this week, this month or this year (YouTube's own filter). |
| `videoDuration` | string | Only short (under 4 min), medium (4-20 min) or long (over 20 min) videos. |
| `videoType` | string | YouTube's type filter. Default: `"video"`. |
| `features` | array | Keep only videos with every feature picked (YouTube's own filters). |
| `publishedAfter` | string | YYYY-MM-DD. |
| `includeVideoDetails` | boolean | Open each video for its likes, comment count, exact publication date, full description, hashtags and the channel's subscribers and handle. Default: `false`. |
| `currentItems` | array | Optional: pass records you already have instead of fetching them from YouTube. |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
| `sources` | array | Declare every upstream source before this run. Default: `[{"name": "YouTube public endpoints (first-party)", "authori`. |
| `monitorEnabled` | boolean | The first monitored run saves a baseline and delivers no rows. An item published more than 7 days before your previous run is not counted as new. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice, so separate targets never share state. |

## Example output

A row as shown in the Actor's README:

```json
{
  "record_id": "https://www.youtube.com/watch?v=ix9cRaBkVe0",
  "query_id": "python tutorial",
  "title": "Python Full Course for free 🐍",
  "url": "https://www.youtube.com/watch?v=ix9cRaBkVe0",
  "text": "python #tutorial #beginners Python tutorial for beginners' full course 2024 *Learn Python in 1 HOUR* ...",
  "author": "(hidden here)",
  "published_at": "2024-10-24T07:00:48+00:00",
  "videoId": "ix9cRaBkVe0",
  "channelId": "UC4SVo0Ue36XCfOyb5Lh1viQ",
  "channelUrl": "https://www.youtube.com/channel/UC4SVo0Ue36XCfOyb5Lh1viQ",
  "viewCount": 13095866,
  "duration": "12:00:00",
  "durationSeconds": 43200,
  "publishedTimeText": "2 years ago",
  "thumbnailUrl": "https://i.ytimg.com/vi/ix9cRaBkVe0/hq720.jpg?sqp=-oaymwEXCNAFEJQDSFryq4qpAwkIARUAAIhCGAE=&rs=AOn4CLA3zOqGqeejlG_66zpDnm9pzuH_2Q",
  "channelHandle": "(hidden here)",
  "channelIsVerified": true,
  "channelAvatarUrl": "(hidden here)",
  "badges": [
    "Fundraiser"
  ],
  "isLive": false,
  "hasCaptions": false,
  "is4K": false,
  "type": "video",
  "searchRank": 1,
  "searchQuery": "python tutorial",
  "scrapedAt": "2026-10-24T19:00:50Z",
  "extra_channelIsVerified": true,
  "extra_badges": [
    "Fundraiser"
  ],
  "extra_isLive": false,
  "extra_hasCaptions": false,
  "extra_is4K": false
}
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/vigia-youtube-search-monitor").call(run_input={
    "searchTerms": [
        "python tutorial"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~vigia-youtube-search-monitor/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"searchTerms": ["python tutorial"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/vigia-youtube-search-monitor` as a tool.

Full documentation, pricing and the latest changes: [YouTube Search Scraper API - Videos, Views, $0.50/1K](https://apify.com/om_kh/vigia-youtube-search-monitor).
