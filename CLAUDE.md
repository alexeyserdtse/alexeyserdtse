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

CI (`.github/workflows/ci.yml`) runs markdownlint + lychee on every push/PR to `master`. The lint config disables `MD013` (line length), `MD033` (inline HTML — required, the README leans heavily on `<div align="center">`, `<picture>` and `<img>`), and `MD041` (first-line heading — the README opens with an HTML banner).

## Architecture & moving parts

- **`README.md`** — single deliverable. Hand-authored HTML+Markdown mirroring the owner's CV site **alexeyserdtse.com** (terminal style). Order: hero → About → Stack → Impact → Experience → How I work with AI → Projects → Education → contact. Each section opens with a shell-command caption (`<code>$ cat about.md</code>` — no `<sub>`, it rendered at ~9 px) above the heading, like the site. Text follows the owner's LinkedIn and site — keep them in sync, title is "Data Engineer", no phone number, never say he is job hunting. Don't reorder without asking.
- **`assets/*.svg` are generated — never hand-edit them.** `tools/build_assets.py` writes, per image, `<name>-dark.svg` and `<name>-light.svg` (desktop: 830 px canvas, shown at the README column width so cards line up with the text) and one `<name>-mobile.svg` (480 px stacked layout that contains both themes and picks one with its own internal `prefers-color-scheme` — see `adaptive()`). Names: `hero`, `stack`, `impact`, `career`, `project`. Change content or layout in the script, run `python3 tools/build_assets.py`, commit the outputs. Icon paths come from `tools/icons.json` (simple-icons v13, CC0), so no image makes external requests.
- **README embeds each image as a `<picture>`** in exactly this order: `<source media="(max-width: 600px)">` → mobile, `<source media="(prefers-color-scheme: dark)">` → desktop dark, `<img>` → desktop light (with the `alt` text and `width="100%"`), wrapped in `<div align="center">`. The desktop layouts are compact on purpose (banner ~290 px tall), so full width doesn't feel oversized. **Never combine width and colour scheme in one `media`**: for users with an explicit GitHub theme, GitHub rewrites any source whose media mentions `prefers-color-scheme` to `all` / `not all`, so `(max-width: 600px) and (prefers-color-scheme: dark)` became `all` and served the phone banner on desktop (Dec 2026 bug).
- **Images:** `hero` (terminal banner: `$ whoami` name, LinkedIn headline, `$ echo $CURRENT`; on the right a gated `build` panel — claude code: ticket/design/tests/develop/deliver — linked by a dashed line to a `run` flow — airflow on mwaa: api/postgres/s3 → bronze → silver → gold → bi/ml/ai apps); `stack` (`SELECT context, tools FROM stack`, brand-coloured icon tiles by Current work / Warehouse & ELT / AI & tools); `impact` (four figure cards); `career` (`git log --graph` timeline, vertical on mobile, HEAD = Yad2); `project` (hm_retail_analytics card, also wrapped in a link).
- **Animation:** SMIL only, all inside `<g class="flow">` (hidden by the embedded `prefers-reduced-motion` style, so the static frame must read on its own). The hero runs one synchronised `T_CYCLE` (7 s) story: agent stages light up ticket → deliver with a progress bar, the release label lights pr → ✓ → ci → ✓ → deploy, a deploy packet travels the dashed line into the Airflow run, the run dot pulses, then data moves sources → bronze → silver → gold, each layer glowing as it arrives. Timing uses `keyTimes` fractions of that one cycle via the `glow` / `pulse` / `rect_pulse` / `packet` helpers; preview with headless Chrome (`setCurrentTime`) before shipping.
- **Cache:** GitHub caches README images by URL. If a changed image keeps showing the old version, rename the file.
- **Readability floor:** desktop text ≥ 11.5 px, mobile ≥ 13 px (body ≥ 14). Fonts aren't embedded (system stacks), so leave slack after text instead of fitting elements to exact text widths.

## The one rule that matters: GitHub-native palette

Surfaces use GitHub's Primer colours so the cards blend into the page in either theme; accents come from the CV site (alexeyserdtse.com), darkened for light mode. All tokens live in `THEMES` in `tools/build_assets.py` — add colours there, never inline:

- Dark: bg `#0D1117`, panel `#161B22`, border `#30363D`, divider `#21262D`, text `#E6EDF3` / `#C9D1D9`, muted `#8B949E`; accents green `#ADDB67`, yellow `#F0C24B`, teal `#7FDBCA`, blue `#82AAFF`, purple `#C792EA`, orange `#F78C6C`, bronze `#C8935A`
- Light: bg `#FFFFFF`, panel `#F6F8FA`, border `#D0D7DE`, divider `#EAEEF2`, text `#1F2328` / `#31373D`, muted `#59636E`; accents green `#1A7F37`, yellow `#9A6700`, teal `#0E7C6B`, blue `#0969DA`, purple `#8250DF`, orange `#BC4C00`, bronze `#9A6230`
- Roles: green = shell prompt / ✓, yellow = figures, gold, HEAD, current role; teal = sources; blue = SQL keywords; purple = build/AI; orange = run
- Cards: radius 12, 1 px border. Brand colours appear only on the stack icons (per-theme overrides in `icon_override` where the brand tone vanishes on the tile)
- Badges: shields `for-the-badge`; website badge `F0C24B` with logoColor `171C26`, others `232A39` with logoColor `EDF0F5`
- There is deliberately NO GitHub stats/streak/graph section. The owner's real work lives in private employer repos, so public counts read as low activity. (The github-readme-stats public instance is also dead.) Do not re-add stats, streak, activity-graph, or calendar cards unless the owner asks.

A change that adds any card, chip, or badge outside this palette is wrong even if it renders.

## Workflow notes

- Work happens via PRs to `master` (see squashed history `(#1)`…`(#11)`); CI must pass.
- This repo's content has been iterated against the owner's explicit preferences — prefer editing existing sections/SVG over redesigns, and confirm before swapping the visual style wholesale.
