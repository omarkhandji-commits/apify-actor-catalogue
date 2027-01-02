---
title: "Instagram Hashtag Media Scraper - Images, Likes, Captions"
description: "Track recent Instagram hashtag posts by author and date. Compare visible likes and comments by media type. Export captions, URLs and images. Hidden counts are flagged. No Instagram login. $1 per 1,000 posts + $0.001 per run + supplier fees. Monitoring adds $0.005 per check."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Instagram Hashtag Media Scraper - Images, Likes, Captions

Track recent Instagram hashtag posts by author and date. Compare visible likes and comments by media type. Export captions, URLs and images. Hidden counts are flagged. No Instagram login. $1 per 1,000 posts + $0.001 per run + supplier fees. Monitoring adds $0.005 per check.

**Run it on Apify:** [https://apify.com/om_kh/instagram-hashtag-scraper](https://apify.com/om_kh/instagram-hashtag-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

[Check an existing JSON export](../read-results.html#instagram-hashtag-scraper) in your browser. The original file stays unchanged.

## Reading incomplete results

Compare likesCount with commentsCount. Both remain available when equal. Hidden likes do not count as zero. Use timestamp for the original publication date when supplied.

The optional `resultNote` explains a missing value or a different row type. A blank value is not proof of zero. Existing columns and the original export remain available.

## Compare posts using the same hashtag

Compare publication date, comments and likes when visible. Hidden likes must not be counted as zero.

**Key results**

**Text** (`text`) · **Likes count** (`likesCount`) · **Comments count** (`commentsCount`) · **Open source** (`url`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`paidPartnership`, `productType`, `published_at`, `type`, `displayUrl`, `hashtags`. Availability depends on the selected mode and source.

## Additional export fields by mode

The following keys also appeared in our test. A different search or source may omit them.

- `author`, `inputUrl`, `isPinned`, `ownerFullName`, `ownerId`
- `score`, `shortCode`, `title`, `dimensionsHeight`, `dimensionsWidth`
- `musicInfo_audio_id`, `musicInfo_should_mute_audio`, `musicInfo_song_name`, `musicInfo_uses_original_audio`, `videoDuration`
- `videoPlayCount`, `videoUrl`, `sharesCount`, `musicInfo_artist_name`, `childPosts_count`
- `childPosts_displayUrl`, `childPosts_id`, `fbLikeCount`, `fbPlayCount`, `locationId`
- `locationName`

## Try this example

**[Review posts from a hashtag campaign](https://apify.com/om_kh/instagram-hashtag-scraper/examples/monitor-brand-hashtag-for-new-posts)**

Replace #nike with your campaign tag. Keep one row per post URL and review the captions before comparing interactions.

**Fields to compare**

`published_at` · `text` · `likesCount` · `commentsCount` · `url`

**Do hashtag matches prove a paid partnership?**

No. A public tag can be used by anyone. Check the content and any available partnership label before attributing a post to your campaign.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Instagram hashtags |
| **We do** | Read the public posts under each hashtag |
| **You get** | One row per post: image links, caption, link, author, likes, comments, media type and date, with a flag for hashtags rising fast, plus every field the supplier returns (`source_data`) |
| **It costs** | $1 per 1,000 posts + $0.001 per run. Optional scheduled monitoring: +$0.005 per check (one-off runs never pay it). Apify also bills the supplier Actor `apify/instagram-hashtag-scraper` that this robot runs for you, at its own price (about $2.60 per 1,000 results). Up to 10 results per run are exempt from the result fee (at most half, rounded down). The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Sign in, use your account, or read private content |
| **What others don't do** | Flags hashtags that are taking off (a sudden jump in new posts compared with the usual pace) and returns only new posts since your last run in monitor mode. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `hashtags` | array | Hashtags to monitor (with or without the # sign). Default: `["yourbrand", "campaignhashtag"]`. |
| `maxResults` | integer | How many results to read for each hashtag: 1 to 300. Default: `25`. |
| `currentItems` | array | Skip the chained fetch and pass records directly (no upstream call, no fetch fee). |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
| `sources` | array | Kept for older integrations. Default: `[{"name": "Chained upstream actor", "authorization": "public`. |
| `monitorEnabled` | boolean | The first monitored run stores a free baseline. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice, so separate targets never share state. |

## Example output

A row as shown in the Actor's README:

```json
{
  "record_id": "4014445264270600311",
  "query_id": "yourbrand",
  "title": "Reusable and travel perfect tumblers for our friends @becoffeeyeg available in their beautiful bee inspired coffee shop located in South...",
  "url": "https://www.instagram.com/p/De2LLLLGSh3/",
  "text": "Reusable and travel perfect tumblers for our friends @becoffeeyeg available in their beautiful bee inspired coffee shop located in South...",
  "author": "(hidden here)",
  "published_at": "2026-10-23T18:13:09.000Z",
  "score": -1,
  "inputUrl": "https://www.instagram.com/explore/tags/yourbrand",
  "type": "Sidecar",
  "shortCode": "De2LLLLGSh3",
  "mentions": "(hidden here)",
  "commentsCount": 3,
  "dimensionsHeight": 1530,
  "dimensionsWidth": 1148,
  "displayUrl": "https://scontent-bru2-1.cdninstagram.com/v/t51.82787-15/861786141_18119909449953535_3972716117899935621_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat...",
  "locationName": "Louvre at Century Park",
  "locationId": "100701295029138",
  "ownerFullName": "(hidden here)",
  "ownerId": "(hidden here)",
  "productType": "carousel_container",
  "paidPartnership": false,
  "isPinned": false,
  "childPosts_count": 2,
  "childPosts_displayUrl": [
    "https://scontent-bru2-1.cdninstagram.com/v/t51.82787-15/861786141_18119909449953535_3972716117899935621_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat...",
    "https://scontent-bru2-1.cdninstagram.com/v/t51.82787-15/862035060_18119909458953535_2984578742549606434_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat..."
  ],
  "childPosts_id": [
    "4014438736239680620",
    "4014438739771204441"
  ],
  "taggedUsers_count": "(hidden here)",
  "taggedUsers_username": "(hidden here)",
  "taggedUsers_full_name": "(hidden here)",
  "musicInfo_audio_canonical_id": "0",
  "coauthorProducers_username": "(hidden here)",
  "coauthorProducers_full_name": "(hidden here)"
}
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/instagram-hashtag-scraper").call(run_input={
    "hashtags": [
        "yourbrand",
        "campaignhashtag"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~instagram-hashtag-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"hashtags": ["yourbrand", "campaignhashtag"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/instagram-hashtag-scraper` as a tool.

Full documentation, pricing and the latest changes: [Instagram Hashtag Media Scraper - Images, Likes, Captions](https://apify.com/om_kh/instagram-hashtag-scraper).

## Nothing found

A search, page or account that does not exist, or that nothing matches, is not delivered as a result and not charged as one.

## Nothing found

A search, page or account that does not exist, or that nothing matches, is not delivered as a result and not charged as one.

## Compare two full exports locally

Download the batch report REPORT.html and open it locally in a browser with JavaScript enabled. Select earlier and later complete JSON arrays from the same search. Do not use changes-only feeds. Match by url and review likesCount, commentsCount. Export the differences as CSV. The comparison runs locally and does not start another run. Missing keys and conflicting rows require review. A missing listing can reflect a collection limit.
