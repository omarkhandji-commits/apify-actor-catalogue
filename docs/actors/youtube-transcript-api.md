---
title: "YouTube Transcript Scraper - Full Text, Timestamps, Language"
description: "YouTube transcript scraper for single videos and whole channels: full text, timestamped segments, views, likes and upload date. 98.8% of customer runs succeed, videos without captions never charged. $2 per 1,000, plus $0.001 per run from Jan 8. SRT/VTT, RAG chunks, MCP."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# YouTube Transcript Scraper - Full Text, Timestamps, Language

YouTube transcript scraper for single videos and whole channels: full text, timestamped segments, views, likes and upload date. 98.8% of customer runs succeed, videos without captions never charged. $2 per 1,000, plus $0.001 per run from Jan 8. SRT/VTT, RAG chunks, MCP.

**Run it on Apify:** [https://apify.com/om_kh/youtube-transcript-api](https://apify.com/om_kh/youtube-transcript-api) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## Get two video transcripts in one run

Collecting captions for a research brief? Paste both video links into the same **Videos** list. In Apify Console, open the JSON input and try this example with two public videos.

```json
{
  "videos": [
    "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
    "https://youtu.be/9bZkp7q19f0"
  ],
  "includeSegments": true
}
```

- **Before you start**, check the current price and set a spending limit in Apify. Replace the sample links with your own and remove duplicates.
- **After the run**, match each transcript to its video ID. Keep the successful rows. If a video has no accessible captions, check it on YouTube before retrying that link alone.
- **Compare the fees.** At base rates, two billable transcripts cost $0.004 before 8 January 2027 whether you group them or run them separately. Once the scheduled $0.001 start fee takes effect, one run costs $0.005 versus $0.006 for two separate runs. Plan discounts and free allowances can change the total.

When the current batch already has enough successful videos to fill your budget, the Actor skips extra attempts for unavailable videos. It keeps the first parallel group so a slow first video does not block the next one. You still get the dataset, `RUN_SUMMARY.json` and `REPORT.html`. Check the reported errors before retrying individual links.

## In short

| | |
|---|---|
| **You give** | YouTube video links or IDs (up to 1,000 per run), playlist links, whole channels, or search words |
| **We do** | Read YouTube's own captions, human-written first, in the language you choose |
| **You get** | One row per video: the full transcript as clean text, plus timestamped lines if you want them, and the list of languages available |
| **It costs** | **$2 per 1,000 transcripts** (since 13 December 2026; it was $1). 100 billable transcripts cost $0.20 before start fees. From 8 January 2027, each run also costs $0.001 to start, even when the run returns nothing. Videos without captions are never charged as transcripts; Apify Free accounts get one free transcript when at least two are found in the first successful batch. The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Make a transcript when the video has no captions (no transcript fee for that video), sign in, or use an API key |
| **What others don't do** | Prefers human-written captions over auto-generated ones, can ask YouTube for a machine translation, returns SRT/VTT and RAG chunks, and never charges videos without captions. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `videos` | array | Video URLs or IDs. Default: `["https://www.youtube.com/watch?v=dQw4w9WgXcQ", "https://you`. |
| `channels` | array | Transcribe a whole channel: channel links, @handles, channel IDs or playlist links. |
| `maxVideosPerChannel` | integer | Per channel or playlist. Default: `10`. |
| `publishedAfter` | string | Only channel videos uploaded on or after this date (YYYY-MM-DD). |
| `publishedBefore` | string | Only channel videos uploaded on or before this date (YYYY-MM-DD). |
| `searchQueries` | array | Words to search on YouTube, one search per line (for example "rust tutorial"). |
| `maxVideosPerSearch` | integer | Videos transcribed per search, 1 to 200. Default: `10`. |
| `searchIncludeShorts` | boolean | Also search YouTube Shorts for the same words (up to the same number per search). Default: `false`. |
| `language` | string | Two-letter language code (en, fr, es, de...). |
| `includeSegments` | boolean | Keep the per-line segments with start time and duration. Default: `true`. |
| `includeStats` | boolean | Add likes, comment count and upload date to every transcript (views, description, channel and thumbnail are always included). Default: `true`. |
| `translateTo` | string | Experimental: asks YouTube for its own machine translation into this language code (fr, es, pt-BR...). |
| `outputFormats` | array | Add ready-to-use formats to every transcript: 'srt' and 'vtt' subtitle files as text, and 'chunks' (about 250-word passages with start and end times, ready to embed for RAG). |
| `proxyConfiguration` | object | YouTube blocks datacenter IPs, so this Actor routes through a proxy. Default: `{"useApifyProxy": true}`. |
| `maxTotalChargeUsd` | number | Spending limit in USD. |
| `youtube_url` | string | Same as one entry of `videos` (field name used by other YouTube transcript Actors). |
| `videoUrl` | string | Same as one entry of `videos`. |
| `channel_url` | string | Same as one entry of `channels`. |
| `max_videos` | integer | Same as `maxVideosPerChannel`. |
| `start_date` | string | Same as `publishedAfter` (YYYY-MM-DD). |
| `end_date` | string | Same as `publishedBefore` (YYYY-MM-DD). |
| `targetLanguage` | string | Same as `language`. |
| `include_transcript_text` | boolean | Accepted for compatibility: the plain `text` field is always included. Default: `true`. |

## Example output

A row as shown in the Actor's README:

```json
{
  "video_id": "dQw4w9WgXcQ",
  "video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
  "title": "Rick Astley - Never Gonna Give You Up (Official Video) (4K Remaster)",
  "channel": "Rick Astley",
  "language": "en",
  "is_generated": false,
  "available_languages": [
    "de-DE",
    "en"
  ],
  "duration_seconds": 211.32,
  "segment_count": 61,
  "word_count": 487,
  "text": "[♪♪♪] ♪ We're no strangers to love ♪ ♪ You know the rules and so do I ♪ ♪ A full commitment's what I'm thinking of ♪ ♪ You wouldn't get t...",
  "segments": [
    {
      "start": 1.36,
      "duration": 1.68,
      "text": "[♪♪♪]"
    },
    {
      "start": 18.64,
      "duration": 3.24,
      "text": "♪ We're no strangers to love ♪"
    }
  ],
  "source": "youtube",
  "channel_id": "UCuAXFkgsw1L7xaCfnd5JJOw",
  "channel_url": "https://www.youtube.com/channel/UCuAXFkgsw1L7xaCfnd5JJOw",
  "description": "The official video for “Never Gonna Give You Up” by Rick Astley. \n\nNever: The Autobiography 📚 OUT NOW! \nFollow this link to get your copy...",
  "keywords": [
    "rick astley",
    "Never Gonna Give You Up"
  ],
  "view_count": 1830143111,
  "video_length_seconds": 213,
  "thumbnail_url": "https://i.ytimg.com/vi/dQw4w9WgXcQ/sddefault.jpg",
  "is_live": false,
  "duration_human": "3:33",
  "hashtags": [
    "NeverGonnaGiveYouUp",
    "OfficialMusicVideo"
  ],
  "is_private": false,
  ...
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/youtube-transcript-api").call(run_input={
    "videos": [
        "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        "https://youtu.be/dQw4w9WgXcQ"
    ],
    "proxyConfiguration": {
        "useApifyProxy": true
    }
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~youtube-transcript-api/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"videos": ["https://www.youtube.com/watch?v=dQw4w9WgXcQ", "https://youtu.be/dQw4w9WgXcQ"], "proxyConfiguration": {"useApifyProxy": true}}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/youtube-transcript-api` as a tool.

Full documentation, pricing and the latest changes: [YouTube Transcript Scraper - Full Text, Timestamps, Language](https://apify.com/om_kh/youtube-transcript-api).

Each row also has `timestamped_text`, one readable line per segment, such as `[04:05] sentence`.
