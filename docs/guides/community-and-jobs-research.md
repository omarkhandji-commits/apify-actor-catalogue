---
title: "Review community requests and compare hiring signals"
description: "Collect public requests and compare advertised vacancies as separate sources for market research. Verify the original post or job before drawing conclusions."
---

[All examples](../examples-by-need.md) · [Catalogue home](../index.md)

# Review community requests and compare hiring signals

When researching a product idea, separate direct requests for help from general discussion. Review the thread and date. For a hiring study, compare a specific job title by market and pay interval in a separate sheet.

## What to record

[Compare two JSON exports](../compare-exports.html) in your browser. Use a unique field and keep the same search settings for both runs. Only matched rows can show a field change.

One post can contain several replies. A job may appear more than once. Count distinct underlying sources and never treat either data source as proof of purchase intent.

## Separate product requests from Reddit mentions

Replace Starbucks with a brand or category. Group results by subreddit and open the original threads before reporting recurring requests.

**Fields to compare**

`subreddit` · `kind` · `sentiment_label` · `buying_intent` · `url`

**Can I count every positive mention as demand?**

No. Look for a concrete request or stated problem. A sentiment label is a review aid and does not establish purchase intent.

$0.75 per 1,000 posts + supplier fees. Monitoring adds $0.014 per check.

**[Open the example on Apify](https://apify.com/om_kh/reddit-posts-comments-scraper/examples/vigia-reddit-brand-monitor-quickstart)** · [Review inputs and pricing](../actors/reddit-posts-comments-scraper.md)

## Review public contributions across subreddits

Use the example profile or a public account you manage. Group entries by community and review the linked context of each contribution.

**Fields to compare**

`kind` · `subreddit` · `published_at` · `score` · `url`

**Can I compare a comment directly with an original post?**

Separate posts from comments first. Scores mean different things across communities, and content that is no longer public can be missing.

$0.75 per 1,000 posts + supplier fees. Monitoring adds $0.005 per check.

**[Open the example on Apify](https://apify.com/om_kh/reddit-user-scraper/examples/vigia-reddit-user-monitor-quickstart)** · [Review inputs and pricing](../actors/reddit-user-scraper.md)

## Compare data analyst job listings across markets

Start with data analyst roles in Australia and Singapore. Separate markets and salary periods before comparing advertised ranges.

**Fields to compare**

`title` · `company` · `country` · `salaryMin` · `salaryMax` · `salaryPeriod` · `url`

**Should I combine all salary figures in one average?**

No. Check currency and pay period first. Leave undisclosed amounts blank and keep the job link for verification.

$1 per 1,000 jobs + $1 per 1,000 for full details + $0.001 per run.

**[Open the example on Apify](https://apify.com/om_kh/seek-jobstreet-jobs-scraper/examples/seek-jobstreet-jobs-scraper-data-analyst)** · [Review inputs and pricing](../actors/seek-jobstreet-jobs-scraper.md)

## Before scaling up

Check a few source links and compare the number of usable rows with the amount charged. Missing fields and incomplete results should be reviewed separately.
