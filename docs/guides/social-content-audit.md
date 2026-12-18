---
title: "Audit a competitor’s social publishing calendar"
description: "Compare Instagram accounts, campaign hashtags and public posts across networks with repeatable checks for dates, formats and engagement."
---

[All examples](../examples-by-need.md) · [Catalogue home](../index.md)

# Audit a competitor’s social publishing calendar

A marketing manager reviewing several accounts can start with two weeks of recent posts. Keep the post link, date and format. Count posts per account per week, then compare video posts of a similar age separately from photos.

## What to record

[Compare two JSON exports](../compare-exports.html) in your browser. Use a unique field and keep the same search settings for both runs. Only matched rows can show a field change.

A repost is not an original publication. A missing view count is not zero. Keep follower counts per network and report public interactions separately from campaign conversions.

## Audit a public Instagram content calendar

Use Nike as the starting profile. Separate Reels from still images and compare comments across posts of similar age.

**Fields to compare**

`published_at` · `type` · `videoViewCount` · `commentsCount` · `url`

**Should I treat missing video views as zero?**

No. Some post types have no video metric. Compare equivalent formats and keep missing values separate.

$1 per 1,000 posts + $0.001 per run + supplier fees. Monitoring adds $0.005 per check.

**[Open the example on Apify](https://apify.com/om_kh/instagram-profile-scraper/examples/vigia-instagram-profile-monitor-quickstart)** · [Review inputs and pricing](../actors/instagram-profile-scraper.md)

## Review posts from a hashtag campaign

Replace #nike with your campaign tag. Keep one row per post URL and review the captions before comparing interactions.

**Fields to compare**

`published_at` · `text` · `likesCount` · `commentsCount` · `url`

**Do hashtag matches prove a paid partnership?**

No. A public tag can be used by anyone. Check the content and any available partnership label before attributing a post to your campaign.

$1 per 1,000 posts + $0.001 per run + supplier fees. Monitoring adds $0.005 per check.

**[Open the example on Apify](https://apify.com/om_kh/instagram-hashtag-scraper/examples/monitor-brand-hashtag-for-new-posts)** · [Review inputs and pricing](../actors/instagram-hashtag-scraper.md)

## Compare public profiles across social networks

Start with Nike on Instagram. Add another supported account and save a second export later to compare the same profile over time.

**Fields to compare**

`platform` · `username` · `followers` · `biography` · `url`

**Can I add follower counts to get unique reach?**

No. Followers can overlap between platforms. Keep the platform and username together and compare each account against its own baseline.

$2.16 per 1,000 profiles + $0.001 per run + supplier fees. Monitoring adds $0.005 per check.

**[Open the example on Apify](https://apify.com/om_kh/instagram-tiktok-profile-scraper/examples/vigia-social-growth-delta-quickstart)** · [Review inputs and pricing](../actors/instagram-tiktok-profile-scraper.md)

## Compare X posts by account and date

Start with the Nike handle. Separate account rows from posts and compare replies and reposts for posts of similar age.

**Fields to compare**

`resultType` · `published_at` · `retweetCount` · `replyCount` · `url`

**What should I do with a missing view count?**

Keep it blank. A missing value does not establish that nobody saw the post.

$0.29 per 1,000 posts + supplier fees. Monitoring adds $0.005 per check.

**[Open the example on Apify](https://apify.com/om_kh/twitter-x-profile-scraper/examples/vigia-x-profile-monitor-quickstart)** · [Review inputs and pricing](../actors/twitter-x-profile-scraper.md)

## Separate original posts from ReTruths

Start with the example account and sort by date. Separate redistributed content before counting original statements.

**Fields to compare**

`accountHandle` · `createdAt` · `isRetruth` · `replies` · `url`

**How do I verify a quote before citing it?**

Follow the original post URL and check the account, date and surrounding context. A ReTruth can repeat another account's words.

$3 per 1,000 posts + $0.001 per run.

**[Open the example on Apify](https://apify.com/om_kh/truth-social-scraper/examples/truth-social-scraper-realdonaldtrump)** · [Review inputs and pricing](../actors/truth-social-scraper.md)

## Before scaling up

Check a few source links and compare the number of usable rows with the amount charged. Missing fields and incomplete results should be reviewed separately.
