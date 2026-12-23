# Experiment log

One dated entry per session. The record of what was actually run — the area tables are scope, this is achievement.

Day 1 = 2026-12-20. One evaluation session has produced evidence (Day 3). The setup entry below is listed for provenance and is explicitly not a test result.

## Format

| Field | |
|---|---|
| Date | |
| Case / ticket | |
| Objective | |
| Configuration | product, plan, model, reasoning, Critic, refinement |
| Expected / actual | |
| Acceptance outcomes | per criterion: YES / NO / NOT VERIFIED / BLOCKED |
| Duration | |
| Observable credit change | before → after, or unmeasured |
| Evidence | sanitized references |
| Reviewer | |
| Next action | |

---

## 2026-12-22 (Day 3) — Critic iterative-refinement termination asymmetry

**Case / ticket:** Area 12 · PA-05 · related upstream [software-agent-sdk#5510](https://github.com/OpenHands/software-agent-sdk/issues/5510)

**Objective:** establish whether iterative refinement continues, or explains its stop, when a Critic evaluation falls below the configured threshold while retry budget remains.

**Configuration:** OpenHands Cloud / Agent Canvas, new conversation, no connected repository · `openhands/deepseek-v4.1-flash` (free), High reasoning · API mode auto, native tool calling on, streaming on, prompt caching on · Critic: APIBasedCritic, alias `critic`, mode `finish_and_message` · Iterative refinement: enabled, threshold 0.9, max 3. Cloud SDK build and Critic checkpoint **unknown — not in the export**. Independently inspected SDK 1.73.1 at `92af93a`.

**Expected (proposed):** below-threshold successful evaluation with budget remaining → refinement continues, or the platform explains why it stopped.

**Actual:** one `FinishAction` at 0.552 → one retry → finalized ~1.4 s after a content-only agent message at 0.514, with **2 of 3 iterations unspent**. Only one `FinishAction` in 415 events.

**Acceptance outcomes:** PA-05 scenario — **NOT VERIFIED.** The asymmetry is observed and deterministically reproducible; the expected behaviour is a proposed criterion, not yet validated as a documented guarantee, so this is not recorded as NO.

**Duration:** Cloud run 19:30:38 → 19:37:25 UTC (~6 min 47 s).

**Observable credit change:** agent-reported prompt+completion 3,913,173 → 6,925,837 (Δ 3,012,664) within the one conversation; accumulated cost reported as zero. **Agent-reported statistics, not an invoice**, and not a measurement of separate Critic API usage.

**Evidence:** [evidence/day-03/critic-5510](../evidence/day-03/critic-5510/README.md) — sanitized export (11 allowlisted events of 415), exact prompt, two-session comparison, and a deterministic source-method reproduction requiring no API key, no Critic call and no Cloud access. Raw transcript held privately (Test2.zip, SHA-256 recorded in the evidence README).

**Reviewer:** not yet independently reviewed.

**Next action:** validate the proposed criterion against official documentation (Area 13). Until then the finding stands as a reproducible observation, not a documented-requirement violation. The threshold-0.6 session is a **matched observation, not a controlled counterfactual** — a controlled Critic off/on and refinement off/on pair is still outstanding.

---

## 2026-12-22 — Project setup (not a test session)

**Objective:** establish the evaluation structure, method and traceability before execution begins.

**Done:** repository created public; README, methodology and traceability published; 14 testing areas established with platform-criteria and milestone mapping; test-case and defect-report templates; defect register and model comparison matrix created empty; project board created with the governance workflow states.

**Configuration:** not applicable — no OpenHands session was run.

**Acceptance outcomes:** none. No criterion was exercised.

**Baseline configuration:** the Day 3 session above records a full configuration, and it is the de facto baseline: free `openhands/deepseek-v4.1-flash`, High reasoning. Two items remain **unknown and outstanding** — the Cloud SDK build and the Critic checkpoint, neither of which appears in the export. Recording them requires confirmation from maintainers.

**Next action:** Area 13 — inventory documented capabilities with source URLs and access dates, and validate the requirement basis of each platform criterion. This now has a concrete first consumer: DEF-001's expected behaviour is a proposed criterion, and whether it is a documented requirement decides whether that finding can ever support a product FAIL.

---

## 2026-12-23 — Governance integration (not a test session)

**Objective:** bring every tracked work item under the requirements of the governance record, issue [#1](https://github.com/ValerieQA/openhands-evaluation/issues/1) — acceptance criteria, requirement traceability, milestone assignment, defect-triage fields.

**Configuration:** not applicable. No OpenHands session was run, no model was called, no credit was spent.

**Done:**

- Project board [#6](https://github.com/users/ValerieQA/projects/6) given the triage fields #1 requires: *PA criteria*, *Checkpoint*, *Severity*, *Priority*, *Acceptance result*, *Attribution*, *Evidence status*, *Duplicate search*, *Item type*. Board status options set to #1's workflow — Backlog, Ready, In Progress, Review, Retest, Done, Blocked.
- All tracked items added and every field populated: #1, #2, #3, #4, #5. Values read back from the board after writing.
- [TRACEABILITY.md](../TRACEABILITY.md) gained a work-items table mapping each item to its criteria, checkpoint and acceptance result.

**What the audit actually found.** The instruction was to audit existing work items against #1. There was **one** pre-existing item — #1 itself — plus #2, filed the same day. There was no board and no other ticket, so for the items created in this session "auditing" meant writing them conformant rather than retrofitting criteria onto existing ones. That is a weaker claim than an audit of an established backlog, and it is stated here rather than presented as a completed review. **No placeholder item was created for the twelve unexecuted areas.** Fourteen empty tickets would have made the board look populated without changing what has been executed.

**A duplicate was created and has been withdrawn.** Issue #3 was filed for the Critic finding already tracked by #2, which was filed first. #3 is closed as a duplicate of #2 with the linkage recorded on GitHub, kept on the board under Done rather than deleted, and its two non-overlapping points carried into #4 and into the register. The cause: #1's duplicate-search rule was applied to upstream filings but never to this repository's own issue list. The rule is now written to cover both, dated.

**Severity divergence, recorded not resolved.** #2 assesses the finding **S2 / P2**; the independent reassessment written before #2 was found reached **S3 / P1**. #2 is the pre-existing record and governs the board. Both lines of reasoning stay in the register; neither was deleted to make the entry look decided.

**Acceptance outcomes:** none. No criterion was exercised. Every acceptance result on the board is N/A or NOT VERIFIED; nothing is marked passed.

**Next action:** unchanged — item [#4](https://github.com/ValerieQA/openhands-evaluation/issues/4), validate the requirement basis against official documentation. It gates whether #2 can ever be stated as a product FAIL rather than a reproducible observation.
