---
title: "ATS Jobs API - 122 ATS: Greenhouse, Lever, Workday Jobs"
description: "Search 1.4 million+ open jobs from 35,000+ company career sites by job title and city, newest first. Or give a company domain: 122 ATS (Greenhouse, Lever, Ashby, Workday...). Salary, remote, contract type, city, skills and apply link when published. $1.50 per 1,000 jobs + $0.001/run."
---

[← All Actors](index.md) · [Catalogue home](../index.md)

# ATS Jobs API - 122 ATS: Greenhouse, Lever, Workday Jobs

Search 1.4 million+ open jobs from 35,000+ company career sites by job title and city, newest first. Or give a company domain: 122 ATS (Greenhouse, Lever, Ashby, Workday...). Salary, remote, contract type, city, skills and apply link when published. $1.50 per 1,000 jobs + $0.001/run.

**Run it on Apify:** [https://apify.com/om_kh/ats-jobs-api](https://apify.com/om_kh/ats-jobs-api) — browser, API, schedules, n8n / Make / Zapier, or an AI agent through MCP.

## How the allowance works

With 3 eligible results, 1 is exempt from this Actor's result fee and 2 are billed. The allowance is capped at 3 per run and at half the eligible results, rounded down. Start, monitoring and supplier fees still apply where listed.

## In short

| | |
|---|---|
| **You give** | A job title and/or a city (`data engineer`, `Berlin`) to search all companies, or company websites (`stripe.com`) or job board links |
| **We do** | Search our index of 1.4 million+ open jobs, or find which hiring system runs the company's careers page (122 systems) and read its public feed |
| **You get** | One row per open job: title, company, location, department, posted date, salary when published, apply link, full description, plus facts read from the text (skills, years of experience, remote or office, visa) |
| **It costs** | $1.50 per 1,000 jobs (down to $0.90 on larger Apify plans), + $0.001 per run. A company with 35 open roles costs about **$0.05**. Up to 3 jobs per run are exempt from the result fee (at most half, rounded down); a run that finds nothing costs $0.001. The "from $X" price at the top of the Store page is the largest paid plan's price; the prices written here are the base prices. |
| **It does not** | Scrape LinkedIn, Indeed or job boards, or read pages behind a login. For a Workday company you name, it stops at 200 roles |
| **What others don't do** | Covers 122 hiring systems with no need to know which one a company uses, shows when each job was first and last seen, and can search all companies by keyword |

## Input fields

| Field | Type | What it does |
|---|---|---|
| `keywords` | array | For example: data engineer, nurse, account manager. Default: `["data engineer"]`. |
| `locations` | array | For example: Berlin, New York, United Kingdom. |
| `remoteOnly` | boolean | Keep only roles whose location says remote, anywhere or distributed. Default: `false`. |
| `postedWithin` | string | Keep only jobs posted in this window. |
| `maxJobs` | integer | The newest jobs first. Default: `50`. |
| `companyDomains` | array | Company websites (stripe.com) or job board links (https://boards.greenhouse.io/stripe, a Workday careers URL). |
| `searchAllCompanies` | boolean | Only useful when you give companies above: also search all the other companies. Default: `false`. |
| `excludeKeywords` | array | Drop jobs matching any of these words, e.g. intern, senior, sales. |
| `countries` | array | Keep only jobs in these countries: names or 2-letter codes (United States, US, Germany, DE...). |
| `workArrangements` | array | Keep only these work arrangements. |
| `employmentTypes` | array | Keep only these contract types (read from the job system's own field, the title, or a clear phrase in the text). |
| `seniorities` | array | Keep only these levels, read from the title. |
| `jobFunctions` | array | Keep only these job families, read from the title (Engineering, Sales, Data & AI...). |
| `skills` | array | Keep only jobs asking for at least one of these skills (read from the description, or the title), e.g. Python, Salesforce, SQL. |
| `onlyWithSalary` | boolean | Keep only jobs that publish a pay range (as numbers, with the pay period and a yearly equivalent). Default: `false`. |
| `minYearlySalary` | integer | Keep only jobs paying at least this much per year (hourly, daily and monthly pay converted to yearly). |
| `visaSponsorship` | string | Keep only jobs whose description says this about visa or work-permit sponsorship. |
| `maxExperienceYears` | integer | Drop jobs asking for more years of experience than this (jobs that ask for none are kept). |
| `industries` | array | Keep only companies whose industry contains one of these words (software, retail, insurance, financial...). |
| `companySizes` | array | Keep only companies of these sizes (employees). |
| `excludeCompanies` | array | Drop jobs from these companies (part of the name is enough). |
| `excludeAgencies` | boolean | Drop jobs posted by staffing or recruitment agencies for a client. Default: `false`. |
| `includeDescription` | boolean | Full text of the job, plus the facts read from it: skills, years of experience, visa, degree, salary. Default: `true`. |
| `onlyNewJobs` | boolean | For daily runs. Default: `false`. |
| `maxTotalChargeUsd` | number | Hard maximum amount that this run may charge. |

More options work from the API and the JSON tab (excluded title words, departments, posting language, one field per hiring system...): see the [full guide](https://apify.com/om_kh/ats-jobs-api).

## Example output

A row as shown in the Actor's README:

```json
{
  "title": "Software Engineer, International",
  "company": "ramp",
  "location": "New York, NY (HQ)",
  "department": "Engineering",
  "posted_at": "2026-12-10T00:28:12.042+00:00",
  "apply_url": "https://jobs.ashbyhq.com/ramp/be75224c-854c-4a55-9da5-62ca2dcc09df/application",
  "source_url": "https://jobs.ashbyhq.com/ramp/be75224c-854c-4a55-9da5-62ca2dcc09df",
  "source": "ashby",
  "salary_text": "USD 204,000-280,000 per year",
  "salary_yearly_min": 204000,
  "salary_yearly_max": 280000,
  "employment_type": "FULL_TIME",
  "work_arrangement": "REMOTE",
  "city": "New York",
  "region": "New York",
  "country": "US",
  "function": "Engineering",
  "seniority": "Mid",
  "experience_years": 4,
  "skills": ["Rails"],
  "benefits": ["Health insurance", "Dental insurance", "Vision insurance", "Retirement plan", "Paid time off", "Parental leave", "Wellness", "Relocation"],
  "company_website": "ramp.com",
  "company_industry": ["fintech"],
  "company_founded": 2019,
  "company_open_jobs": 176,
  "description": "ABOUT RAMP\n\nRamp is building the smart infrastructure for finance teams..."
}
```

## Run it from Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("om_kh/ats-jobs-api").call(run_input={
    "keywords": [
        "data engineer"
    ],
    "maxJobs": 50
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

## Run it with cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/om_kh~ats-jobs-api/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["data engineer"], "maxJobs": 50}'
```

## Use it from an AI agent (MCP)

Connect Claude, Cursor or any MCP client to `https://mcp.apify.com` and add `om_kh/ats-jobs-api` as a tool.

Full documentation, pricing and the latest changes: [ATS Jobs API - 122 ATS: Greenhouse, Lever, Workday Jobs](https://apify.com/om_kh/ats-jobs-api).

## Nothing found

A search, page or account that does not exist, or that nothing matches, is not delivered as a result and not charged as one.
