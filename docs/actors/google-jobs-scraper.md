---
title: "Google Jobs API - Salary, Apply Links, Job Postings"
description: "Google Jobs API: scrape Google Jobs for any keyword and city, or paste a Google Jobs link: salary as numbers and yearly pay, remote/hybrid/on-site, contract type, city and country, benefits, posted date, description and every apply link. Only-new-jobs mode. $2.50/1K jobs."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Google Jobs API - Salary, Apply Links, Job Postings

Google Jobs API: scrape Google Jobs for any keyword and city, or paste a Google Jobs link: salary as numbers and yearly pay, remote/hybrid/on-site, contract type, city and country, benefits, posted date, description and every apply link. Only-new-jobs mode. $2.50/1K jobs.

**Run it on Apify:** [https://apify.com/om_kh/google-jobs-scraper](https://apify.com/om_kh/google-jobs-scraper) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## In short

| | |
|---|---|
| **You give** | A job title or keyword and a city, for example `software engineer` in `New York, NY` |
| **We do** | Search Google Jobs, which gathers LinkedIn, Indeed, Glassdoor, ZipRecruiter and company sites, and open every posting |
| **You get** | One row per job: title, company, location, posted date, job type, salary split into min / max / period when published, currency included, company logo, description and every "Apply on" link. In our test: salary as numbers on 16 of 30 jobs, posted date on 23 of 30 |
| **It costs** | $2.50 per 1,000 jobs on the free plan; paid plans $2.125 to $1.375, no start fee. Free plan: up to 5 free, capped at half the delivered jobs rounded down. A search Google cannot answer costs nothing. The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Return more than a few hundred jobs per search (split by city for more), work in every country (see the country list under Tips and limits), or invent a salary the employer did not publish |
| **What others don't do** | In our test of 24 December 2026 (20 jobs, 4 scrapers), it gave a salary as numbers on 13 jobs; the three others gave 0, 8 and 9. Hourly and yearly pay are put on the same yearly scale. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `queries` | array | Job titles or keywords: 'data analyst', 'registered nurse', 'python developer remote' (up to 50 with locations). Default: `["data analyst"]`. |
| `startUrls` | array | Paste Google or Google Jobs search links (the address bar after searching 'nurse jobs Chicago' on Google). |
| `locations` | array | Cities, states or countries: 'Chicago', 'Texas', 'London'. Leave empty to search the whole country. Default: `["Chicago"]`. |
| `radiusKm` | integer | Asks Google to search within this distance of each location, 1 to 300 km. |
| `strictLocation` | boolean | Google sometimes adds jobs from other places. Default: `true`. |
| `maxJobsPerSearch` | integer | 1 to 140. Default: `50`. |
| `maxItems` | integer | Stops the run after this many jobs, all searches together. |
| `postedWithin` | string | Only recent postings. Default: `"any"`. |
| `postedWithinHours` | integer | Finer than the list above: 12, 24, 48.. |
| `scheduleType` | string | Keep only this job type. Default: `"any"`. |
| `jobTypes` | array | Keep jobs of any of these types. |
| `onlyWithSalary` | boolean | Keep only postings that show a salary. Default: `false`. |
| `minSalary` | integer | Keep only jobs that pay at least this much a year. |
| `maxSalary` | integer | Drop jobs whose lowest pay is above this yearly amount. |
| `maxExperienceYears` | integer | Drop jobs that ask for more years than this. |
| `workArrangements` | array | Keep only these work arrangements. |
| `countries` | array | Keep only jobs in these countries: names or 2-letter codes (United States, US, Germany, DE...). |
| `includeKeywords` | array | Keep only jobs whose title, company, location or description has at least one of these words. |
| `excludeKeywords` | array | Drop jobs whose title, company, location or description has any of these words. |
| `excludeTitleKeywords` | array | Drop jobs whose TITLE has any of these words (e.g. senior, intern, manager), even if the description mentions them. |
| `includeCompanies` | array | Keep only jobs from these companies (part of the name is enough). |
| `excludeCompanies` | array | Drop jobs from these companies (part of the name is enough). |
| `excludeAgencies` | boolean | Drop jobs posted by staffing or recruitment agencies for a client. Default: `false`. |
| `onlyNewJobs` | boolean | Deliver only the jobs this same search has not delivered before (remembered in your own Apify account). Same title, company and location = same job. Default: `false`. |
| `memoryName` | string | Give the 'only new jobs' memory a name to share it between tasks or keep it when you change the search. |
| `includeDescription` | boolean | Turn off for lighter rows. Default: `true`. |
| `descriptionMaxLength` | integer | Cuts long descriptions, for example to send them to an AI. |
| `removeEmptyFields` | boolean | Leave out the fields that have no value in a row. Default: `false`. |
| `country` | string | Two-letter country code of the Google Jobs market: us, gb, ca, au, in, de, fr... Default: `"us"`. |
| `language` | string | Interface language, e.g. en. Default: `"en"`. |
| `googleDomain` | string | Which Google site to search: google.com, google.co.uk, google.ca, google.de, google.fr, google.com.au.. Default: `"google.com"`. |
| `maxTotalChargeUsd` | number | Optional hard cost cap for this run. |

## Example output

A row as shown in the Actor's README:

```json
{
  "status": "ok",
  "title": "Data Business Systems Analyst",
  "companyName": "Kemper",
  "jobId": "O7fIRI6fLFuHPOR7AAAAAA==",
  "jobKey": "8e2da0c007b0ff78",
  "applyLinks": [
    {
      "source": "builtinchicago.org",
      "url": "https://www.builtinchicago.org/job/data-business-systems-analyst/11781085"
    },
    {
      "source": "indeed.com",
      "url": "https://www.indeed.com/viewjob?jk=4ce799da94c0f717"
    }
  ],
  "location": "Chicago, IL",
  "via": "Built In Chicago",
  "postedAgo": "4 days ago",
  "postedAt": "2026-10-19",
  "scheduleType": "Full-time",
  "salary": "89K–148K a year",
  "salaryMin": 89000,
  "salaryMax": 148000,
  "salaryPeriod": "year",
  "salarySource": "google",
  "isRemote": false,
  "benefits": [
    "Paid time off",
    "Dental insurance"
  ],
  "extensions": [
    "4 days ago",
    "89K–148K a year"
  ],
  "qualifications": [
    "The ideal candidate possesses strong expertise in data analysis, data warehousing, systems analysis, business process validation, testing...",
    "Bachelor's degree in Information Systems, Computer Science, Data Analytics, Business Analytics, or a related field; equivalent work exper..."
  ],
  "responsibilities": [
    "Kemper is seeking a highly analytical and detail-oriented Senior Data Business Systems Analyst to provide independent validation and qual...",
    "This role is responsible for ensuring the accuracy, completeness, reliability, and regulatory compliance of critical business data and en..."
  ],
  "benefitsHighlights": [
    "The range for this position is $89,000 to $148,100",
    "When determining candidate offers, we consider experience, skills, education, certifications, and geographic location among other factors..."
  ...
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/google-jobs-scraper").call(run_input={
    "queries": [
        "data analyst"
    ],
    "locations": [
        "Chicago"
    ],
    "maxJobsPerSearch": 20
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~google-jobs-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"queries": ["data analyst"], "locations": ["Chicago"], "maxJobsPerSearch": 20}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/google-jobs-scraper` as a tool.

Full documentation, pricing and the latest changes: [Google Jobs API - Salary, Apply Links, Job Postings](https://apify.com/om_kh/google-jobs-scraper).
