---
title: "YouTube Business Email Scraper - Bio, Website, Videos $10/1K"
description: "YouTube business email scraper and extractor for influencer outreach: creator emails from the bio, website, link page, latest videos, Steam and podcast pages. MX-checked, disposable flagged, no login. Found on 23-61% of channels in our tests. $10/1K emails."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# YouTube Business Email Scraper - Bio, Website, Videos $10/1K

YouTube business email scraper and extractor for influencer outreach: creator emails from the bio, website, link page, latest videos, Steam and podcast pages. MX-checked, disposable flagged, no login. Found on 23-61% of channels in our tests. $10/1K emails.

**Run it on Apify:** [https://apify.com/om_kh/youtube-channel-email-scraper](https://apify.com/om_kh/youtube-channel-email-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

[Check an existing JSON export](../read-results.html#youtube-channel-email-scraper) in your browser. The original file stays unchanged.

## How to check your export

Check `emailSource` alongside `emailFoundIn` before using a contact. A blank email with `hasHiddenEmail` means YouTube hides an address. A blank email alone does not establish whether the channel has one. Use `channelId` to match later exports.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 10 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | YouTube @handles, channel links, video links, or a keyword such as `home workout`, optionally in another language (`es`, `fr`, `de`…) and for channels created in a date window |
| **We do** | Read the channel bio, the creator's own website and link-in-bio page, their latest video descriptions, their Steam game page and their podcast feed, then check that the email's domain can receive mail |
| **You get** | One row per channel: the public email, where it was found, subscribers, country, social links, website, last upload date and average views of the latest videos. How many channels have a public email depends on the niche: 61% in our four-niche test of 2026-11-03 (36 of 59), 47% on `cooking channel` and 23% on `fitness coach` on 2026-12-10 (100 and 30 channels). Small channels and coaches often keep it only behind YouTube's button |
| **It costs** | $0.50 per 1,000 channels checked + $10 per 1,000 emails found, + $0.001 per run. 1,000 channels with 250 emails = **$3.00** (plus the run fee). Up to 10 results per run are exempt from the result fee (at most half, rounded down). The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Sign in to YouTube, solve CAPTCHAs, or read the email hidden behind YouTube's "View email address" button (those channels are flagged with `hasHiddenEmail`) |
| **Good to know** | Six places are read: the bio, the creator's website, link-in-bio pages, latest video descriptions, the creator's own Steam game page and podcast feed. Each address says where it was found (`emailSource`) and whether its domain can receive mail. Hidden-email channels are flagged, never bypassed. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `channels` | array | YouTube channel URLs, @handles or channel IDs (UC...), one per line. Default: `["https://www.youtube.com/@mkbhd", "@veritasium"]`. |
| `searchTerms` | array | Optional keywords: the Actor runs YouTube's channel search and checks every channel found (up to 20 keywords). Default: `["home workout"]`. |
| `maxChannelsPerSearch` | integer | 1 to 500. Default: `50`. |
| `minSubscribers` | integer | Optional, keyword search only: skip channels below this size. |
| `maxSubscribers` | integer | Optional, keyword search only: skip channels above this size (micro-influencers). |
| `country` | string | Optional: keep only channels whose About page shows this country (e.g. United States, France). |
| `language` | string | Two letters (es, fr, de, pt, ja...): the keyword search is ranked in this language, so you get Spanish, French or German creators for the same keywords. |
| `joinedAfter` | string | YYYY-MM-DD. |
| `joinedBefore` | string | YYYY-MM-DD. |
| `followWebsites` | boolean | When the bio has no email, open the creator's own links (website contact, about and legal pages, Linktree-type pages) and then the descriptions of the 5 latest videos to find a public email. Default: `true`. |
| `includeActivity` | boolean | Adds lastUploadAt, daysSinceLastUpload and recentAvgViews (average views of the 10 latest videos) to every channel, so you can skip inactive creators. Default: `true`. |
| `onlyWithEmail` | boolean | Hide checked channels without a public email from the results. Default: `false`. |
| `skipKnownChannels` | boolean | Remembers every channel your runs returned (in a key-value store of your own account) and skips them in later runs, so a repeated keyword search never charges the same channel twice. Default: `false`. |
| `memoryName` | string | Name of the key-value store that holds the remembered channels. |
| `maxTotalChargeUsd` | number | Optional hard cost cap for this run. |

## Example output

A row as shown in the Actor's README:

```json
{
  "status": "ok",
  "channelId": "UCBJycsmduvYEL83R_U4JriQ",
  "title": "Marques Brownlee",
  "handle": "@mkbhd",
  "channelUrl": "https://www.youtube.com/@mkbhd",
  "email": "b***@mkbhd.com",
  "emailFoundIn": "channel_bio",
  "emailSource": "https://www.youtube.com/@mkbhd",
  "emailVerification": "mx_valid",
  "emailDisposable": false,
  "emailIsRoleAccount": true,
  "hasHiddenEmail": true,
  "allEmails": [
    "b***@mkbhd.com"
  ],
  "subscribers": 21500000,
  "country": "United States",
  "totalViews": 5988426158,
  "videoCount": 1877,
  "joinedAt": "2008-03-21",
  "socialLinks": [
    "https://twitter.com/MKBHD",
    "https://instagram.com/MKBHD",
    "https://youtube.com/c/TheStudio"
  ],
  "websiteLinks": [],
  "description": "MKBHD: Quality Tech Videos | YouTuber | Geek | Consumer Electronics | Tech Head | Internet...",
  "lastUploadAt": "2026-12-23",
  "daysSinceLastUpload": 7,
  "recentAvgViews": 6310000,
  "recentVideosCounted": 10
}
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/youtube-channel-email-scraper").call(run_input={
    "channels": [
        "https://www.youtube.com/@mkbhd",
        "@veritasium"
    ],
    "searchTerms": [
        "home workout"
    ],
    "maxChannelsPerSearch": 15
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~youtube-channel-email-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"channels": ["https://www.youtube.com/@mkbhd", "@veritasium"], "searchTerms": ["home workout"], "maxChannelsPerSearch": 15}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/youtube-channel-email-scraper` as a tool.

Full documentation, pricing and the latest changes: [YouTube Business Email Scraper - Bio, Website, Videos $10/1K](https://apify.com/om_kh/youtube-channel-email-scraper).

Sponsor addresses are left out: affiliate links and other sites' legal pages do not count as the creator's contact.
