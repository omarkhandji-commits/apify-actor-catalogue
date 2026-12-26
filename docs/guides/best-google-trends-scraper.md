---
title: "Best Google Trends Scraper in 2026 — Speed, Price and Success Rates"
description: "Which Google Trends scraper works reliably? Store success rates, price per 1,000 keywords, and a dated 10-keyword test. Plus why related topics come back empty for every tool."
---

[← All guides](index.md) · [All Actors](../all-actors.md)

# Best Google Trends Scraper in 2026 — Speed, Price and Success Rates

*Written by the maker of the Google Trends Scraper (om_kh). Store figures are public and anyone can check them.*

## Which Google Trends scraper is the most reliable?

On 25 December 2026, all the main Google Trends Actors on the Apify Store work well: 97% to 100% of their runs succeed. (In October 2026 the most-used one, apify/google-trends-scraper, was at 56%; it has recovered since.) The **[Google Trends Scraper (om_kh)](https://apify.com/om_kh/google-trends-scraper)** had all of its 215 runs succeed over 30 days, far fewer runs than the leaders, and was the fastest in our test: **10 keywords in 19 seconds**, against 46 to 94 seconds for three others.

## The main Google Trends scrapers on Apify

Store figures read on 2026-12-25. Prices are the free-plan prices.

| Actor | Users (30 days) | Rating | Runs that succeed (30 days) | Price |
|---|---|---|---|---|
| apify / Google Trends Scraper | 4,361 | 4.2 (33 reviews) | 97% | $6 per 1,000 results |
| automationnation / Google Trends Scraper | 1,272 | — | 99.6% | **$1 per 1,000 keywords**, $1.20 per 1,000 trending searches |
| data_xplorer / Google Trends Fast Scraper | 816 | 4.9 (4 reviews) | 99.8% | $0.025 per run + $2 per 1,000 results |
| scrapesage / Google Trends Scraper | 449 | — | 99.5% | $4 per 1,000 keywords |
| khadinakbar / Google Trends Scraper | 69 | — | 98.9% | $3 per 1,000 results |
| **om_kh / Google Trends Scraper** | 5 | — | **100%** (215 runs) | $2 per 1,000 keywords, $1 per 1,000 trending searches, $0.001 per run |

## Head to head, same 10 keywords

Run on 2026-12-25 at the same minute: United States, past 12 months, 9 real keywords ("matcha", "ozempic", "mortgage rates", "n8n", "air fryer"...) and one made up.

| | om_kh | apify | automationnation | scrapesage |
|---|---|---|---|---|
| Real keywords answered | 9 of 9 | 9 of 9 | 9 of 9 | 8 of 9 |
| Time | **19 s** | 82 s | 46 s | 94 s |
| Made-up keyword | explained, free | empty row | explained, free | empty row |
| Average, peak and direction computed | yes | no | yes | yes |

## Why are Google Trends related topics empty?

On 2026-10-17, Google sent an empty related-topics list to every automated request we tried: direct requests, and a headless Chrome browser opening the normal Google Trends page. Google marks these requests as `USER_TYPE_SCRAPER` and fills related topics only for its own website. Related **queries**, including "Breakout" ones, still come back in full.

## Which one should I pick?

- **Speed, a plain sentence per keyword, several countries or cities at once:** the [Google Trends Scraper (om_kh)](https://apify.com/om_kh/google-trends-scraper).
- **The lowest price per keyword, or news articles for most trending searches:** automationnation.
- **The longest track record and the most reviews:** apify/google-trends-scraper.

## Does it work with n8n, Make or an AI agent?

Yes, through the Apify API. It also works as an MCP tool: add `om_kh/google-trends-scraper` at `https://mcp.apify.com`. See also the [Google Trends API guide](google-trends-api.md).

<script type="application/ld+json">
{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": "Which Google Trends scraper is the most reliable?", "acceptedAnswer": {"@type": "Answer", "text": "On 25 December 2026 the main Google Trends Actors on the Apify Store all succeed in 97% to 100% of their runs. The Google Trends Scraper by om_kh had all 215 runs succeed over 30 days and was the fastest in a 10-keyword test: 19 seconds, against 46 to 94 seconds for three others."}}, {"@type": "Question", "name": "Why are Google Trends related topics empty?", "acceptedAnswer": {"@type": "Answer", "text": "Google marks automated requests as USER_TYPE_SCRAPER and fills related topics only for its own website. In a test on 2026-10-17, both direct requests and a headless Chrome browser got an empty list. Related queries still come back in full."}}]}
</script>
