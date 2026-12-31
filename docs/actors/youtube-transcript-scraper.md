---
title: "YouTube Subtitle Scraper - Captions, SRT, Timestamps"
description: "Download YouTube subtitles as SRT, VTT or full text. Get available captions from videos or channels. Check timestamps, language and word count before editing. No YouTube login. $2.50 per 1,000 videos + $0.001 per run."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# YouTube Subtitle Scraper - Captions, SRT, Timestamps

Download YouTube subtitles as SRT, VTT or full text. Get available captions from videos or channels. Check timestamps, language and word count before editing. No YouTube login. $2.50 per 1,000 videos + $0.001 per run.

**Run it on Apify:** [https://apify.com/om_kh/youtube-transcript-scraper](https://apify.com/om_kh/youtube-transcript-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## Check subtitle coverage before editing

Open the full export for caption text and timing. Check which tracks exist before choosing a subtitle format.

**Key results**

**Title** (`title`) · **Language** (`language`) · **Word Count** (`word_count`) · **Caption text** (`transcript_text`) · **Video** (`video_url`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`channel`, `duration_seconds`, `allow_ratings`, `available_languages`, `caption_track_count`, `channel_handle`. Availability depends on the selected mode and source.

## Additional export fields by mode

The following keys also appeared in our test. A different search or source may omit them.

- `channel_id`, `channel_subscribers`, `channel_thumbnail_url`, `channel_url`, `channel_username`
- `character_count`, `comment_count`, `description`, `duration_human`, `fetched_at`
- `is_auto_generated`, `is_generated`, `is_live`, `is_private`, `is_translatable`
- `language_name`, `like_count`, `playable_in_embed`, `published_at`, `segment_count`
- `segments`, `selected_language`, `source`, `text`, `thumbnail`
- `thumbnail_url`, `transcript`, `translation_languages`, `url`, `video_id`
- `video_length_seconds`, `view_count`, `views`, `hashtags`, `keywords`

## Try this example

**[Prepare a timed transcript for a video edit](https://apify.com/om_kh/youtube-transcript-scraper/examples/youtube-subtitles-single-video)**

Replace the example link with a video you can use. Check the language first, then choose SRT for an editor or VTT for a web player.

**Fields to compare**

`title` · `language` · `duration_seconds` · `word_count` · `video_url`

**Can I get dialogue from a video without captions?**

This tool retrieves available subtitle tracks. A video with no accessible captions may have no transcript. Check the result before editing.

## In short

| | |
|---|---|
| **You give** | YouTube video links or IDs (up to 1,000 per run), playlist links, whole channels (long videos, Shorts, past live streams or all), or search words |
| **We do** | Read YouTube's own subtitles, human-written first, in the language you choose |
| **You get** | One row per video: every caption line with its start time and duration, plus the full text |
| **It costs** | $2.50 per 1,000 subtitles: 100 videos = **$0.25**, + $0.001 per run. Videos without captions are never charged; the first result of every run is free. The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Make a transcript when the video has no captions (that video is reported and costs $0), sign in, or use an API key |
| **You also get, at the same price** | Ready-made SRT, VTT and TTML files, the start time of every word on auto-generated captions, the transcript of each chapter, views, likes and upload date. Same engine as YouTube Transcript. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `videos` | array | Video URLs or IDs. Default: `["https://www.youtube.com/watch?v=dQw4w9WgXcQ", "https://you`. |
| `channels` | array | Transcribe a whole channel: channel links, @handles, channel IDs or playlist links. |
| `maxVideosPerChannel` | integer | Per channel or playlist. Default: `10`. |
| `channelVideoType` | string | What to read on each channel. Default: `"videos"`. |
| `maxVideos` | integer | Stops after this many videos, all links, channels and searches together. |
| `publishedAfter` | string | Only channel videos uploaded on or after this date (YYYY-MM-DD). |
| `publishedBefore` | string | Only channel videos uploaded on or before this date (YYYY-MM-DD). |
| `searchQueries` | array | Words to search on YouTube, one search per line (for example "rust tutorial"). |
| `maxVideosPerSearch` | integer | Videos transcribed per search, 1 to 200. Default: `10`. |
| `searchIncludeShorts` | boolean | Also search YouTube Shorts for the same words (up to the same number per search). Default: `false`. |
| `language` | string | Two-letter language code (en, fr, es, de...). |
| `languages` | array | Language codes in order of preference (en, es, fr). |
| `onlyTheseLanguages` | boolean | Leaves out a video that has no captions in the language(s) you chose, instead of returning another language. Default: `false`. |
| `captionType` | string | A video without captions of the chosen kind is reported and not charged. Default: `"any"`. |
| `includeSegments` | boolean | Keep the per-line segments with start time and duration. Default: `true`. |
| `includeStats` | boolean | Add likes, comment count and upload date to every transcript (views, description, channel and thumbnail are always included). Default: `true`. |
| `includeCategory` | boolean | Adds YouTube's category (Education, Music...) and the exact publish time. Default: `false`. |
| `includeChapters` | boolean | When the video has chapters, adds the transcript of each one (chapters: title, start, text). Default: `true`. |
| `includeChannelInfo` | boolean | For channels: country, join date, total views, number of videos, description and links on every row. Default: `false`. |
| `translateTo` | string | Experimental: asks YouTube for its own machine translation into this language code (fr, es, pt-BR...). |
| `outputFormats` | array | Add ready-to-use formats to every transcript: 'srt', 'vtt' and 'ttml' subtitle files as text, 'chunks' (about 250-word passages with start and end times, ready to embed for RAG) and 'llm' (clean text for AI in text_clean). |
| `chunkWords` | integer | Size of the RAG chunks. |
| `wordTimings` | boolean | Adds the start time of each word inside the segments, for karaoke captions and video editing. Default: `false`. |
| `keepFormatting` | boolean | Keeps the italic and bold HTML tags some captions contain. Default: `false`. |
| `listLanguagesOnly` | boolean | Does not read the transcript: returns the caption tracks each video has (language, name, human or automatic). Default: `false`. |
| `proxyConfiguration` | object | YouTube blocks datacenter IPs, so this Actor routes through a proxy. Default: `{"useApifyProxy": true}`. |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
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
  "language_name": "English",
  "is_generated": false,
  "available_languages": [
    "de-DE",
    "en"
  ],
  "duration_seconds": 211.32,
  "segment_count": 61,
  "word_count": 487,
  "character_count": 2089,
  "text": "[♪♪♪] ♪ We're no strangers to love ♪ ♪ You know the rules and so do I ♪ ♪ A full commitment's what I'm thinking of ♪ ♪ You wouldn't get this...",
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
  "description": "The official video for “Never Gonna Give You Up” by Rick Astley. \n\nNever: The Autobiography 📚 OUT NOW! \nFollow this link to get your copy an...",
  "keywords": [
    "rick astley",
    "Never Gonna Give You Up"
  ],
  "view_count": 1851478567,
  "video_length_seconds": 213,
  "thumbnail_url": "https://i.ytimg.com/vi/dQw4w9WgXcQ/sddefault.jpg",
  "is_live": false,
  "duration_human": "3:33",
  "hashtags": [
    "NeverGonnaGiveYouUp",
    "OfficialMusicVideo"
  ...
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/youtube-transcript-scraper").call(run_input={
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
curl -X POST "https://api.apify.com/v2/acts/om_kh~youtube-transcript-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"videos": ["https://www.youtube.com/watch?v=dQw4w9WgXcQ", "https://youtu.be/dQw4w9WgXcQ"], "proxyConfiguration": {"useApifyProxy": true}}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/youtube-transcript-scraper` as a tool.

Full documentation, pricing and the latest changes: [YouTube Subtitle Scraper - Captions, SRT, Timestamps](https://apify.com/om_kh/youtube-transcript-scraper).

Each row also has `timestamped_text`, one readable line per segment, such as `[04:05] sentence`.
