# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

This is the special **GitHub Profile repo** (`alexeyserdtse/alexeyserdtse`). Because the repo name matches the owner's username, `README.md` renders at the top of the GitHub profile page. The README *is* the product — there is no application code. The owner is Alexey Serdtse, a Data Engineer; keep all content factually aligned with his real profile (role, stack, certs, location).

## Commands

No build step. Two checks gate the README, both run in CI and both runnable locally:

```bash
# Markdown lint (config: .markdownlint-cli2.jsonc)
npx markdownlint-cli2 "**/*.md"

# Link check (mirror the CI exclusions so dynamic badge services don't fail)
npx lychee --no-progress \
  --exclude 'linkedin.com' \
  --exclude 'readme-typing-svg.demolab.com' \
  --exclude 'capsule-render.vercel.app' \
  --exclude 'api.iconify.design' \
  '**/*.md'
```

CI (`.github/workflows/ci.yml`) runs markdownlint + lychee on every push/PR to `master`. The lint config disables `MD013` (line length), `MD033` (inline HTML — required, the README leans heavily on `<div align="center">`, `<img>`, and `<picture>`), and `MD041` (first-line heading — the README opens with an HTML banner).

## Architecture & moving parts

- **`README.md`** — single deliverable. Hand-authored HTML+Markdown mirroring the owner's CV site **alexeyserdtse.com** (terminal style). Order: hero → About → Stack → Impact → Experience → How I work with AI → Projects → Education → contact. Each section opens with a shell-command caption (`<sub><code>$ cat about.md</code></sub>`) above the heading, like the site. Text follows the owner's LinkedIn and site — keep them in sync, title is "Data Engineer", no phone number, never say he is job hunting. Don't reorder without asking.
- **`assets/hero-terminal.svg`** — terminal-window banner: prompt bar `alexey@lakehouse:~$`, `$ whoami` name, the LinkedIn headline (`Data Engineer | AI-Assisted Development` / `Databricks · PySpark · AWS · Airflow · Snowflake`), and on the right the site's hero diagram: a gated `build` panel (claude code: ticket › design › tests › develop › deliver, each ✓ approved) linked by a dashed deploy line to a `run` flow (airflow on mwaa: api/databases/cloud storage → bronze.listings → silver.listings → gold → s3→bi/postgres/ml/ai apps), animated with SMIL. All animated elements carry `class="flow"` and are hidden by an embedded `prefers-reduced-motion` style — keep new animation behind that class, subtle and slow (~3s cycles).
- **`assets/stack.svg`** — `SELECT context, tools FROM stack` card: brand-coloured icon tiles (paths embedded from the `simple-icons` npm package v13, no external requests) grouped by Current work / Warehouse & ELT / AI & tools, plus text lines for earlier roles and side projects. Brand colours that vanish on the dark tile are lightened (AWS → `#FF9900`, Python → `#FFD43B`, PostgreSQL, Airflow, Jira → lighter blues).
- **`assets/impact.svg`** — `SELECT figure, context FROM impact;` styled as a SQL result set.
- **`assets/career.svg`** — `git log --graph` timeline (Shufersal → UMI → NICE → Yad2/HEAD).
- **`assets/project-card-terminal.svg`** — hand-authored Featured Project card in the same terminal style. Used instead of the github-readme-stats "pin" API on purpose (that host is down) — keep project cards hand-authored and local.
- **Cache:** GitHub caches README images by URL. When an SVG changes a lot and the profile still shows the old one, rename the file (as done for `hero-terminal.svg`).
- **One theme for both GitHub modes** — assets ship dark only, as plain `<img>` tags. Don't add per-theme variants or `prefers-color-scheme` sources unless asked.
- SVG text uses font stacks (`'JetBrains Mono', SFMono-Regular, Consolas, monospace` and `'Schibsted Grotesk', 'Segoe UI', Helvetica, Arial, sans-serif`); fonts aren't embedded, so don't place elements that depend on exact text width.

## The one rule that matters: cohesive palette

Every visual element uses the CV site's palette (switched from the earlier navy theme in Dec 2026 at the owner's request). Do not introduce another theme:

- Background `#171C26`, top bar `#12161F`, border `#2F3747`, row dividers `#232A39`, connectors `#465268`
- Text `#EDF0F5` (headings), `#D6DEEB` / `#BAC2CF` (body), `#919BAC` / `#5D687B` (muted)
- Accents: prompt green `#ADDB67`, yellow `#F0C24B` (figures, gold, HEAD, primary badge), teal `#7FDBCA` (sources), blue `#82AAFF` (SQL keywords), bronze `#C8935A`, purple `#C792EA` (build/AI), orange `#F78C6C` (run)
- Cards radius 18, 1.5px `#2F3747` stroke
- Badges: shields `for-the-badge`; website badge `F0C24B` with logoColor `171C26`, others `232A39` with logoColor `EDF0F5`
- There is deliberately NO GitHub stats/streak/graph section. The owner's real work lives in private employer repos, so public counts read as low activity. (The github-readme-stats public instance is also dead.) Do not re-add stats, streak, activity-graph, or calendar cards unless the owner asks.
- Stack icons live inside `assets/stack.svg` as 56×56 dark tiles (`#1F2533`, `#2F3747` stroke, radius 12) with brand-coloured logos — the only place brand colours are allowed. Don't go back to Iconify `<img>` rows or text badges.

A change that adds any card, chip, or badge outside this palette is wrong even if it renders.

## Workflow notes

- Work happens via PRs to `master` (see squashed history `(#1)`…`(#11)`); CI must pass.
- This repo's content has been iterated against the owner's explicit preferences — prefer editing existing sections/SVG over redesigns, and confirm before swapping the visual style wholesale.
