---
title: "Reddit User Scraper API - Posts, Comments, Upvotes, Flair"
description: "Export a Reddit user's public posts and optional comments by username or URL. Compare titles, text, scores, dates and discussion links by subreddit. Link posts can lack text. No login to Reddit. $0.75 per 1,000 posts + supplier fees. Monitoring adds $0.005 per check."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Reddit User Scraper API - Posts, Comments, Upvotes, Flair

Export a Reddit user's public posts and optional comments by username or URL. Compare titles, text, scores, dates and discussion links by subreddit. Link posts can lack text. No login to Reddit. $0.75 per 1,000 posts + supplier fees. Monitoring adds $0.005 per check.

**Run it on Apify:** [https://apify.com/om_kh/reddit-user-scraper](https://apify.com/om_kh/reddit-user-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

[Check an existing JSON export](../read-results.html#reddit-user-scraper) in your browser. The original file stays unchanged.

## Reading incomplete results

Check kind for the record type. Use title and url for link posts with no written body. A comment can have text without a headline.

The optional `resultNote` explains a missing value or a different row type. A blank value is not proof of zero. Existing columns and the original export remain available.

## Compare a user's posts and comments

Separate the content types before comparing scores. A link post may have an empty body.

**Key results**

**Post or comment** (`kind`) · **Text** (`text`) · **Score** (`score`) · **Open source** (`url`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`author`, `buying_intent`, `lead_score`, `num_comments`, `published_at`, `sentiment_label`. Availability depends on the selected mode and source.

## Additional export fields by mode

The following keys also appeared in our test. A different search or source may omit them.

- `subreddit`, `title`, `age_hours`, `author_fullname`, `body_length`
- `comments_per_hour`, `complaint`, `domain`, `gallery_count`, `has_media`
- `is_deleted_or_removed`, `is_gallery`, `is_high_engagement`, `is_question`, `is_video`
- `media_type`, `mentions_price`, `old_reddit_url`, `over_18`, `permalink`
- `query`, `retrieved_at`, `score_per_hour`, `sentiment_confidence`, `sentiment_score`
- `sentiment_score_normalized`, `served_by`, `subreddit_id`, `title_length`, `upvote_ratio`
- `word_count`, `total_awards_received`, `comment_to_score_ratio`, `engagement_total`, `outbound_url_host`
- `url_overridden_by_dest`, `is_self`, `subreddit_name_prefixed`, `flair`, `crosspost_parent_list_count`
- `crosspost_parent_list_name`, `crosspost_parent_list_title`, `body_html`, `lead_reasons`, `content_category_confidence`
- `content_category_label`, `content_category_match_type`, `content_category_path`, `preview_images_count`

## Try this example

**[Review public contributions across subreddits](https://apify.com/om_kh/reddit-user-scraper/examples/vigia-reddit-user-monitor-quickstart)**

Use the example profile or a public account you manage. Group entries by community and review the linked context of each contribution.

**Fields to compare**

`kind` · `subreddit` · `published_at` · `score` · `url`

**Can I compare a comment directly with an original post?**

Separate posts from comments first. Scores mean different things across communities, and content that is no longer public can be missing.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Reddit usernames or profile links |
| **We do** | Read each user's posts, and optionally their comments |
| **You get** | One row per post: title, text, link, subreddit, upvotes, upvote ratio, comments, awards, flair, media, NSFW flag and date, plus sentiment, topic and our free lead score (asks for a tool, complains, talks price), plus every field the supplier returns (`source_data`) |
| **It costs** | Our fee is $0.75 per 1,000 posts; the optional scheduled monitoring adds $0.005 per check (one-off runs never pay it). Apify also bills the supplier Actor `fatihtahta/reddit-scraper-search-fast` that this robot runs for you, at its own price (about $1.49 per 1,000 rows; if it is down, the backup `automation-lab/reddit-scraper` runs instead, about $1.15 per 1,000 posts + $0.003 per run). The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Need a Reddit API key, sign in, or read private content |
| **What others don't do** | Every post gets buying signals explained in plain words (asking for a tool, leaving a competitor, complaining, talking money) with the words that triggered them, plus a backup source. Monitor mode returns only new posts. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `userUrls` | array | Full Reddit user profile URLs to monitor (e.g. https://www.reddit.com/user/spez/). |
| `maxResults` | integer | How many results to read for each user: 1 to 500. Default: `15`. |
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
  "record_id": "1xiupm0",
  "query_id": "spez",
  "title": "About that login screen",
  "url": "https://www.reddit.com/r/u_spez/comments/1xiupm0/about_that_login_screen/",
  "text": "I want to talk about a big change we're making on Reddit: we're going to evolve Reddit to being a...",
  "author": "(hidden)",
  "published_at": "2026-10-29T20:08:37.000Z",
  "score": 0,
  "kind": "post",
  "query": "https://www.reddit.com/user/spez/submitted/",
  "upvote_ratio": 0.26865671641791045,
  "num_comments": 483,
  "subreddit": "u_spez",
  "permalink": "/r/u_spez/comments/1xiupm0/about_that_login_screen/",
  "old_reddit_url": "https://old.reddit.com/r/u_spez/comments/1xiupm0/about_that_login_screen/",
  "is_self": true,
  "is_video": false,
  "is_gallery": false,
  "domain": "self",
  "subreddit_id": "t5_3k30p",
  "subreddit_name_prefixed": "r/u_spez",
  "age_hours": 129.9408,
  "retrieved_at": "2026-11-04T06:05:03.863Z",
  "media_type": "text",
  "has_media": false,
  "gallery_count": 0,
  "title_length": 23,
  "body_length": 4812,
  "word_count": 831,
  "score_per_hour": 0,
  "comments_per_hour": 3.7171,
  "is_deleted_or_removed": false,
  "is_high_engagement": false,
  "total_awards_received": 10,
  "author_fullname": "(hidden)",
  "served_by": "fatihtahta/reddit-scraper-search-fast",
  "buying_intent": true,
  "complaint": true,
  "mentions_price": false,
  "is_question": false,
  "lead_score": 70,
  "lead_reasons": [
    "asks: looking for",
    "complains: doesn't work"
  ...
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/reddit-user-scraper").call(run_input={
    "userUrls": [
        "https://www.reddit.com/user/spez/"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~reddit-user-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"userUrls": ["https://www.reddit.com/user/spez/"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/reddit-user-scraper` as a tool.

Full documentation, pricing and the latest changes: [Reddit User Scraper API - Posts, Comments, Upvotes, Flair](https://apify.com/om_kh/reddit-user-scraper).

## Nothing found

A search, page or account that does not exist, or that nothing matches, is not delivered as a result and not charged as one.
