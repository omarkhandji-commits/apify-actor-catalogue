---
title: "Turn a YouTube topic search into a video research sheet"
description: "Find relevant tutorials, compare a channel’s uploads and export available timed captions for video research or editing."
---

[All examples](../examples-by-need.md) · [Catalogue home](../index.md)

# Turn a YouTube topic search into a video research sheet

For a tutorial brief, begin with one phrase. Keep the original links, duration and views. Review the channel’s other uploads for context. Then retrieve captions only for videos you are allowed to reuse.

## What to record

[Compare two JSON exports](../compare-exports.html) in your browser. Use a unique field and keep the same search settings for both runs. Only matched rows can show a field change.

Match videos by URL across exports. For editing, verify the language and timestamps before importing a subtitle file. Some videos have no available captions.

## Compare videos covering the same search topic

Search for AI agents tutorials. Separate short clips from longer tutorials before comparing views and opening examples for your brief.

**Fields to compare**

`title` · `author` · `viewCount` · `duration` · `url`

**Can I read the position as a permanent ranking?**

No. Search results change. Save the query, retrieval date and video link with each export.

$0.50 per 1,000 videos + $0.001 per run.

**[Open the example on Apify](https://apify.com/om_kh/vigia-youtube-search-monitor/examples/vigia-youtube-search-monitor-quickstart)** · [Review inputs and pricing](../actors/vigia-youtube-search-monitor.md)

## Export a channel's uploads for a content audit

Open the MKBHD example. Sort by publication date and compare videos of similar age. Save the video URLs to match a later export.

**Fields to compare**

`title` · `view_count` · `like_count` · `published_at` · `url`

**How do I compare a playlist with channel uploads?**

Use the playlist URL for a curated set or the channel for uploads. Match rows by video URL so the same release is counted once.

$1.50 per 1,000 videos ($0.50 from 4 January 2027) plus $0.001 per run. Up to 10 eligible videos are exempt from the result fee, capped at half rounded down.

**[Open the example on Apify](https://apify.com/om_kh/youtube-channel-videos-scraper/examples/vigia-youtube-video-watch-quickstart)** · [Review inputs and pricing](../actors/youtube-channel-videos-scraper.md)

## Prepare a timed transcript for a video edit

Replace the example link with a video you can use. Check the language first, then choose SRT for an editor or VTT for a web player.

**Fields to compare**

`title` · `language` · `duration_seconds` · `word_count` · `video_url`

**Can I get dialogue from a video without captions?**

This tool retrieves available subtitle tracks. A video with no accessible captions may have no transcript. Check the result before editing.

$2.50 per 1,000 videos + $0.001 per run.

**[Open the example on Apify](https://apify.com/om_kh/youtube-transcript-scraper/examples/youtube-subtitles-single-video)** · [Review inputs and pricing](../actors/youtube-transcript-scraper.md)

## Before scaling up

Check a few source links and compare the number of usable rows with the amount charged. Missing fields and incomplete results should be reviewed separately.
