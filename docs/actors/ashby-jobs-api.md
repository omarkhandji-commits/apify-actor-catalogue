---
title: "Ashby Jobs Scraper API - Title, Location, Department"
description: "Ashby jobs scraper API: jobs from any Ashby board, or search 2,500+ Ashby companies by keyword. Title, location, date, full description, salary, skills, apply link, seniority, remote. $1.50 per 1,000 jobs, 3 free per run. Filters before billing. No login."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# Ashby Jobs Scraper API - Title, Location, Department

Ashby jobs scraper API: jobs from any Ashby board, or search 2,500+ Ashby companies by keyword. Title, location, date, full description, salary, skills, apply link, seniority, remote. $1.50 per 1,000 jobs, 3 free per run. Filters before billing. No login.

**Run it on Apify:** [https://apify.com/om_kh/ashby-jobs-api](https://apify.com/om_kh/ashby-jobs-api) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

**How the allowance works.** With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 3 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | Ashby company handles or board links, up to 100 per run, or nothing: search all Ashby companies by keyword |
| **We do** | Read each company's official public Ashby job feed; filters run before billing |
| **You get** | One row per open job: title, location, posted date, apply link, contract type, work arrangement, city and country, salary when written, job function, seniority; department and full description |
| **It costs** | $1.50 per 1,000 jobs + $0.001 per run. A company with 35 open roles costs about **$0.05**. Up to 3 jobs per run are exempt from the result fee (at most half, rounded down). No supplier fee. The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Scrape LinkedIn, Indeed or job boards, or read pages behind a login |
| **What others don't do** | Searches 2,500+ Ashby companies by keyword in one run, with filters applied before billing, salary, skills, seniority and remote status. |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `ashbyCompanies` | array | Ashby company handles - the  in jobs.ashbyhq.com/. Default: `["ramp", "linear"]`. |
| `searchAllCompanies` | boolean | Search over 50,000 open roles at more than 2,500 companies without giving any company: set at least one keyword, title word or location. Default: `false`. |
| `includeDescription` | boolean | Add the full job description (plain text), salary, contract type, workplace type and apply link when the system publishes them, plus facts read from the text: years of experience, skills, visa sponsorship, degree. Default: `true`. |
| `descriptionFormat` | string | HTML adds description_html with the posting's own formatting. Default: `"text"`. |
| `maxJobs` | integer | Stop after this many delivered jobs. |
| `keywords` | array | Keep only jobs whose title, department, company or location contains one of these words. |
| `titleKeywords` | array | Keep only jobs whose title contains one of these words. |
| `excludeKeywords` | array | Drop jobs matching any of these words, e.g. intern, senior, sales. |
| `locations` | array | Keep only jobs whose location contains one of these, e.g. Berlin, United Kingdom. |
| `remoteOnly` | boolean | Keep only roles whose location says remote, anywhere or distributed. Default: `false`. |
| `postedAfter` | string | Keep only jobs posted on or after this date (YYYY-MM-DD). |
| `postedBefore` | string | Keep only jobs posted on or before this date (YYYY-MM-DD). |
| `excludeTitleKeywords` | array | Drop jobs whose TITLE has any of these words (e.g. senior, intern, manager), even if the description mentions them. |
| `excludeCompanies` | array | Drop jobs from these companies (part of the name is enough). |
| `excludeLocations` | array | Drop jobs whose location contains any of these words (e.g. India, Remote - EMEA). |
| `hasNoLocation` | boolean | Keep only postings that give no location at all. Default: `false`. |
| `onlyCompanies` | array | With "search all companies": keep only jobs of companies whose name contains one of these words. |
| `departments` | array | Keep only these departments or teams (e.g. Engineering, Sales). |
| `postedWithin` | string | Keep only jobs posted in this window. |
| `employmentTypes` | array | Keep only these contract types (read from the job system's own field, the title, or a clear phrase in the text). |
| `workArrangements` | array | Keep only these work arrangements. |
| `countries` | array | Keep only jobs in these countries: names or 2-letter codes (United States, US, Germany, DE...). |
| `onlyWithSalary` | boolean | Keep only jobs that publish a pay range (as numbers, with the pay period and a yearly equivalent). Default: `false`. |
| `minYearlySalary` | integer | Keep only jobs paying at least this much per year (hourly, daily and monthly pay converted to yearly). |
| `maxYearlySalary` | integer | Drop jobs whose yearly pay starts above this (hourly, daily and monthly pay converted to yearly). |
| `excludeAgencies` | boolean | Drop jobs posted by staffing or recruitment agencies for a client. Default: `false`. |
| `jobFunctions` | array | Keep only these job families, read from the title (Engineering, Sales, Data & AI...). |
| `seniorities` | array | Keep only these levels, read from the title. |
| `skills` | array | Keep only jobs asking for at least one of these skills (read from the description, or the title), e.g. Python, Salesforce, SQL. |
| `excludeSkills` | array | Drop jobs asking for any of these skills. |
| `visaSponsorship` | string | Keep only jobs whose description says this about visa or work-permit sponsorship. |
| `maxExperienceYears` | integer | Drop jobs asking for more years of experience than this (jobs that ask for none are kept). |
| `experienceLevels` | array | Keep only jobs whose description asks for this many years. |
| `descriptionKeywords` | array | Keep only jobs whose title or description contains one of these words. |
| `excludeDescriptionKeywords` | array | Drop jobs whose title or description contains any of these words, e.g. clearance, commission only. |
| `languages` | array | Keep only postings written in these languages (read from the text). |
| `onlyNewJobs` | boolean | Deliver only the jobs this same search has not delivered before (remembered in your own Apify account). Default: `false`. |
| `memoryName` | string | Give the 'only new jobs' memory a name to share it between tasks or keep it when you change the search. |
| `anthropicApiKey` | string | Adds an ai object to each job: two-sentence responsibilities and requirements, skills, keywords, categories, experience level, hours, remote location and a hiring manager when the posting names one. |
| `aiModel` | string | Anthropic model id. |
| `maxTotalChargeUsd` | number | Optional extra ceiling on what this run can bill you. |

## Example output

A row as shown in the Actor's README:

```json
{
  "source_url": "https://jobs.ashbyhq.com/ramp/b9568fb8-a47e-4738-87fb-a6d88c3a505f",
  "title": "Account Manager | Commercial",
  "company": "ramp",
  "location": "New York, NY (HQ)",
  "department": "Sales",
  "posted_at": "2025-12-10T14:44:21.253+00:00",
  "source": "ashby",
  "salary": "$160K – $230K • Offers Equity • Offers Commission • Multiple Ranges",
  "job_id": "b9568fb8-a47e-4738-87fb-a6d88c3a505f",
  "description": "ABOUT RAMP\n\nRamp is building the smart infrastructure for finance teams, embedded in the transaction flow of every dollar a business spen...",
  "employment_type": "FullTime",
  "workplace_type": "remote",
  "apply_url": "https://jobs.ashbyhq.com/ramp/b9568fb8-a47e-4738-87fb-a6d88c3a505f/application",
  "handle": "(hidden here)",
  "ats": "ashby",
  "function": "Sales",
  "seniority": "Manager",
  "is_remote": false,
  "posted_within_days": 317,
  "is_recent": false,
  "experience_years": 3,
  "skills": [
    "Salesforce",
    "NetSuite"
  ],
  "education": "Bachelor",
  "salary_min": 160000,
  "salary_max": 230000,
  "salary_currency": "USD"
}
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/ashby-jobs-api").call(run_input={
    "ashbyCompanies": [
        "ramp",
        "linear"
    ]
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~ashby-jobs-api/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"ashbyCompanies": ["ramp", "linear"]}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/ashby-jobs-api` as a tool.

Full documentation, pricing and the latest changes: [Ashby Jobs Scraper API - Title, Location, Department](https://apify.com/om_kh/ashby-jobs-api).
