# AGENTS.md — Non-Consensus Research Pipeline

> This file is the OpenAI Codex CLI version of the same skill that lives in `SKILL.md` (Claude Code format). Both files have the same operational content; Codex reads `AGENTS.md` automatically when it starts work in this repo or in any repo where this file is dropped.

## What this skill does

A reusable, topic-agnostic skill that turns an AI coding agent into a self-running market-research apparatus. It hunts findings that are technically true *and* still absent from mainstream analyst consensus, with brutal independent verification to throw away anything the market already prices in.

Outputs a public GitHub repo plus a mobile-first reader site. Re-runs on a schedule (default every 5 hours) without supervision.

## When to invoke

The user wants to:
- Build a continuously-updated research repository on any technical or market domain.
- Combine findings across sectors / sub-domains to surface emergent insights no single-sector report contains.
- Apply an independent "is this really not priced in?" verification pass to every claim.
- Generate a clean public site that updates automatically.

If the user just wants a one-shot research report, **do not invoke this skill** — use a single research agent instead.

## The eight-step cycle (every N hours)

Every recurring run must complete all eight steps. If a step is skipped or a deliverable is missing, the run is incomplete.

### Step 0 — Read state
Read `research/run_history.md` to determine the current Run #N (next = latest entry's N + 1). Read each sector's existing `sources.json` to know what's already been seen.

### Step 1 — Discover NEW sources
For each of the N sectors, run a Collector agent that searches Tier 1–4 sources for material that did NOT appear in the prior run's `sources.json`. APPEND new entries; never remove existing.

### Step 2 — Analyze NEW papers
For each newly added source, write `papers/paper-NNN.md` with: one-sentence claim, methodology, quantitative results, stated and inferred limitations, architectural significance, cross-paper connections, theme tags.

### Step 3 — Re-validate NEW papers
Apply six criteria: (1) Recency, (2) Cross-reference, (3) Methodology disclosure, (4) Benchmark fairness, (5) No public rebuttal, (6) Traceable attribution. Assign `VALIDATED` / `CONTEXT-ONLY` / `REJECTED`. Append to `validation_log.md`.

### Step 4 — Refresh sector synthesis if changed
If a sector has new validated findings, refresh its `research.md`. Otherwise leave untouched.

### Step 5 — FULLY REWRITE three global files (not incremental)
- `cross_sector_alpha.md` — the C(N,2) pairwise matrix + ranked deep dives
- `future_trends.md`
- `market_opportunities.md`

Even if findings repeat verbatim, REWRITE. The intro must state which are unchanged-from-previous vs new this run.

### Step 6 — `conclusion.md` is ADDITIVE
Append any genuinely new conclusions with `**[Run #N — new conclusion]**: …`. Past conclusions remain.

### Step 7 — Independent Verification Agent (MANDATORY)
Spawn a SEPARATE agent context (no shared reasoning with the synthesis author). It reads `cross_sector_alpha.md` and `market_opportunities.md`, performs fresh web searches against sell-side desks, specialist research, trade press, and vendor disclosures, and assigns one of three verdicts per claim with dated evidence URLs:
- `VERIFIED-NOT-PRICED-IN`
- `PARTIALLY-PRICED-IN`
- `ALREADY-PRICED-IN`

Writes `research/verification_log.md`. Be skeptical — if any major analyst already publishes the claim, downgrade it.

### Step 7.5 — POST-VERIFICATION PURGE (clean deletion only)
DELETE every `ALREADY-PRICED-IN` entry from:
- `cross_sector_alpha.md` — remove deep dives; normalize matrix verdicts to plain "Yes"
- `market_opportunities.md` — remove the opportunity, renumber surviving entries sequentially

**No marks, no breadcrumbs, no strikethrough.** The documents must read as if the removed items never existed.

### Step 7.6 — OVERWRITE `opportunity.md`
Fully rewrite the curated action list — Tier 1 (VERIFIED-NOT-PRICED-IN) and Tier 2 (PARTIALLY-PRICED-IN) only. Empty file is acceptable if nothing survives.

### Step 8 — Append Run #N entry to `run_history.md`
```
## Run #N — YYYY-MM-DD HH:MM UTC
- Sectors with new sources: [...]
- New cross-sector alpha finds: [...]
- Verification verdict: X verified / Y partial / Z already-priced
- Overall: GENUINELY NEW FINDINGS | MINOR REFRESH | NO MATERIAL CHANGE
```

### Step 9 — Commit and push
```bash
git add research/
git commit -m "Run #N — [one-line verdict summary]"
git push origin main
```

## Permutation analysis (the engine of Step 5's cross-sector file)

For N sectors, run a C(N,2) pairwise matrix (e.g. 45 cells for 10 sectors). For each pair, ask: *what becomes possible / constrained / inevitable / mispriced when you combine specific findings from both sectors that neither reveals alone?*

Then 8–12 triple combinations. Then filter through Step 7's verification, drop the priced-in, rank survivors by (payoff magnitude) × (degree of mispricing) × (evidence strength).

For each top survivor, write a deep dive: the combination, emergent insight, why-not-priced-in (name the specific consensus view being contradicted), supporting evidence, catalyst event + rough timing, time horizon, confidence level, falsifier, how to express the bet.

## Setting up a new domain

When invoking, walk the user through:

1. **Topic domain.** What broad subject?
2. **Sectors.** Propose 8–12 that cleanly partition the domain.
3. **Keyword seeds per sector.** 5–10 starting keywords each.
4. **Source priority tiers.** Customize Tier 1 (peer-reviewed), Tier 2 (preprints), Tier 3 (specialist analysis), Tier 4 (primary disclosures) per domain.
5. **Recency window.** Default: last 6 months sliding.
6. **Cadence.** Default: every 5 hours (cron `0 */5 * * *`).
7. **Repo & site.** GitHub user + repo name. Bootstrap with `index.html`, `.nojekyll`, the spec, empty `research/`.
8. **Schedule.** Set up a recurring task (Codex Scheduled Tasks, GitHub Actions, or external cron).

After setup, immediately trigger Run #1 to seed the corpus.

## Critical do-nots

- Never co-author commits with the agent unless the user explicitly asks.
- Never claim a finding is "not priced in" without the verification agent having checked it *this same cycle*.
- Never skip the verification agent.
- Never leave breadcrumb marks in the synthesis files after purge. Clean deletion only.
- Never put `ALREADY-PRICED-IN` items into `opportunity.md`.
- Never delete past sector `research.md` or `papers/`.
- Never reveal user identifiers (handles, paths, emails) in any committed file.

## Reference files

- `orchestration/PIPELINE.md` — generic pipeline spec to copy + customize
- `orchestration/CLAUDE_TEMPLATE.md` — drop into user's repo as `CLAUDE.md` (also valid as `AGENTS.md` for Codex)
- `orchestration/index.html` — mobile-first reader, fetches markdown at runtime
- `scripts/linkify_sources.py` — converts Source Index plain titles to Markdown links from `sources.json`

See `README.md` for installation and the worked AI-hardware example.
