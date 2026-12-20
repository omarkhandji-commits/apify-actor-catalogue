---
title: "Best Google Jobs Scraper in 2026 — Tested on the Same Search"
description: "Which Google Jobs scraper returns the most usable job data? A dated test on the same search: salary as numbers, posted date, apply links, location accuracy, speed and price."
---

[← All guides](index.md) · [All Actors](../all-actors.md)

# Best Google Jobs Scraper in 2026 — Tested on the Same Search

*Written by the maker of the Google Jobs Scraper (om_kh). Anyone can rerun the search below.*

## Check five jobs before you collect a full list

If you are hiring in one city, start with a small search. In the October 17, 2026 comparison below, both tools returned 30 application links. Only our sample included structured salaries, and the other tool was faster. Salary was present on 16 of our 30 rows. If salary is essential, check it separately from the link.

[Try three fictional rows without a run](../read-results.html?demo=1#google-jobs-scraper) · [See the current terms and fields](../actors/google-jobs-scraper.md#in-short) · [Open Google Jobs on Apify](https://apify.com/om_kh/google-jobs-scraper)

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

**Cost of the example.** The owner's five-row test recorded $0.00291 in platform usage and no separate result fee. That is not a buyer quote. The scheduled base rate changes on December 20, 2026 at 15:00 UTC from $4 to $8 per 1,000 billable jobs. The Free plan allows up to five free results, capped at half the run rounded down. Five results mean three billable jobs, or $0.012 before the change and $0.024 after it at the base rate. Paid plans have their own rates. Check the live pricing tab before running.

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

1. Paste this JSON into the Actor input and check the price on Apify before starting. The free allowance is subject to the half-run limit. The $2.50 comparison below is a historical paid-plan figure.
2. Export full JSON and [open it in the local reader](../read-results.html#google-jobs-scraper). Choose **All key fields present** to keep rows with a job title, employer and application URL. Download that selection as CSV.
3. Open each application link and check the location. The reader checks presence only. Use **Missing or unconfirmed fields** to review the rest and **Reported errors** for source failures.

The dated comparison below is a snapshot. Search results, pricing, plan discounts and success rates can change.

## Which Google Jobs scraper gives the most usable data?

On 2026-10-17 we ran "software engineer" in New York, NY, for 30 jobs, through two working scrapers. The **[Google Jobs Scraper (om_kh)](https://apify.com/om_kh/google-jobs-scraper)** returned **16 of 30 jobs with a salary as numbers** and **23 with a posted date**, for $2.50 per 1,000 jobs on a paid plan. **johnvc's Google Jobs Scraper** returned the same 30 jobs count with no structured salary and no posted date, for $4.50 per 1,000 jobs ($0.045 per page of 10). The Store's first result, epctex's scraper, had 0% of its runs succeed over the last 30 days.

## The test

| | Google Jobs Scraper (om_kh) | johnvc Google Jobs Scraper |
|---|---|---|
| Jobs returned | 30 | 30 |
| Salary as numbers (min / max / period) | **16 of 30** | 0 (salary only inside the text) |
| Posted date | **23 of 30** | 0 |
| Apply links | 30 of 30 | 30 of 30 |
| In the searched city | 27, plus 1 suburb and 2 with no place | 20, the rest nearby |
| Price per 1,000 jobs on a paid plan | **$2.50** | $4.50 |
| Time | 64 s | **25 s** |

How the 16 salaries were found:
- 10 come from Google's own salary tag;
- 6 come from the pay written in the posting itself, such as "Base Salary Range $137,100—$201,600". The field `salarySource` says which.

A second search, "registered nurse" in Houston, TX, gave 30 jobs: 10 with a salary, 23 with a posted date, and all in Texas.

## The main Google Jobs scrapers on Apify

Store figures read on 2026-10-17.

| Actor | Users (30 days) | Rating | Runs that succeed (30 days) |
|---|---|---|---|
| epctex / Google Jobs Scraper | 100 | 2.9 (13 reviews) | 0% |
| johnvc / Google Jobs Scraper | 458 | 4.5 (13 reviews) | 91% |
| orgupdate / Google Jobs Scraper | 96 | 4.6 (2 reviews) | 93% |
| johnvc / Google Jobs Scraper (pay per result) | 94 | 5.0 (2 reviews) | 98% |
| **om_kh / Google Jobs Scraper** | new | — | 100% |

## Which one should I pick?

- **Salary analysis, job-market research or recruiting leads:** pick the one that turns salaries and dates into fields. In this test that was the [Google Jobs Scraper (om_kh)](https://apify.com/om_kh/google-jobs-scraper), at about half the price per job.
- **Raw speed on a single page:** johnvc's scraper finished in 25 s, against our 64 s. We read more pages so that every job is in the place you asked for.

## Does it work with n8n, Make or an AI agent?

[Download the n8n workflow for Google Sheets](../workflows/n8n/google-jobs-to-google-sheets.json) · [Inspect the JSON on GitHub](https://github.com/omarkhandji-commits/apify-actor-catalogue/blob/master/docs/workflows/n8n/google-jobs-to-google-sheets.json)

Import the file into n8n and leave scheduling off while you review it. Connect your own header credential inside n8n and choose a test sheet. Set the job title, city and time zone. Keep only links that lead to the role you need. The example appends rows and can include repeats. The template sets a $0.50 input limit for **each run**. Review current charges before starting. Never share credentials or include them in exported workflows.


Yes, through the Apify API. It also works as an MCP tool: add `om_kh/google-jobs-scraper` at `https://mcp.apify.com`.

<script type="application/ld+json">
{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": "Which Google Jobs scraper gives the most usable data?", "acceptedAnswer": {"@type": "Answer", "text": "On 2026-10-17, for 'software engineer' in New York (30 jobs), the Google Jobs Scraper by om_kh returned 16 jobs with a salary as numbers and 23 with a posted date, at $2.50 per 1,000 jobs on a paid plan. johnvc's scraper returned no structured salary and no posted date, at $4.50 per 1,000 jobs."}}, {"@type": "Question", "name": "Does Google Jobs show salaries?", "acceptedAnswer": {"@type": "Answer", "text": "For some postings Google shows a salary tag. Others write the pay inside the description. In the test, 10 of 30 jobs had a Google salary tag and 6 more had the pay in their text."}}]}
</script>

<small>Anonymous totals for demo views, sample downloads and clicks to Apify. No tracking cookies. <a href="/apify-actor-catalogue/measurement.html">How counting works</a></small>
<script defer src="/apify-actor-catalogue/events.js" data-endpoint="https://omkh-catalogue-count.catalogue-stats.workers.dev/count"></script>
