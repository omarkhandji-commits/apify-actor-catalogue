---
title: "Build a local business directory and check what changed"
description: "Find local businesses, review website coverage and compare newly seen listings. See how to check company contact evidence before a CRM import."
---

[All examples](../examples-by-need.md) · [Catalogue home](../index.md)

# Build a local business directory and check what changed

For a city directory, use one category and one market at a time. Save place IDs, websites and the date of the search. Verify newly seen entries against the previous export. A business can be new to your search without being newly opened.

## What to record

[Compare two JSON exports](../compare-exports.html) in your browser. Use a unique field and keep the same search settings for both runs. Only matched rows can show a field change.

Review missing website fields before enriching a list. For a company domain, keep the source page alongside any published business address. A valid mail server alone cannot verify a specific mailbox. Use only information you are entitled to process.

## Build a local coffee shop directory

Start with coffee shops in Austin. Deduplicate by place ID, then review listings without a website and verify them on Maps.

**Fields to compare**

`title` · `address` · `website` · `phone` · `placeId`

**Does an empty website field prove the business has no site?**

No. A website may be missing from the listing. Verify before using the directory for market research.

$0.92 per 1,000 places + $0.001 per run + supplier fees. Monitoring adds $0.005 per check.

**[Open the example on Apify](https://apify.com/om_kh/google-maps-business-scraper/examples/vigia-local-business-monitor-quickstart)** · [Review inputs and pricing](../actors/google-maps-business-scraper.md)

## Find businesses newly seen in your city search

Run the Austin coffee shop search once to establish coverage. Repeat the same area and category to review newly seen place IDs.

**Fields to compare**

`business_name` · `category` · `address` · `review_count` · `google_maps_url`

**Is a newly seen business a confirmed grand opening?**

No. A business may have been missing from a previous search. Check the listing before assigning an opening date.

$3 per 1,000 new businesses + $0.001 per run + supplier fees. Monitoring adds $0.01 per check.

**[Open the example on Apify](https://apify.com/om_kh/google-maps-new-business-scraper/examples/vigia-maps-new-business-monitor-quickstart)** · [Review inputs and pricing](../actors/google-maps-new-business-scraper.md)

## Verify public company contacts before CRM import

Start with the sample website. Review the evidence for each address and keep company-level contacts supported by a source page.

**Fields to compare**

`website` · `business_contacts` · `confidence` · `evidence`

**Does a mail server check guarantee delivery?**

No. It checks the mail setup for the domain. Confirm the evidence and whether you have permission to use each contact.

$0.01 per verified lead plus $0.001 per run. Up to 5 eligible leads per run are exempt from the result fee, capped at half rounded down.

**[Open the example on Apify](https://apify.com/om_kh/vigia-lead-quality-api/examples/vigia-lead-quality-api-quickstart)** · [Review inputs and pricing](../actors/vigia-lead-quality-api.md)

## Review unanswered questions by location

Replace the example place with a location you manage. Check the dates and review unanswered items by place ID before assigning them.

**Fields to compare**

`place_id` · `question_text` · `answered` · `askDate`

**Does an empty result mean every question is answered?**

No. Google may expose limited or historical Q&A data. Check source coverage first. This tool does not post answers.

$0.50 per 1,000 unanswered questions + $0.001 per run + supplier fees. Monitoring adds $0.005 per check.

**[Open the example on Apify](https://apify.com/om_kh/google-business-profile-qa-scraper/examples/vigia-gbp-qa-monitor-quickstart)** · [Review inputs and pricing](../actors/google-business-profile-qa-scraper.md)

## Before scaling up

Check a few source links and compare the number of usable rows with the amount charged. Missing fields and incomplete results should be reviewed separately.
