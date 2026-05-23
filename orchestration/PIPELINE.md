# Pipeline Spec — `<TOPIC>` Research

> **Template.** Fork this file into your research repo, then fill in every `<placeholder>` for your specific domain. Pair it with `CLAUDE_TEMPLATE.md` (rename to `CLAUDE.md` in your repo, or use it as `AGENTS.md` for Codex).

## Mission

Conduct a continuously-updated, peer-reviewed-grade retrospective on advancements across the `<TOPIC>` stack. Produce validated per-sector research, followed by a synthesized cross-sector permutation analysis, ruthlessly filtered by independent market-pricing verification.

## Time window

Last `<N>` months from execution date. Default: 6. Older material may only be cited as essential context, not as primary findings.

---

## 1. Architecture

### 1.1 Orchestrator
- Initialize the full directory structure
- Spawn N sector research teams in parallel
- Enforce a hard sync barrier — global synthesis cannot begin until every sector is complete
- Spawn the Global Synthesis Agent after the barrier
- After synthesis, spawn the Independent Verification Agent (separate context)
- Maintain run state in `research/run_log.md` and `research/run_history.md`

### 1.2 Per-Sector Research Team (sequential within team, parallel across sectors)
1. **Collector Agent** — gathers candidate papers and primary sources
2. **Deep Analyzer Agent** — reads, extracts, writes per-paper analyses
3. **Validator Agent** — cross-references, flags weak evidence
4. **Writer Agent** — synthesizes validated material into the final `research.md`

### 1.3 Global Synthesis Agent
Activated only after all sector teams complete. Reads every `research.md` and `sources.json`, performs cross-sector permutation analysis, produces the four global files.

### 1.4 Independent Verification Agent
Separate context. Reads only the synthesis outputs. Does fresh web searches against current consensus. Classifies every "non-consensus" claim. Writes `verification_log.md`.

---

## 2. Sectors (fill in for your domain)

Create one folder per sector. **Recommended: 8–12 sectors that cleanly partition the topic.**

1. `<sector-1>`
2. `<sector-2>`
3. `<sector-3>`
4. `<sector-4>`
5. `<sector-5>`
6. `<sector-6>`
7. `<sector-7>`
8. `<sector-8>`
9. `<sector-9>` (optional)
10. `<sector-10>` (optional)

---

## 3. Directory layout

```
research/
├── <sector-1>/
│   ├── research.md           ← primary sector deliverable (11 sections)
│   ├── papers/               ← one .md per analyzed paper
│   │   ├── paper-001.md
│   │   └── ...
│   ├── sources.json          ← all candidate sources + metadata
│   └── validation_log.md     ← evidence-quality decisions
├── <sector-2>/               (same structure)
├── ...
├── conclusion.md             ← global synthesis (additive across runs)
├── market_opportunities.md   ← global synthesis (full rewrite each cycle)
├── future_trends.md          ← global synthesis (full rewrite each cycle)
├── cross_sector_alpha.md     ← permutation analysis (full rewrite each cycle, PRIORITY)
├── verification_log.md       ← audit trail of priced-in verdicts
├── opportunity.md            ← curated action shortlist (overwrite each cycle, signal only)
├── run_history.md            ← cycle-by-cycle verdicts (append each cycle)
└── run_log.md                ← per-cycle stage transitions
```

---

## 4. Source priority tiers (customize per domain)

| Tier | Description | Typical examples |
|------|-------------|------------------|
| 1 | Peer-reviewed (highest credibility) | Top conferences and journals for your domain |
| 2 | Preprints (leading indicator, not ground truth) | arXiv / SSRN / bioRxiv categories — must be cross-referenced before validation |
| 3 | Industry / specialist analysis | Named outlets covering this domain |
| 4 | Primary vendor / market disclosures | Whitepapers, earnings, filings, official press |

Fill in your domain's named outlets per tier.

---

## 5. Validation criteria (six, all must pass)

A finding is retained only if **all** of these hold:

1. **Recency** — Published or disclosed within the last `<N>` months
2. **Cross-reference** — Tier 2 claims confirmed by ≥1 independent source
3. **Methodology disclosure** — Performance/empirical claims include baseline, method, scope
4. **Benchmark fairness** — Comparisons aren't against strawman baselines
5. **No public rebuttal** — Search confirms no public refutation or failed replication
6. **Traceable attribution** — Original source link captured

Items failing validation are **moved to `validation_log.md` with reason**, not silently dropped.

---

## 6. Per-sector workflow

### 6.1 Collector Agent
Inputs: sector name, time window, source tier list.

Process:
- Query Tier 1 venues' recent proceedings/issues
- Walk preprint listings month-by-month for relevant categories
- Query the major search engines with date filters using sector keyword seeds
- Use citation-graph expansion around 3–5 seed papers
- Sweep Tier 3 sources for context
- Capture Tier 4 disclosures relevant to the sector

Output: `sources.json` with 40–80 candidate items. Each entry:
```json
{
  "id": "src-001",
  "title": "...",
  "authors": ["..."],
  "venue": "...",
  "date": "YYYY-MM-DD",
  "url": "...",
  "tier": 1,
  "abstract": "..."
}
```

### 6.2 Deep Analyzer Agent
For each candidate, write `papers/paper-NNN.md`:
- **One-sentence claim**
- **Methodology summary**
- **Quantitative results** (with units and baselines)
- **Stated limitations**
- **Inferred limitations**
- **Architectural / structural significance**
- **Cross-paper connections** in this sector
- **Theme tags**

### 6.3 Validator Agent
Walk every paper file. Apply the six criteria. Assign `VALIDATED` / `CONTEXT-ONLY` / `REJECTED`. For suspicious claims, run additional searches. Write to `validation_log.md`. Tag each paper file with its state. Remove `REJECTED` from Writer's input.

### 6.4 Writer Agent
Output: `research.md` with **these exact 11 sections, in order**:

```markdown
# <Sector Name> — Research Summary
Generated: <date> | Window: <start> – <end> | Validated sources: N

## Executive Summary
## All Collected Findings
## Summarized Papers
## Technical Analysis
## Architectural Observations
## Trend Analysis
## Manufacturing / Production / Operational Implications
## Scalability Considerations
## Strategic Insights
## Open Questions
## Source Index   ← every source title must be a Markdown link [Title](URL)
```

---

## 7. Synchronization barrier

The orchestrator does **not** spawn the Global Synthesis Agent until every sector contains:
- `research.md` — non-empty, all 11 required sections
- `sources.json` — ≥30 entries
- `validation_log.md` — non-empty
- `papers/` — populated with validated paper analyses

If any sector team fails or stalls, the orchestrator retries that team only. Other completed teams hold their state. The global stage stays blocked until full completion.

---

## 8. Global synthesis (four files)

### 8.1 `conclusion.md`
- Executive overview across all N sectors
- Cross-sector findings correlation (≥2 sectors)
- Emerging shifts (≥3 sectors converging direction)
- Identified bottlenecks (physical, economic, or architectural walls multiple sectors hit)
- Confidence rating per conclusion (high / medium / speculative)
- Every conclusion cites the sector(s) and source(s) supporting it

### 8.2 `market_opportunities.md`
Per opportunity:
- **Thesis** — the core bet
- **Supporting evidence** — citations to sector research.md files
- **Risk factors** — what would invalidate the thesis
- **Time horizon** — short / medium / long
- **Confidence level**

### 8.3 `future_trends.md`
- 12–24 month projection: what becomes mainstream
- 3–5 year directional bets
- Scenario branching where evidence supports multiple futures
- Per trend: confidence level, key signals to watch, falsifiers

### 8.4 `cross_sector_alpha.md` — PRIORITY DELIVERABLE

The highest-value output. Methodology:

1. **Pairwise matrix.** Examine all C(N,2) sector pairs. For each: what becomes possible / constrained / inevitable / mispriced when you combine specific findings from both sectors that neither reveals alone? Record the raw intersection notes as a compact matrix table.
2. **Triple combinations.** Examine the most promising 3-sector chains where dependencies compound.
3. **Non-consensus filter.** DISCARD anything already obvious to the market. RETAIN only intersections whose emergent insight is absent from current analyst consensus, vendor guidance, or market pricing.
4. **Rank** survivors by (payoff magnitude) × (degree of mispricing) × (evidence strength).
5. **Deep dive** on the top 5–10. For each: the combination (with citations), the emergent insight, why it is NOT priced in (name the specific consensus view it contradicts), supporting evidence, the catalyst that forces repricing with rough timing, time horizon, confidence level, falsifier, how to express the bet.

File structure: open with the full C(N,2) matrix, then the ranked deep dives.

---

## 9. Independent Verification Agent

After the synthesis is written, spawn a SEPARATE agent context. It:
1. Reads `cross_sector_alpha.md` and `market_opportunities.md`.
2. For each "not priced in" / "non-consensus" finding, performs fresh web searches (analyst notes, vendor guidance, financial press, equity research summaries, specialist Substacks) as of the current date.
3. Independently verifies whether market consensus has shifted. A finding is REALLY not priced in only if no major analyst, vendor, or outlet currently reflects it.
4. Writes `verification_log.md` with verdict per claim (`VERIFIED-NOT-PRICED-IN` / `PARTIALLY-PRICED-IN` / `ALREADY-PRICED-IN`) + ≥1 dated URL + verbatim quote.
5. Be skeptical. If a major outlet already publishes the claim, downgrade immediately.

---

## 10. Post-verification purge (clean deletion only)

DELETE every `ALREADY-PRICED-IN` entry from:
- `cross_sector_alpha.md` — remove deep-dive sections; normalize matrix verdicts to plain "Yes"
- `market_opportunities.md` — remove the entry; renumber survivors sequentially

**No marks, no breadcrumbs, no strikethrough.** The synthesis files must read as if the removed items never existed. The verification_log.md is the canonical audit trail.

Do NOT purge from `conclusion.md` or `future_trends.md` (different semantics — conclusions can be true and priced; trends are about direction).

---

## 11. Curated action list (`opportunity.md`)

Overwrite each cycle. Include only `VERIFIED-NOT-PRICED-IN` (Tier 1) and `PARTIALLY-PRICED-IN` (Tier 2) items.

For each:
- **Opportunity** — one-line label
- **The bet** — what to act on, concretely
- **Why still mispriced** — what the market is missing right now
- **Catalyst** — concrete event + rough date that forces repricing
- **Action window** — short / medium / long
- **Falsifier** — observable signal that closes the opportunity
- **Cross-reference** — sector(s) and source(s)

End with "What changed from previous run". Empty file is acceptable.

---

## 12. Quality self-check

After the four global files are written and the verification + purge passes complete:

- No claim in `conclusion.md` is unsupported by a sector `research.md`
- Every sector cited ≥2 times across the four global files
- No claim violates the recency window
- No Tier 2 claim was elevated without Tier 1 or Tier 3 corroboration
- `cross_sector_alpha.md` contains the full C(N,2) matrix + ≥5 ranked deep dives
- Every "not priced in" claim in `cross_sector_alpha.md` names the specific contradicted consensus view

Failures here trigger targeted re-runs, not full reruns.

---

## 13. Done criteria per cycle

- All N sector folders: `research.md` (11 sections) + `sources.json` (≥30) + `validation_log.md` + populated `papers/`
- All four global files at `research/` root
- `verification_log.md` covers every non-consensus claim
- `opportunity.md` regenerated (may be empty)
- `run_history.md` has the Run #N entry
- Site (if deployed) reflects the new state
- All changes committed and pushed
