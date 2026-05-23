# `<TOPIC>` Research — Operational Instructions

> **Template.** Rename this file to `CLAUDE.md` (for Claude Code) or `AGENTS.md` (for OpenAI Codex) and drop it into your research repo's root. Customize the `<placeholders>`.

## Mission
Maintain a continuously-updated, peer-reviewed-grade research dataset on `<TOPIC>`. The pipeline re-executes every `<N>` hours, discovers new material, and refreshes the cross-sector synthesis. An independent verification agent confirms that findings flagged "not priced into the market" are still genuinely non-consensus.

## Repository
- **Local**: `<path-to-your-repo>`
- **Remote**: `<https://github.com/your-user/your-repo>`
- **Live site**: `<https://your-user.github.io/your-repo/>` (GitHub Pages, mobile-first viewer)
- **Master spec**: `PIPELINE.md` (sector + sources + validation spec)
- **Research outputs**: `research/`
- **Run tracker**: `research/run_history.md`

## Website (auto-updates)
A static single-page viewer lives at `index.html` in the repo root, served via GitHub Pages from `main`. It loads markdown at runtime (`fetch` + `marked.js`). No rebuild step — every `git push` updates the live site within ~30–60 seconds.

The recurring cycle agent must:
- NEVER delete `index.html` or `.nojekyll`
- After each cycle's final commit + push, the site refreshes automatically
- If `index.html` build issues appear, report in `run_history.md` — do not silently fail

---

## Recurring cycle — every `<N>` hours (cron `0 */<N> * * *`)

Each cycle runs the FULL pipeline end-to-end. Every step is idempotent against the prior cycle's state.

### Step 0 — Read state
- Read `research/run_history.md`. Next run number = (latest entry's N) + 1
- Read each sector's existing `sources.json` to know what's already been seen

### Step 1 — Identify NEW sources per sector
For each sector, re-run the Collector looking for material that did NOT appear in the prior run's `sources.json`. APPEND new entries; never remove existing.

### Step 2 — Analyze NEW papers only
Write `papers/paper-NNN.md` (continue numbering from existing). Skip already-analyzed.

### Step 3 — Re-validate NEW papers only
Apply the six criteria from `PIPELINE.md` §5. Append decisions to `validation_log.md`.

### Step 4 — Update sector `research.md` only if changed
Refresh only if new validated findings exist for that sector.

### Step 5 — FULLY REWRITE these three global files every cycle (NOT incremental)
- `research/cross_sector_alpha.md` — fresh C(N,2) matrix + ranked deep dives. Intro states unchanged-from-previous vs new this run.
- `research/future_trends.md` — full rewrite
- `research/market_opportunities.md` — full rewrite

Even if findings repeat verbatim, REWRITE. Mandatory.

### Step 6 — `conclusion.md` is ADDITIVE
Append any new conclusions with marker `**[Run #N — new conclusion]**: …`. Do not silently merge.

### Step 7 — Independent Verification Agent (MANDATORY every run)
Spawn a SEPARATE agent. It:
1. Reads `cross_sector_alpha.md` and `market_opportunities.md` (this run's versions)
2. For each non-consensus claim, performs fresh web searches against sell-side desks, specialist research, financial press, vendor disclosures
3. Verifies whether market consensus has shifted
4. Writes `research/verification_log.md` with `VERIFIED-NOT-PRICED-IN` / `PARTIALLY-PRICED-IN` / `ALREADY-PRICED-IN` + dated URL + quote
5. Skeptical default: if any major outlet publishes the claim, downgrade

The verification agent runs in a SEPARATE agent context so it cannot anchor on the synthesis author's prior reasoning.

### Step 7.5 — POST-VERIFICATION PURGE (clean deletion only)
DELETE every `ALREADY-PRICED-IN` entry from:
1. `research/cross_sector_alpha.md` — delete deep-dive sections; normalize matrix verdicts to plain "Yes"; delete downgraded triple-combination rows
2. `research/market_opportunities.md` — delete entries; renumber survivors sequentially

**No marks, no breadcrumbs, no strikethrough.** No "removed post-verification" notes, no "see verification_log" pointers, no inline verdict labels. The documents must read as if the removed items never existed in this version. The verification_log.md alone is the canonical record.

Do NOT purge from `conclusion.md` or `future_trends.md`.

### Step 7.6 — OVERWRITE `research/opportunity.md`
Fully rewrite. Include only `VERIFIED-NOT-PRICED-IN` (Tier 1) and `PARTIALLY-PRICED-IN` (Tier 2).

Per entry: Opportunity, The bet, Why still mispriced, Catalyst (event + rough date), Action window (short/medium/long), Falsifier, Cross-reference.

End with "What changed from previous run". **Empty file is acceptable** if nothing survives — write a one-line "Run #N produced no actionable non-consensus opportunities."

### Step 8 — Write run verdict to `run_history.md`
Append:
```markdown
## Run #N — YYYY-MM-DD HH:MM UTC
- Sectors with new sources: [list, or "none"]
- New cross-sector alpha finds: [list, or "no new finds — current set unchanged"]
- Verification verdict: X verified-not-priced-in / Y partially-priced / Z already-priced
- New conclusions added: [list, or "none"]
- Overall: GENUINELY NEW FINDINGS | MINOR REFRESH | NO MATERIAL CHANGE
```
If nothing new was found, say so explicitly.

### Step 8.5 — Keep `index.html` in sync (optional)
If the abstract block hard-codes the current run's verdict count, refresh those lines. Don't add per-run stamps or bylines unless explicitly requested.

### Step 8.6 — Source Index titles must be Markdown links
Every sector's `## Source Index` table must list each source with its title as `[Title](URL)`. Plain-text titles aren't acceptable. If the Writer agent forgets, run `python3 scripts/linkify_sources.py` before commit.

### Step 9 — Commit and push
```bash
git add research/
git commit -m "Run #N — [one-line verdict summary]"
git push origin main
```

---

## Run counter
`research/run_history.md` is the canonical run counter. Read it at the start of each cycle. Run #N appears in:
- Top of `cross_sector_alpha.md`, `future_trends.md`, `market_opportunities.md`
- Any new entry in `conclusion.md`
- The `run_history.md` entry itself

## Recency window
Sliding: last `<N>` months from the cycle's execution date.

## Do-not rules
- Never delete past sector `research.md` or `papers/`
- Never silently overwrite a previous run's findings without noting it
- Never claim a finding is "not priced in" without the Verification Agent checking it in the same run
- Never skip the Verification Agent — it is mandatory every cycle
- Never put `ALREADY-PRICED-IN` items into `opportunity.md`
- Never co-author commits with the AI agent unless explicitly requested
- Never reveal user identifiers (handles, paths, emails) in any committed file
