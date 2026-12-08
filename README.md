<div align="center">

<img src="./assets/hero-terminal.svg" alt="Alexey Serdtse — Data Engineer | AI-Assisted Development | Databricks · PySpark · AWS · Airflow · Snowflake" width="100%"/>

<br/>

<a href="https://alexeyserdtse.com"><img src="https://img.shields.io/badge/alexeyserdtse.com-F0C24B?style=for-the-badge&logo=gnometerminal&logoColor=171C26" alt="Website"/></a>
<a href="https://www.linkedin.com/in/alexey-serdtse/"><img src="https://img.shields.io/badge/LinkedIn-232A39?style=for-the-badge&logo=linkedin&logoColor=EDF0F5" alt="LinkedIn"/></a>
<a href="mailto:alexeyserdtse90@gmail.com"><img src="https://img.shields.io/badge/Email-232A39?style=for-the-badge&logo=gmail&logoColor=EDF0F5" alt="Email"/></a>

</div>

<sub><code>$ cat about.md</code></sub>

## About

I'm a **Data Engineer** with 7 years in data, building production pipelines on **Databricks**, **PySpark** and **Delta Lake** on **AWS**. I started in data analysis and BI development, moved into ETL engineering, and have worked on both legacy on-prem systems and cloud platforms such as **Snowflake**.

- 🛠️ Today at **Yad2** (via NAYA Technologies, part of EPAM) I build and own dozens of PySpark pipelines across bronze, silver and gold — **SCD Type 2**, **MERGE**-based loads, API and PostgreSQL ingestion, orchestrated by **Airflow on MWAA**.
- ❄️ Before that, 3.5 years at **NICE**: ran a **130 TB Snowflake** environment and was my department's technical owner in an **on-prem → cloud migration**.
- 🤖 I use **Claude Code** in a gated workflow: agents plan, write and test, and nothing moves on without my sign-off.
- 📊 Having worked as an analyst and a BI developer, I know what the people downstream need from a pipeline.
- 🏒 Outside work: hockey, and the analytics behind the game.

<sub><code>$ SELECT context, tools FROM stack ORDER BY recency;</code></sub>

## Stack

<div align="center">

<img width="44" height="44" src="https://api.iconify.design/simple-icons/apachespark.svg?color=%2382AAFF" alt="PySpark"/>&emsp;
<img width="44" height="44" src="https://api.iconify.design/simple-icons/databricks.svg?color=%2382AAFF" alt="Databricks"/>&emsp;
<img width="44" height="44" src="https://api.iconify.design/simple-icons/python.svg?color=%2382AAFF" alt="Python"/>&emsp;
<img width="44" height="44" src="https://api.iconify.design/simple-icons/postgresql.svg?color=%2382AAFF" alt="SQL / PostgreSQL"/>&emsp;
<img width="44" height="44" src="https://api.iconify.design/simple-icons/apacheairflow.svg?color=%2382AAFF" alt="Apache Airflow"/>&emsp;
<img width="44" height="44" src="https://api.iconify.design/simple-icons/amazonwebservices.svg?color=%2382AAFF" alt="AWS"/>&emsp;
<img width="44" height="44" src="https://api.iconify.design/simple-icons/snowflake.svg?color=%2382AAFF" alt="Snowflake"/>&emsp;
<img width="44" height="44" src="https://api.iconify.design/simple-icons/dbt.svg?color=%2382AAFF" alt="dbt"/>&emsp;
<img width="44" height="44" src="https://api.iconify.design/simple-icons/git.svg?color=%2382AAFF" alt="Git"/>&emsp;
<img width="44" height="44" src="https://api.iconify.design/simple-icons/claude.svg?color=%2382AAFF" alt="Claude Code"/>

</div>

```text
context            tools
─────────────────  ──────────────────────────────────────────────────────────────
Current work       PySpark · Databricks · Delta Lake · Unity Catalog · Python · SQL
  (Yad2, daily)    Airflow (Amazon MWAA) · AWS (S3, Glue, Secrets Manager) · PostgreSQL
Warehouse & ELT    Snowflake · dbt · Fivetran · Oracle · SSIS
  (NICE, 3.5 yrs)
AI tooling         Claude Code
Earlier roles      SQL Server (T-SQL) · Teradata · SAP BusinessObjects · MicroStrategy · Power BI
Personal projects  Docker · Apache Iceberg · Great Expectations · Databricks Asset Bundles
Tools              Git · Jira
(6 rows)
```

<sub><code>$ SELECT figure, context FROM impact;</code></sub>

## Impact

<img src="./assets/impact.svg" alt="130 TB of active data in the Snowflake environment I administered · 300–400 users on that account · dbt runtime cut from 30+ to 6 minutes · hundreds of data processes audited for the move to the cloud" width="100%"/>

<sub><code>$ git log --oneline experience/</code></sub>

## Experience

<img src="./assets/career.svg" alt="2019 Data Analyst at Shufersal → 2021 BI/ETL Developer at UMI → 2022 Data Engineer at NICE → 2026 Data Engineer at Yad2" width="100%"/>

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

I work with AI agents the way I'd work with a junior engineer: scoped access, tests first, and my sign-off before anything ships.

```text
ticket → facts → design → tests → develop → qa → deliver

# every → is an approval gate: the next stage starts only after I sign off
```

<sub><code>$ ls ~/projects</code></sub>

## Projects

<div align="center">
  <a href="https://github.com/alexeyserdtse/hm_retail_analytics">
    <img src="./assets/project-card-terminal.svg" alt="hm_retail_analytics — a dbt + DuckDB dimensional warehouse over 31.8M H&M transactions, modeled as a Kimball star with SCD2 price history and orchestrated by Airflow" width="90%"/>
  </a>
</div>

Also built on my own time, to work with tools my day job doesn't use yet:

- **Earthquake & weather lakehouse** — medallion lakehouse on USGS and NWS APIs with SCD2, Great Expectations checks, H3 hex binning and backfill DAGs · `Airflow` `Spark` `Iceberg` `MinIO` `Docker Compose`
- **Transport & flights medallion** — bronze/silver/gold for OpenSky, BTS, UK CAA and OurAirports data · `Databricks` `Delta Lake` `Unity Catalog` `Prefect`
- **Config-driven pipeline** — Asset Bundles, a reusable Python wheel, dataset-driven scheduling and config-based onboarding · `Airflow` `Databricks` `Python wheel`

<sub><code>$ cat education.txt</code></sub>

## Education

- **Master's in Information Science** — Bar-Ilan University
- **BA in Economics** — Western Galilee College
- **Cloud & Big Data Engineer program** — NAYA College · **BI Developer program** — Technion
- **Associate Data Engineer** — DataCamp
- 🌐 Russian and Hebrew native, English advanced

<sub><code>$ mail alexey</code></sub>

<div align="center">

### Let's talk data

<a href="https://alexeyserdtse.com"><img src="https://img.shields.io/badge/alexeyserdtse.com-F0C24B?style=for-the-badge&logo=gnometerminal&logoColor=171C26" alt="Website"/></a>
<a href="https://www.linkedin.com/in/alexey-serdtse/"><img src="https://img.shields.io/badge/LinkedIn-232A39?style=for-the-badge&logo=linkedin&logoColor=EDF0F5" alt="LinkedIn"/></a>
<a href="mailto:alexeyserdtse90@gmail.com"><img src="https://img.shields.io/badge/Email-232A39?style=for-the-badge&logo=gmail&logoColor=EDF0F5" alt="Email"/></a>

<sub><code>EOF</code></sub>

</div>
