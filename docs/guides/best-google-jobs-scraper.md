---
title: "Best Google Jobs Scraper in 2026 — Tested on the Same Search"
description: "Which Google Jobs scraper returns the most usable job data? A dated test on the same search: salary as numbers, posted date, apply links, location accuracy, speed and price."
---

[← All guides](index.md) · [All Actors](../all-actors.md)

# Best Google Jobs Scraper in 2026 — Tested on the Same Search

*Written by the maker of the Google Jobs Scraper (om_kh). Anyone can rerun the search below.*

## Which scraper should you use for salary research?

We ran the same search for **data analyst in Chicago** on December 24, 2026. Each tool was asked for 20 jobs. This is one sample. Search results can differ across runs and the postings may differ between tools.

| Tool | Jobs | Numeric pay | Full description | Multiple apply links | Time |
|---|---:|---:|---:|---:|---:|
| om_kh | 20 | **13 of 20** | 20 | 16 | 11 s |
| johnvc | 19 | 0 (9 as text) | 19 | 16 | 16 s |
| khadinakbar | 20 | 9 | 8 | 0 | 9 s |
| memo23 | 20 | 8 | 20 | 16 | 22 s |

**For a salary shortlist**, om_kh gave four more numeric ranges or amounts than khadinakbar and five more than memo23. Seven of our rows still lacked numeric pay. Keep missing values out of your salary calculations.

**For a low-cost list**, compare the base fees. For 20 delivered jobs on Apify Free, om_kh costs $0.0375 (15 billable), khadinakbar $0.062 and memo23 $0.055 including the listed start fees, before optional services. Prices checked December 30, 2026. Check the selected options and live rates before running.

[Estimate your search and copy the input](google-jobs-api.md#job-budget) · [Open Google Jobs on Apify](https://apify.com/om_kh/google-jobs-scraper) · [Download three sample rows from a separate search](../examples/google-jobs-scraper-sample.csv)

## Three real results from one public search

**Can I actually apply?** A December 20, 2026 Apify run returned five distinct results for Data Engineer in New York. Each had a company, description and application URL. Only one destination was confirmed by matching the title. That does not guarantee applications are still open. Four salaries and four posting dates were available. Three rows had both.

Below are three rows from that public search. Employer names, identifiers and tracking links are omitted. Salary values are as reported, not verified compensation.

**Data Analytics Engineer** · New York, NY<br>
$150,000 to $225,000 a year · Date not supplied<br>
Application link · Access refused

**Data Engineering** · New York, NY<br>
$60,000 to $91,500 a year · Posted 2026-12-15<br>
Application link · Page responded, vacancy unconfirmed

**Data Engineer** · New York, NY<br>
Salary not supplied · Posted 2026-12-16<br>
Application link · Matching title found

[Download these three rows as CSV](../examples/google-jobs-scraper-sample.csv) · [Check live pricing and run on Apify](https://apify.com/om_kh/google-jobs-scraper)

**Cost of the example.** Five delivered jobs on Apify Free mean two free and three billed at $0.0025 for a result fee of $0.0075. Check the live rate and set a spending cap before starting.

**Reproduce the search**

```json
{
  "queries": [
    "Data Engineer"
  ],
  "locations": [
    "New York, NY"
  ],
  "country": "us",
  "language": "en",
  "maxJobsPerSearch": 5,
  "maxTotalChargeUsd": 0.05
}
```

1. Paste this JSON into the Actor input and check the price on Apify before starting. The free allowance is subject to the half-run limit.
2. Export full JSON and [open it in the local reader](../read-results.html#google-jobs-scraper). Choose **All key fields present** to keep rows with a job title, employer and application URL. Download that selection as CSV.
3. Open each application link and check the location. The reader checks presence only. Use **Missing or unconfirmed fields** to review the rest and **Reported errors** for source failures.

The October comparison below is a snapshot. Search results, pricing, plan discounts and success rates can change.

## Earlier comparison in New York, October 2026

On 2026-10-17 we ran "software engineer" in New York, NY, for 30 jobs, through two working scrapers. The **[Google Jobs Scraper (om_kh)](https://apify.com/om_kh/google-jobs-scraper)** returned **16 of 30 jobs with a salary as numbers** and **23 with a posted date**, for $2.50 per 1,000 jobs on a paid plan. **johnvc's Google Jobs Scraper** returned the same 30 jobs count with no structured salary and no posted date, for $4.50 per 1,000 jobs ($0.045 per page of 10).

## The test

| | Google Jobs Scraper (om_kh) | johnvc Google Jobs Scraper |
|---|---|---|
| Jobs returned | 30 | 30 |
| Salary as numbers (min / max / period) | **16 of 30** | 0 (salary only inside the text) |
| Posted date | **23 of 30** | 0 |
| Apply links | 30 of 30 | 30 of 30 |
| In the searched city | 27, plus 1 suburb and 2 with no place | 20, the rest nearby |
| Historical October price per 1,000 jobs on a paid plan | **$2.50** | $4.50 |
| Time | 64 s | **25 s** |

How the 16 salaries were found:
- 10 come from Google's own salary tag;
- 6 come from the pay written in the posting itself, such as "Base Salary Range $137,100—$201,600". The field `salarySource` says which.

A second search, "registered nurse" in Houston, TX, gave 30 jobs: 10 with a salary, 23 with a posted date, and all in Texas.

## Does it work with n8n, Make or an AI agent?

[Download the n8n workflow for Google Sheets](../workflows/n8n/google-jobs-to-google-sheets.json) · [Inspect the JSON on GitHub](https://github.com/omarkhandji-commits/apify-actor-catalogue/blob/master/docs/workflows/n8n/google-jobs-to-google-sheets.json)

Import the file into n8n and leave scheduling off while you review it. Connect your own header credential inside n8n and choose a test sheet. Set the job title, city and time zone. Keep only links that lead to the role you need. The example appends rows and can include repeats. The template sets a $0.50 input limit for **each run**. Review current charges before starting. Never share credentials or include them in exported workflows.


Yes, through the Apify API. It also works as an MCP tool: add `om_kh/google-jobs-scraper` at `https://mcp.apify.com`.

<script type="application/ld+json">
{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": "Which Google Jobs scraper gives the most usable data?", "acceptedAnswer": {"@type": "Answer", "text": "On 2026-10-17, for 'software engineer' in New York (30 jobs), the Google Jobs Scraper by om_kh returned 16 jobs with a salary as numbers and 23 with a posted date, at $2.50 per 1,000 jobs on a paid plan. johnvc's scraper returned no structured salary and no posted date, at $4.50 per 1,000 jobs."}}, {"@type": "Question", "name": "Does Google Jobs show salaries?", "acceptedAnswer": {"@type": "Answer", "text": "For some postings Google shows a salary tag. Others write the pay inside the description. In the test, 10 of 30 jobs had a Google salary tag and 6 more had the pay in their text."}}]}
</script>

<small>Anonymous totals for demo views, sample downloads and clicks to Apify. No tracking cookies. <a href="/apify-actor-catalogue/measurement.html">How counting works</a></small>
<script defer src="/apify-actor-catalogue/events.js" data-endpoint="https://omkh-catalogue-count.catalogue-stats.workers.dev/count"></script>
