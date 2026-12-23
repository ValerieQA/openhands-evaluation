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
