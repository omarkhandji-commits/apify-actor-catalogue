---
title: "Reddit Keyword Search Scraper - Posts, Comments, Upvotes"
description: "Find Reddit brand mentions and buying signals by keyword. Review posts and optional comments by subreddit. Export titles, authors, scores, links and text. Link posts may have no body. $0.75 per 1,000 posts + supplier fees. Monitoring adds $0.014 per check."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Reddit Keyword Search Scraper - Posts, Comments, Upvotes

Find Reddit brand mentions and buying signals by keyword. Review posts and optional comments by subreddit. Export titles, authors, scores, links and text. Link posts may have no body. $0.75 per 1,000 posts + supplier fees. Monitoring adds $0.014 per check.

**Run it on Apify:** [https://apify.com/om_kh/reddit-posts-comments-scraper](https://apify.com/om_kh/reddit-posts-comments-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

[Check an existing JSON export](../read-results.html#reddit-posts-comments-scraper) in your browser. The original file stays unchanged.

## Reading incomplete results

Read title for the headline and text for the body. A linked article can have a headline without a body. The count num_comments can include replies outside this export.

The optional `resultNote` explains a missing value or a different row type. A blank value is not proof of zero. Existing columns and the original export remain available.

## Check whether a mention is a real product request

Open the original discussion and read the context. A sentiment or intent label is not a sales lead by itself.

**Key results**

**Text** (`text`) · **Subreddit name** (`subreddit`) · **Score** (`score`) · **Open source** (`url`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`author`, `buying_intent`, `kind`, `lead_score`, `published_at`, `sentiment_label`. Availability depends on the selected mode and source.

## Additional export fields by mode

The following keys also appeared in our test. A different search or source may omit them.

- `title`, `num_comments`, `age_hours`, `author_fullname`, `body_length`
- `complaint`, `domain`, `has_media`, `is_deleted_or_removed`, `is_gallery`
- `is_high_engagement`, `is_question`, `is_self`, `is_video`, `mentions_price`
- `old_reddit_url`, `over_18`, `permalink`, `retrieved_at`, `score_per_hour`
- `sentiment_confidence`, `sentiment_score`, `sentiment_score_normalized`, `served_by`, `spoiler`
- `subreddit_id`, `title_length`, `word_count`, `gallery_count`, `subreddit_name_prefixed`
- `total_awards_received`, `body_html`, `media_type`, `comments_per_hour`, `lead_reasons`
- `content_category_confidence`, `content_category_label`, `content_category_match_type`, `content_category_path`, `flair`
- `comment_to_score_ratio`, `engagement_total`, `url_overridden_by_dest`, `thumbnail`, `upvote_ratio`
- `post_hint`, `outbound_url_host`, `crosspost_parent_list_name`, `crosspost_parent_list_title`, `gallery_images_url`
- `media_assets_original_url`, `media_metadata_9l3ste0rw55i1_p_u`, `media_metadata_k9a9zzkuq55i1_e`, `media_metadata_k9a9zzkuq55i1_p_u`, `media_reddit_video_caption_url`
- `media_reddit_video_hls_url`, `preview_video_preview_url`

## Try this example

**[Separate product requests from Reddit mentions](https://apify.com/om_kh/reddit-posts-comments-scraper/examples/vigia-reddit-brand-monitor-quickstart)**

Replace Starbucks with a brand or category. Group results by subreddit and open the original threads before reporting recurring requests.

**Fields to compare**

`subreddit` · `kind` · `sentiment_label` · `buying_intent` · `url`

**Can I count every positive mention as demand?**

No. Look for a concrete request or stated problem. A sentiment label is a review aid and does not establish purchase intent.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Keywords or brand names |
| **We do** | Search all of Reddit, and optionally read the comments |
| **You get** | One row per post: title, text, link, subreddit, author, upvotes, upvote ratio, comments, awards, media and date, plus sentiment, topic and our free lead score (asks for a tool, complains, talks price), plus every field the supplier returns (`source_data`) |
| **It costs** | $0.75 per 1,000 posts, no start fee. Optional scheduled monitoring: +$0.014 per check (one-off runs never pay it). Apify also bills the supplier Actor `fatihtahta/reddit-scraper-search-fast` that this robot runs for you, at its own price (about $1.49 per 1,000 rows; if it is down, the backup `automation-lab/reddit-scraper` runs instead, about $1.15 per 1,000 posts + $0.003 per run). Up to 10 results per run are exempt from the result fee (at most half, rounded down). The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Need a Reddit API key, sign in, or post for you |
| **What others don't do** | Every post gets buying signals explained in plain words: asking for a tool, leaving a competitor, complaining or talking money, with the exact words that triggered each flag and a lead score. A backup source takes over if the first one fails. Monitor mode returns only new posts. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `keywords` | array | Brand, product, or competitor keywords to monitor across Reddit posts. |
| `maxResults` | integer | How many results to read for each keyword: 1 to 500. Default: `15`. |
| `sortBy` | string | Newest first, or the best match for your words. Default: `"new"`. |
| `timeRange` | string | Only posts from this period. Default: `"all"`. |
| `includeComments` | boolean | Return the comments under each post as well. Default: `false`. |
| `maxCommentsPerPost` | integer | Used when comments are on: how many comments to read under each post, 1 to 100. Default: `2`. |
| `currentItems` | array | Skip the chained fetch and pass records directly (no upstream call, no fetch fee). |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
| `sources` | array | Kept for older integrations. Default: `[{"name": "Chained upstream actor", "authorization": "public`. |
| `monitorEnabled` | boolean | The first monitored run stores a free baseline. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice, so separate targets never share state. |

## Example output

A row as shown in the Actor's README:

```json
{
  "record_id": "1xngm90",
  "query_id": "notion",
  "title": "Notion Calendar finally has an iPad app",
  "url": "https://www.reddit.com/r/Notion/comments/1xngm90/notion_calendar_finally_has_an_ipad_app/",
  "text": "https://preview.redd.it/v5mrjaxlcjzh1.png?width=480&format=png&auto=webp&s=fbafcefabba85e9125197a...",
  "author": "(hidden)",
  "published_at": "2026-11-04T06:01:24.000Z",
  "score": 2,
  "kind": "post",
  "sentiment_label": "neutral",
  "sentiment_confidence": 0.39,
  "sentiment_score_normalized": 0.37,
  "content_category_label": "Computer Software and Applications",
  "content_category_path": [
    "Technology & Computing",
    "Computing",
    "Computer Software and Applications"
  ],
  "content_category_confidence": 0.94,
  "content_category_match_type": "multi_signal",
  "upvote_ratio": 1,
  "num_comments": 0,
  "subreddit": "Notion",
  "permalink": "/r/Notion/comments/1xngm90/notion_calendar_finally_has_an_ipad_app/",
  "old_reddit_url": "https://old.reddit.com/r/Notion/comments/1xngm90/notion_calendar_finally_has_an_ipad_app/",
  "flair": "Notion Calendar",
  "over_18": false,
  "is_self": true,
  "is_video": false,
  "is_gallery": false,
  "domain": "self",
  "subreddit_id": "t5_hds7r",
  "subreddit_name_prefixed": "r/Notion",
  "age_hours": 0.0605,
  "retrieved_at": "2026-11-04T06:05:01.858Z",
  "media_type": "text",
  "has_media": false,
  "gallery_count": 0,
  "title_length": 39,
  "body_length": 254,
  "word_count": 36,
  "score_per_hour": 33.0579,
  "comments_per_hour": 0,
  "is_deleted_or_removed": false,
  ...
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/reddit-posts-comments-scraper").call(run_input={
    "keywords": [
        "notion",
        "airtable"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~reddit-posts-comments-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["notion", "airtable"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/reddit-posts-comments-scraper` as a tool.

Full documentation, pricing and the latest changes: [Reddit Keyword Search Scraper - Posts, Comments, Upvotes](https://apify.com/om_kh/reddit-posts-comments-scraper).

## Nothing found

A search, page or account that does not exist, or that nothing matches, is not delivered as a result and not charged as one.

## Nothing found

A search, page or account that does not exist, or that nothing matches, is not delivered as a result and not charged as one.
