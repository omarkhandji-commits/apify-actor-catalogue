---
title: "Truth Social Scraper API - Posts, Likes, ReTruths"
description: "Use the Truth Social scraper API to compare original posts and ReTruths by date, likes, replies and links. Filter by media or date. A post without text can still have photos or video. No login to Truth Social. $3 per 1,000 posts + $0.001 per run."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Truth Social Scraper API - Posts, Likes, ReTruths

Use the Truth Social scraper API to compare original posts and ReTruths by date, likes, replies and links. Filter by media or date. A post without text can still have photos or video. No login to Truth Social. $3 per 1,000 posts + $0.001 per run.

**Run it on Apify:** [https://apify.com/om_kh/truth-social-scraper](https://apify.com/om_kh/truth-social-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

[Check an existing JSON export](../read-results.html#truth-social-scraper) in your browser. The original file stays unchanged.

## Reading incomplete results

Open mediaUrls for posts without captions. A photo or video may be the entire post. No caption is invented from a filename or an image.

The optional `resultNote` explains a missing value or a different row type. A blank value is not proof of zero. Existing columns and the original export remain available.

## Compare audience response to public posts

Separate original posts and reposts before comparing reactions. A media-only post can have no body text.

**Key results**

**Text** (`text`) · **Likes** (`likes`) · **Replies** (`replies`) · **Open source** (`url`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`accountHandle`, `createdAt`, `isRetruth`, `retruths`, `mediaUrls`, `linkUrl`. Availability depends on the selected mode and source.

## Additional export fields by mode

The following keys also appeared in our test. A different search or source may omit them.

- `accountAvatar`, `accountCreatedAt`, `accountFollowers`, `accountFollowing`, `accountId`
- `accountName`, `accountPostsCount`, `accountVerified`, `accountWebsite`, `contentHtml`
- `downvotes`, `evidence`, `isPinned`, `isQuote`, `isReply`
- `isSensitive`, `isSponsored`, `mediaCount`, `postId`, `upvotes`
- `visibility`, `mediaPreviewUrls`, `mediaTypes`, `language`, `mentions`
- `quoteId`, `retruthOf`, `videoDurationSeconds`, `linkImage`, `linkProvider`
- `linkTitle`, `linkDescription`

## Try this example

**[Separate original posts from ReTruths](https://apify.com/om_kh/truth-social-scraper/examples/truth-social-scraper-realdonaldtrump)**

Start with the example account and sort by date. Separate redistributed content before counting original statements.

**Fields to compare**

`accountHandle` · `createdAt` · `isRetruth` · `replies` · `url`

**How do I verify a quote before citing it?**

Follow the original post URL and check the account, date and surrounding context. A ReTruth can repeat another account's words.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 20 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Public Truth Social account names |
| **We do** | Read each account's posts, back to any date |
| **You get** | One row per post: text, date, likes, ReTruths, replies, media, links, hashtags and mentions, with the account's followers and verified badge |
| **It costs** | $3 per 1,000 posts + $0.001 per run. Up to 20 posts per run are exempt from the result fee (at most half, rounded down); an account that does not exist is never charged. No supplier fee. The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Search by keyword or show trends (Truth Social needs a login for those) |
| **What others don't do** | Includes polls and an only-new-since-last-run mode, with filters by date, replies and media. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `accounts` | array | Truth Social handles or profile links (truthsocial.com/@handle), one per line (up to 50). Default: `["realDonaldTrump"]`. |
| `maxPostsPerAccount` | integer | Newest first, 1 to 5,000. Default: `100`. |
| `postedAfter` | string | Only posts on or after this date (YYYY-MM-DD). |
| `includeReplies` | boolean | Also return the account's replies to other posts. Default: `false`. |
| `onlyReplies` | boolean | Keep only the posts the account wrote in reply to someone. Default: `false`. |
| `onlyMedia` | boolean | Keep only posts with a photo or a video. Default: `false`. |
| `onlyNewPosts` | boolean | Return only new posts since the previous run for each account, with the $0.001 run fee still applying even if no new posts are found. Default: `false`. |
| `olderThanPostId` | string | Read the timeline from just under a known post ID, to continue an earlier export. |
| `postUrls` | array | Post links or post IDs to fetch one by one, instead of or in addition to whole timelines. |
| `maxTotalChargeUsd` | number | Optional hard cost cap for this run. |

## Example output

A row as shown in the Actor's README:

```json
{
  "status": "ok",
  "postId": "117496430405406772",
  "url": "https://truthsocial.com/@realDonaldTrump/117496430405406772",
  "createdAt": "2026-10-24T14:47:27.153Z",
  "text": "RT: https://truthsocial.com/users/realDonaldTrump/statuses/117495828914407705Georgia: See you at 7 P.M. MAKE AMERICA GREAT AGAIN! Preside...",
  "isRetruth": false,
  "isReply": false,
  "isQuote": true,
  "replies": 678,
  "retruths": 2161,
  "likes": 8910,
  "linkUrl": "https://www.youtube.com/live/9eW9_If62pc?si=oQjVlT916OMjbXkH",
  "linkTitle": "LIVE: President Trump Holds a Rally in Macon, GA - 10/24/26",
  "mentions": "(hidden here)",
  "language": "en",
  "contentHtml": "<p><span class=\"quote-inline\"><br/>RT: https://truthsocial.com/users/realDonaldTrump/statuses/117495828914407705</span>Georgia: See you a...",
  "quoteId": "117495828914407705",
  "linkImage": "https://static-assets-1.truthsocial.com/tmtg:prime-ts-assets/cache/preview_cards/images/078/310/207/original/e23c906f45f5e9fc.jpg",
  "isPinned": false,
  "isSensitive": false,
  "visibility": "public",
  "linkDescription": "Join RSBN LIVE as we give you exclusive on the ground coverage of President Trump's Rally in Macon, GA. Subscribe on Rumble: https://rumb...",
  "linkProvider": "www.youtube.com",
  "mediaCount": 0,
  "isSponsored": false,
  "upvotes": 8910,
  "downvotes": 0,
  "accountHandle": "(hidden here)",
  "accountName": "Donald J. Trump",
  "accountFollowers": 13131819,
  "accountVerified": true,
  "accountFollowing": "(hidden here)",
  "accountPostsCount": 37552,
  "accountCreatedAt": "2022-02-11T16:16:57.705Z",
  "accountAvatar": "(hidden here)",
  "accountWebsite": "www.DonaldJTrump.com",
  "accountId": "107780257626128497"
}
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/truth-social-scraper").call(run_input={
    "accounts": [
        "realDonaldTrump"
    ],
    "maxPostsPerAccount": 40
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~truth-social-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"accounts": ["realDonaldTrump"], "maxPostsPerAccount": 40}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/truth-social-scraper` as a tool.

Full documentation, pricing and the latest changes: [Truth Social Scraper API - Posts, Likes, ReTruths](https://apify.com/om_kh/truth-social-scraper).

## Compare two full exports locally

Download the batch report REPORT.html and open it locally in a browser with JavaScript enabled. Select earlier and later complete JSON arrays from the same search. Do not use changes-only feeds. Match by url and review text, isRetruth. Export the differences as CSV. The comparison runs locally and does not start another run. Missing keys and conflicting rows require review. A missing listing can reflect a collection limit.

On monitored batch runs, the account cursor waits for undelivered posts in the fetched batch. Older posts outside the requested window may be missed.
