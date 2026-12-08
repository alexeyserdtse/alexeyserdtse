<div align="center">

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/hero-dark-mobile.svg">
  <source media="(max-width: 600px)" srcset="./assets/hero-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
  <img src="./assets/hero-light.svg" alt="Alexey Serdtse — Data Engineer | AI-Assisted Development | Databricks · PySpark · AWS · Airflow · Snowflake">
</picture>

<br/>

<a href="https://alexeyserdtse.com"><img src="https://img.shields.io/badge/alexeyserdtse.com-F0C24B?style=for-the-badge&logo=gnometerminal&logoColor=171C26" alt="Website"/></a>
<a href="https://www.linkedin.com/in/alexey-serdtse/"><img src="https://img.shields.io/badge/LinkedIn-232A39?style=for-the-badge&logo=linkedin&logoColor=EDF0F5" alt="LinkedIn"/></a>
<a href="mailto:alexeyserdtse90@gmail.com"><img src="https://img.shields.io/badge/Email-232A39?style=for-the-badge&logo=gmail&logoColor=EDF0F5" alt="Email"/></a>

</div>

<sub><code>$ cat about.md</code></sub>

## About

Data Engineer, 7 years in data. I build batch lakehouse pipelines with **PySpark** on **Databricks**, **Delta Lake** and **Unity Catalog** on **AWS**. Before that I ran a **Snowflake** + **dbt** + **Fivetran** platform at enterprise scale.

- **Now (Yad2)** — I own dozens of production PySpark pipelines: APIs, PostgreSQL and public government data → bronze / silver / gold, **SCD Type 2** history and **MERGE**-based incremental loads, run as Databricks jobs and scheduled by **Airflow on MWAA**.
- **Before (NICE)** — I administered a **130 TB Snowflake** account with 300–400 users (RBAC, warehouses, data shares) and was the technical owner of my department's **on-prem → cloud** migration.
- **How I build** — reusable, config-driven Python classes, every change through code review, and a gated **Claude Code** workflow: agents plan, write and test, but nothing moves forward without my sign-off.
- **Background** — I started as an analyst and BI developer (Teradata, SQL Server, SSIS), so I design tables for the people who query them.
- **Off-hours** — hockey, and the analytics behind the game.

<sub><code>$ SELECT context, tools FROM stack ORDER BY recency;</code></sub>

## Stack

<div align="center">
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/stack-dark-mobile.svg">
  <source media="(max-width: 600px)" srcset="./assets/stack-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/stack-dark.svg">
  <img src="./assets/stack-light.svg" alt="Current work at Yad2: PySpark, Databricks, Python, PostgreSQL, Airflow, AWS, Delta Lake, Unity Catalog · Warehouse and ELT at NICE: Snowflake, dbt, Fivetran, Oracle, SSIS · AI and tools: Claude Code, Git, Jira">
</picture>
</div>

<sub><code>$ SELECT figure, context FROM impact;</code></sub>

## Impact

<div align="center">
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/impact-dark-mobile.svg">
  <source media="(max-width: 600px)" srcset="./assets/impact-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/impact-dark.svg">
  <img src="./assets/impact-light.svg" alt="130 TB of active data in the Snowflake environment I administered · 300–400 users on that account · dbt runtime cut from 30+ to 6 minutes · hundreds of data processes audited for the move to the cloud">
</picture>
</div>

<sub><code>$ git log --oneline experience/</code></sub>

## Experience

<div align="center">
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/career-dark-mobile.svg">
  <source media="(max-width: 600px)" srcset="./assets/career-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/career-dark.svg">
  <img src="./assets/career-light.svg" alt="2019 Data Analyst at Shufersal → 2021 BI/ETL Developer at UMI → 2022 Data Engineer at NICE → 2026 Data Engineer at Yad2">
</picture>
</div>

### Data Engineer | Yad2 via Outstaff

<sub>NAYA Technologies (part of EPAM Systems, Inc.) · Feb 2026 – present · Petah Tikva, Israel · Hybrid</sub>

Data Engineer on a team of five engineers and a tech lead building the lakehouse behind Yad2, Israel's largest classifieds marketplace.

- **AI-assisted development** — built my own Claude Code workflow where agents help plan, write and test pipeline code, with review checkpoints that need my approval; scoped access, Git rules and least-privilege connections as guardrails. All changes still go through the team's code review.
- **Pipelines & lakehouse** — dozens of production batch pipelines in **PySpark on Databricks** across raw, standard and model layers (bronze/silver/gold) on **Delta Lake** and **Unity Catalog**.
- Ingest from APIs, PostgreSQL and public government datasets; deliver modeled data to **S3** for BI and back to **PostgreSQL**.
- Implemented **SCD Type 2** history and **MERGE**-based loads; orchestrate with **Airflow on Amazon MWAA** and configure Databricks job compute.
- **Entity resolution** — matched several thousand company names from Yad2 and external platforms to a single business key: exact match → normalization (regex, legal suffixes) → **Databricks AI functions**, built as config-driven Python classes.

### Data Engineer | NICE Ltd via Outstaff

<sub>NAYA Technologies (part of EPAM Systems, Inc.) · Sep 2022 – Feb 2026 · Ra'anana, Israel</sub>

Data Engineer on a team of six responsible for the back end of NICE's data warehouse — from the legacy stack through the move to Snowflake, dbt, Airflow and Fivetran.

- **Snowflake administration** — ~**130 TB** of active data and **300–400 users**: roles, access, warehouses, production deployments and data shares, including NICE subsidiaries; built a version-controlled admin workspace for the admin team.
- **On-prem → cloud migration** — my 40+ person department's point of contact and technical owner; audited **hundreds** of data processes, validated correctness and performance through the POC, a 24-hour cutover and post-migration tuning, working with DBAs, network teams and vendors.
- **Pipelines & dbt** — dozens of pipelines from APIs, SharePoint, Oracle, GitHub and Greenhouse; reworked a slow **dbt** project from **30+ to 6 minutes**; reusable Python classes and Airflow patterns adopted by the team; managed **Fivetran** connectors; mentored new engineers.

<details>
<summary><b>Earlier roles</b> — BI/ETL Developer | UMI via Datacube · Data Analyst | Shufersal via BILeader · Analyst | Civil Service Commission</summary>

<br/>

**BI/ETL Developer | UMI via Datacube** — Datacube · Nov 2021 – Aug 2022 · Lod, Israel

- Built **SSIS** and **SQL Server** ETL pipelines processing millions of rows from ERP systems, flat files and APIs; rewrote legacy jobs for speed and accuracy.
- Reconstructed undocumented business logic from the old DWH while building the new one; **SAP BusinessObjects** reports for VPs and department heads.

**Data Analyst | Shufersal via BILeader** — BILeader · Sep 2019 – Oct 2021 · Rishon LeZion, Israel

- **SQL on Teradata** for analytical reports and data validation; dashboards in **MicroStrategy** and **Power BI**.
- **Python** (pandas, NumPy) for ETL, data processing and heavy calculations.

**Analyst | Civil Service Commission** — Oct 2017 – Aug 2018 · Jerusalem, Israel

</details>

<sub><code>$ claude --workflow gated</code></sub>

## How I work with AI

I work with AI agents the way I'd work with a junior engineer: they do the legwork, I own the decisions. Each stage ends at an approval gate, and the next one starts only after I sign off.

```text
ticket   → scope and acceptance criteria
facts    → read the code, schemas and data the change touches; unclear points become open questions, not guesses
design   → approach, affected tables and columns
tests    → written before the code
develop  → PySpark implementation
qa       → verify results against the acceptance criteria
deliver  → branch + PR → the team's regular code review
```

Guardrails: scoped access, Git rules and least-privilege connections to the engineering and data systems the agents use.

<sub><code>$ ls ~/projects</code></sub>

## Projects

<div align="center">
  <a href="https://github.com/alexeyserdtse/hm_retail_analytics">
    <picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/project-dark-mobile.svg">
  <source media="(max-width: 600px)" srcset="./assets/project-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/project-dark.svg">
  <img src="./assets/project-light.svg" alt="hm_retail_analytics — a dbt + DuckDB dimensional warehouse over 31.8M H&M transactions, modeled as a Kimball star with SCD2 price history and orchestrated by Airflow">
</picture>
  </a>
</div>

**[hm_retail_analytics](https://github.com/alexeyserdtse/hm_retail_analytics)** — dbt + DuckDB dimensional warehouse over 31.8M H&M transactions: Kimball star schema, SCD2 price history, Airflow orchestration, SQLFluff linting.

Side projects (repos not public yet), built to work with tools my day job doesn't use:

- **Earthquake & weather lakehouse** — medallion lakehouse on USGS and NWS APIs with SCD2, Great Expectations checks, H3 hex binning and backfill DAGs · `Airflow` `Spark` `Iceberg` `MinIO` `Docker Compose`
- **Transport & flights medallion** — bronze/silver/gold for OpenSky, BTS, UK CAA and OurAirports data · `Databricks` `Delta Lake` `Unity Catalog` `Prefect`
- **Config-driven pipeline** — Asset Bundles, a reusable Python wheel, dataset-driven scheduling and config-based onboarding · `Airflow` `Databricks` `Python wheel`

<sub><code>$ cat education.txt</code></sub>

## Education

- **Master's in Information Science** — Bar-Ilan University
- **BA in Economics** — Western Galilee College
- **Cloud & Big Data Engineer program** — NAYA College · **BI Developer program** — Technion
- **Associate Data Engineer** — DataCamp
- Languages: Russian and Hebrew (native), English (advanced)

<sub><code>$ mail alexey</code></sub>

<div align="center">

### Let's talk data

<a href="https://alexeyserdtse.com"><img src="https://img.shields.io/badge/alexeyserdtse.com-F0C24B?style=for-the-badge&logo=gnometerminal&logoColor=171C26" alt="Website"/></a>
<a href="https://www.linkedin.com/in/alexey-serdtse/"><img src="https://img.shields.io/badge/LinkedIn-232A39?style=for-the-badge&logo=linkedin&logoColor=EDF0F5" alt="LinkedIn"/></a>
<a href="mailto:alexeyserdtse90@gmail.com"><img src="https://img.shields.io/badge/Email-232A39?style=for-the-badge&logo=gmail&logoColor=EDF0F5" alt="Email"/></a>

<sub><code>EOF</code></sub>

</div>
