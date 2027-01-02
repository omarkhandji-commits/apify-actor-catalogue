---
title: "X Twitter User Profile Scraper - Posts, Followers, Views"
description: "Twitter (X) profile and post scraper API. Export bios and follower counts, then compare replies, likes, reposts and views by post when available. Separate profile and post rows by result type. $0.29 per 1,000 posts + supplier fees. Monitoring adds $0.005 per check."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# X Twitter User Profile Scraper - Posts, Followers, Views

Twitter (X) profile and post scraper API. Export bios and follower counts, then compare replies, likes, reposts and views by post when available. Separate profile and post rows by result type. $0.29 per 1,000 posts + supplier fees. Monitoring adds $0.005 per check.

**Run it on Apify:** [https://apify.com/om_kh/twitter-x-profile-scraper](https://apify.com/om_kh/twitter-x-profile-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

[Check an existing JSON export](../read-results.html#twitter-x-profile-scraper) in your browser. The original file stays unchanged.

## Reading incomplete results

Check resultType before calculating engagement. A profile summary is an account record. Only individual posts can have a replyCount.

The optional `resultNote` explains a missing value or a different row type. A blank value is not proof of zero. Existing columns and the original export remain available.

## Compare responses to posts from one account

Keep replies, reposts and original posts distinct. Public counts can change after collection.

**Key results**

**Text** (`text`) · **Published** (`published_at`) · **Replies** (`replyCount`) · **Open source** (`url`)

Open **Key results** for this short view. Use the other views or the JSON export for details. Blank values mean unavailable, not zero.

**More in the full export**

`profile_engagement_rate_pct`, `profile_last_post_at`, `profile_posts_per_week`, `resultType`, `lang`, `quoteCount`. Availability depends on the selected mode and source.

## Additional export fields by mode

The following keys also appeared in our test. A different search or source may omit them.

- `retweetCount`, `score`, `viewCount`, `bookmarkCount`, `followers`
- `following`, `isBlueVerified`, `location`, `statusesCount`, `verifiedType`
- `author`, `lifetime_posts_per_week`, `profile_posts_analyzed`, `author_contactInfo_links_url`, `author_coverPicture`
- `author_createdAt`, `author_description`, `author_favouritesCount`, `author_followers`, `author_following`
- `author_hasGraduatedAccess`, `author_isBlueVerified`, `author_isTranslator`, `author_isVerified`, `author_location`
- `author_mediaCount`, `author_possiblySensitive`, `author_profileImageShape`, `author_profilePicture`, `author_profilePictureOriginal`
- `author_protected`, `author_statusesCount`, `author_superFollowEligible`, `author_url`, `author_verified`
- `author_verifiedType`, `displayTextRange`, `edit_editTweetIds`, `edit_editableUntilMsecs`, `isNoteTweet`
- `isPinned`, `isQuoteStatus`, `isReply`, `isRetweet`, `isTranslatable`
- `possiblySensitive`, `type`, `viewState`, `author_id`, `media_displayUrl`
- `media_url`, `media_count`, `entities_user_mentions_count`, `entities_user_mentions_name`, `author_contactInfo_links_count`
- `card_bindingValues_card_url`, `card_bindingValues_description`, `card_bindingValues_domain`, `card_bindingValues_title`, `card_name`
- `conversationId`, `entities_urls_url`, `inReplyToUserId`, `accountBasedInAccurate`, `accountBasedIn_level`
- `accountBasedIn_observedAt`, `accountBasedIn_value`, `author_profileDescriptionLanguage`, `businessAccountAffiliatesCount`, `connectedVia`
- `connectedViaAccurate`, `contactInfo_links_count`, `contactInfo_links_url`, `coverPicture`, `creatorSubscriptionsCount`
- `entities_urls_count`, `favouritesCount`, `hasGraduatedAccess`, `hasHiddenSubscriptionsOnProfile`, `highlightsInfo_canHighlightTweets`
- `highlightsInfo_highlightedTweets`, `identityVerification_isIdentityVerified`, `identityVerification_verifiedSinceMsec`, `isProfileTranslatable`, `isVerified`
- `mediaCount`, `noteTweet_id`, `noteTweet_isExpandable`, `noteTweet_noteId`, `profileDescriptionLanguage`
- `profileImageShape`, `profilePicture`, `profilePictureOriginal`, `profileSortEnabled`, `protected`
- `quotedTweetId`, `quotedTweetPermalink_displayUrl`, `quotedTweetPermalink_expandedUrl`, `quotedTweetPermalink_url`, `quoted_tweet_author_coverPicture`
- `quoted_tweet_author_createdAt`, `quoted_tweet_author_description`, `quoted_tweet_author_favouritesCount`, `quoted_tweet_author_followers`, `quoted_tweet_author_following`
- `quoted_tweet_author_hasGraduatedAccess`, `quoted_tweet_author_id`, `quoted_tweet_author_isBlueVerified`, `quoted_tweet_author_isTranslator`, `quoted_tweet_author_isVerified`
- `quoted_tweet_author_location`, `quoted_tweet_author_mediaCount`, `quoted_tweet_author_name`, `quoted_tweet_author_possiblySensitive`, `quoted_tweet_author_profilePicture`
- `quoted_tweet_author_profilePictureOriginal`, `quoted_tweet_author_protected`, `quoted_tweet_author_statusesCount`, `quoted_tweet_author_superFollowEligible`, `quoted_tweet_author_url`
- `quoted_tweet_author_username`, `quoted_tweet_author_verified`, `quoted_tweet_bookmarkCount`, `quoted_tweet_conversationId`, `quoted_tweet_createdAt`
- `quoted_tweet_displayTextRange`, `quoted_tweet_edit_editTweetIds`, `quoted_tweet_edit_editableUntilMsecs`, `quoted_tweet_entities_user_mentions_count`, `quoted_tweet_entities_user_mentions_name`
- `quoted_tweet_inReplyToUserId`, `quoted_tweet_inReplyToUsername`, `quoted_tweet_isNoteTweet`, `quoted_tweet_isPinned`, `quoted_tweet_isQuoteStatus`
- `quoted_tweet_isReply`, `quoted_tweet_isRetweet`, `quoted_tweet_isTranslatable`, `quoted_tweet_likeCount`, `quoted_tweet_quoteCount`
- `quoted_tweet_replyCount`, `quoted_tweet_retweetCount`, `quoted_tweet_text`, `quoted_tweet_type`, `quoted_tweet_url`
- `quoted_tweet_viewCount`, `retweetedAt`, `retweeted_tweet_author_coverPicture`, `retweeted_tweet_author_createdAt`, `retweeted_tweet_author_description`
- `retweeted_tweet_author_favouritesCount`, `retweeted_tweet_author_followers`, `retweeted_tweet_author_following`, `retweeted_tweet_author_hasGraduatedAccess`, `retweeted_tweet_author_id`
- `retweeted_tweet_author_isBlueVerified`, `retweeted_tweet_author_isTranslator`, `retweeted_tweet_author_isVerified`, `retweeted_tweet_author_location`, `retweeted_tweet_author_mediaCount`
- `retweeted_tweet_author_name`, `retweeted_tweet_author_possiblySensitive`, `retweeted_tweet_author_profilePicture`, `retweeted_tweet_author_profilePictureOriginal`, `retweeted_tweet_author_protected`
- `retweeted_tweet_author_statusesCount`, `retweeted_tweet_author_superFollowEligible`, `retweeted_tweet_author_url`, `retweeted_tweet_author_username`, `retweeted_tweet_author_verified`
- `retweeted_tweet_createdAt`, `retweeted_tweet_displayTextRange`, `retweeted_tweet_edit_editTweetIds`, `retweeted_tweet_edit_editableUntilMsecs`, `retweeted_tweet_id`
- `retweeted_tweet_isNoteTweet`, `retweeted_tweet_isPinned`, `retweeted_tweet_isQuoteStatus`, `retweeted_tweet_isReply`, `retweeted_tweet_isRetweet`
- `retweeted_tweet_isTranslatable`, `retweeted_tweet_media_displayUrl`, `retweeted_tweet_media_url`, `retweeted_tweet_possiblySensitive`, `retweeted_tweet_text`
- `retweeted_tweet_type`, `retweeted_tweet_url`, `source`, `superFollowEligible`, `title`
- `usernameChanges_count`, `verificationReason_entities_url`, `verificationReason_text`, `verified`

## Try this example

**[Compare X posts by account and date](https://apify.com/om_kh/twitter-x-profile-scraper/examples/vigia-x-profile-monitor-quickstart)**

Start with the Nike handle. Separate account rows from posts and compare replies and reposts for posts of similar age.

**Fields to compare**

`resultType` · `published_at` · `retweetCount` · `replyCount` · `url`

**What should I do with a missing view count?**

Keep it blank. A missing value does not establish that nobody saw the post.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | X (Twitter) handles |
| **We do** | Read each account's profile and its recent posts |
| **You get** | The profile (followers, following, bio, location, verified type, post count) and one row per post: text, likes, reposts, replies, quotes, views, bookmarks and date, plus every field the supplier returns (`source_data`). **Added by us:** the profile's engagement rate, posts per week and last post date, on every row |
| **It costs** | $0.29 per 1,000 posts, no start fee. Optional scheduled monitoring: +$0.005 per check (one-off runs never pay it). Apify also bills the supplier Actor `xquik/x-profile-scraper` that this robot runs for you, at its own price (about $0.15 per 1,000 results). Up to 10 results per run are exempt from the result fee (at most half, rounded down). The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Sign in to X or need an X API key |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `handles` | array | X/Twitter handles to monitor for new posts (with or without the @ sign). |
| `maxResults` | integer | How many results to read for each profile: 1 to 500. Default: `20`. |
| `currentItems` | array | Skip the chained fetch and pass posts directly (no upstream call, no fetch fee). |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |
| `sources` | array | Kept for older integrations. Default: `[{"name": "Chained X/Twitter actor", "authorization": "publi`. |
| `monitorEnabled` | boolean | The first monitored run stores a free baseline. Default: `false`. |
| `monitorId` | string | Pins the persistent baseline to a name of your choice. |

## Example output

A row as shown in the Actor's README:

```json
{
  "record_id": "2065071905791500430",
  "query_id": "nike",
  "url": "https://x.com/Nike/status/2065071905791500430",
  "text": "Our collars are popped",
  "author": "(hidden here)",
  "published_at": "Thu Jun 11 14:01:24 +0000 2026",
  "score": 417,
  "retweetCount": 41,
  "replyCount": 65,
  "quoteCount": 4,
  "viewCount": 162661,
  "bookmarkCount": 37,
  "displayTextRange": [
    0,
    22
  ],
  "isNoteTweet": false,
  "isPinned": false,
  "isQuoteStatus": true,
  "isReply": false,
  "isRetweet": false,
  "isTranslatable": false,
  "lang": "en",
  "quotedTweetId": "2065071816536891421",
  "type": "tweet",
  "viewState": "EnabledWithCount",
  "resultType": "profileTweet",
  "edit_editableUntilMsecs": "1781190084000",
  "edit_editTweetIds": [
    "2065071905791500430"
  ],
  "quotedTweetPermalink_displayUrl": "x.com/nikefootball/s…",
  "quotedTweetPermalink_expandedUrl": "https://twitter.com/nikefootball/status/2065071816536891421",
  "quotedTweetPermalink_url": "https://t.co/U2MsqgfNI6",
  "author_id": "(hidden here)",
  "author_followers": "(hidden here)",
  "author_following": "(hidden here)",
  "author_verified": "(hidden here)",
  "author_isBlueVerified": "(hidden here)",
  "author_isVerified": "(hidden here)",
  "author_profilePicture": "(hidden here)",
  "author_profilePictureOriginal": "(hidden here)",
  "author_coverPicture": "(hidden here)",
  "author_description": "(hidden here)",
  ...
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/twitter-x-profile-scraper").call(run_input={
    "handles": [
        "nike",
        "stripe"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~twitter-x-profile-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"handles": ["nike", "stripe"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/twitter-x-profile-scraper` as a tool.

Full documentation, pricing and the latest changes: [X Twitter User Profile Scraper - Posts, Followers, Views](https://apify.com/om_kh/twitter-x-profile-scraper).

## Compare two full exports locally

Download the batch report REPORT.html and open it locally in a browser with JavaScript enabled. Select earlier and later complete JSON arrays from the same search. Do not use changes-only feeds. Match by url and review text, replyCount. Export the differences as CSV. The comparison runs locally and does not start another run. Missing keys and conflicting rows require review. A missing listing can reflect a collection limit.
