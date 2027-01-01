---
title: "Facebook Page Posts Scraper - Likes, Comments, Date"
description: "Compare engagement across public Facebook page posts. Export text, links, dates, reactions, shares, comments and engagement rates via API. No login. Coverage varies by page. $2.33 per 1,000 posts plus $0.001 per run and separate supplier fees. Optional scheduled checks cost $0.005 per target."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Facebook Page Posts Scraper - Likes, Comments, Date

Compare engagement across public Facebook page posts. Export text, links, dates, reactions, shares, comments and engagement rates via API. No login. Coverage varies by page. $2.33 per 1,000 posts plus $0.001 per run and separate supplier fees. Optional scheduled checks cost $0.005 per target.

**Run it on Apify:** [https://apify.com/om_kh/facebook-page-posts-scraper](https://apify.com/om_kh/facebook-page-posts-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## Which posts were shared most often?

Check the dates before sorting by engagement. Our Nike sample went up to September 2025, so check recency for your page before relying on a monitoring window.

**Key results**

**Published** (`published_at`) · **Text** (`text`) · **Shares count** (`sharesCount`) · **Engagement (%)** (`engagement_rate_pct`) · **Open source** (`url`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`commentsCount`, `engagementRate`, `engagement_total`, `engagement_vs_page_median`, `isVideo`, `pageFollowers`. Availability depends on the selected mode and source.

## Additional export fields by mode

The following keys also appeared in our test. A different search or source may omit them.

- `pageTalkingAbout`, `reactionAngryCount`, `reactions_total`, `score`, `topReactionsCount`
- `reactionHahaCount`, `reactionLoveCount`, `videoDurationSeconds`, `additionalPhotoCount`, `attachments_id`
- `attachments_url`, `author`, `facebookId`, `feedbackId`, `isMarketplaceListing`
- `isSharedFromAnotherPage`, `legacyId`, `media_id`, `media_url`, `pageAdLibrary_id`
- `pageAdLibrary_is_business_page_active`, `pageCheckins`, `paidPartnership`, `photoCount`, `reactionCareCount`
- `reactionLikeCount`, `timeSource`, `timestamp`, `topLevelUrl`, `user_profilePic`
- `user_profileUrl`, `reactionSadCount`, `reactionWowCount`, `liveViewerCount`, `playableUrl`
- `captionsUrl`

## Try this example

**[Find the Facebook posts worth reviewing first](https://apify.com/om_kh/facebook-page-posts-scraper/examples/vigia-facebook-posts-monitor-quickstart)**

Start with Nike. Check published_at before sorting by engagement. The newest post in our 18 December 2026 test was dated 15 September 2025.

**Fields to compare**

`text` · `published_at` · `sharesCount` · `engagement_rate_pct` · `engagement_vs_page_median` · `url`

In a 10-post test on 11 December 2026, all ten rows had share counts and an engagement rate. Video length was available for six.

**Are these the newest posts on the page?**

Not necessarily. Only posts returned by the provider are included. Check the publication dates. Engagement relative to followers does not measure reach or sales.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Public Facebook page links |
| **We do** | Read the page's posts |
| **You get** | One row per post: text, link, date, reactions by type, comments, shares, video length, page followers and engagement rate, plus every field the supplier returns (`source_data`). **Added by us:** engagement per post (reactions + comments + shares) and its rate against the page's followers |
| **It costs** | $2.33 per 1,000 posts + $0.001 per run. Optional scheduled monitoring: +$0.005 per check (one-off runs never pay it). Apify also bills the supplier Actor that this robot runs for you, at its own price: `memo23/facebook-page-posts-scraper` (about $0.99 per 1,000 results), or `topapi/facebook-page-posts-scraper` in fast mode (about $1.20 per 1,000 results). Up to 10 results per run are exempt from the result fee (at most half, rounded down). The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Sign in to Facebook or read private profiles and groups |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `pageUrls` | array | Full public Facebook page URLs to monitor for new posts. |
| `maxResults` | integer | How many results to read for each page: 1 to 300. Default: `15`. |
| `fastMode` | boolean | On: about 25 to 30 seconds for 25 posts, with video views and plays, hashtags and the top comment. Default: `false`. |
| `onlyPostsNewerThan` | string | A date like 2026-01-01, or a period like 2 weeks or 3 months. |
| `currentItems` | array | Skip the chained fetch and pass records directly (no upstream call, no fetch fee). |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
| `sources` | array | Kept for older integrations. Default: `[{"name": "Chained upstream actor", "authorization": "public`. |
| `monitorEnabled` | boolean | The first monitored run stores a free baseline. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice, so separate targets never share state. |

## Example output

A row as shown in the Actor's README:

```json
{
  "record_id": "UzpfSTEwMDA0NDU0MTU0NDgyOToxMzkzNDYxMTE1NDgxOTI3OjEzOTM0NjExMTU0ODE5Mjc=",
  "query_id": "https://www.facebook.com/nike",
  "url": "https://www.facebook.com/nike/posts/1393461115481927",
  "text": "Leave your limits at the surface. #JustDoIt",
  "author": "(hidden here)",
  "published_at": "2025-09-15T16:01:59.000Z",
  "score": 8430,
  "pageId": "100044541544829",
  "isVideo": true,
  "captionsUrl": "https://scontent.fmaa2-1.fna.fbcdn.net/v/t39.2093-6/548271297_2166112247246706_6460886379719362365_n.srt?_nc_cat=103&_nc_map=urlgen_bucke...",
  "isSharedFromAnotherPage": false,
  "playableUrl": "https://video.fmaa14-1.fna.fbcdn.net/o1/v/t2/f2/m86/AQNrPdap6OftBP5OG6byX9Zra9AIeTlJgFFSnCnQtKX-YrtZwceyclf7S_s9vyochvQvd5rnHPfbDksk867Pa...",
  "videoDurationSeconds": 30,
  "legacyId": "1393461115481927",
  "feedbackId": "ZmVlZGJhY2s6MTM5MzQ2MTExNTQ4MTkyNw==",
  "commentsCount": 2699,
  "topReactionsCount": 7,
  "sharesCount": 1181,
  "timestamp": 1757952119,
  "timeSource": "story",
  "reactionLikeCount": 6966,
  "reactionLoveCount": 1209,
  "reactionCareCount": 138,
  "reactionHahaCount": 32,
  "reactionWowCount": 45,
  "reactionSadCount": 4,
  "reactionAngryCount": 36,
  "photoCount": 1,
  "additionalPhotoCount": 0,
  "isMarketplaceListing": false,
  "topLevelUrl": "https://www.facebook.com/100044541544829/posts/1393461115481927",
  "pageFollowers": 39496919,
  "pageTalkingAbout": 150441,
  "pageCheckins": 18604,
  "engagementRate": 0.0312,
  "pageAdLibrary_is_business_page_active": false,
  "pageAdLibrary_id": "15087023444",
  "user_profileUrl": "(hidden here)",
  "user_profilePic": "(hidden here)"
}
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/facebook-page-posts-scraper").call(run_input={
    "pageUrls": [
        "https://www.facebook.com/nike"
    ],
    "fastMode": true
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~facebook-page-posts-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"pageUrls": ["https://www.facebook.com/nike"], "fastMode": true}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/facebook-page-posts-scraper` as a tool.

Full documentation, pricing and the latest changes: [Facebook Page Posts Scraper - Likes, Comments, Date](https://apify.com/om_kh/facebook-page-posts-scraper).

## Nothing found

A search, page or account that does not exist, or that nothing matches, is not delivered as a result and not charged as one.

## Compare two full exports locally

Download the batch report REPORT.html and open it locally in a browser with JavaScript enabled. Select earlier and later complete JSON arrays from the same search. Do not use changes-only feeds. Match by url and review sharesCount, likes. Export the differences as CSV. The comparison runs locally and does not start another run. Missing keys and conflicting rows require review. A missing listing can reflect a collection limit.
