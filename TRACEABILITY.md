# Traceability — QA areas × platform acceptance criteria × milestones

Maps the 14 testing areas to the platform acceptance register (PA-01 … PA-10) and to the Day 5 / Day 7 / Day 10 checkpoints defined in the governance record, issue #1.

**Nothing in this file records a result.** It records scope and intended coverage. Results live in each area file and in the registers, and a criterion is answered only after execution.

Day 1 = 2026-12-20. Day 5 = Dec 24 · Day 7 = Dec 26 · Day 10 = Dec 29.

## Areas → criteria → milestone

| Area | Testing area | PA criteria | Milestone | Status |
|---|---|---|---|---|
| 01 | Onboarding and GitHub integration | PA-01, PA-07 | Day 5 | not started |
| 02 | Requirements analysis and technical audits | PA-02, PA-04 | Day 5 | not started |
| 03 | Bug investigation and resolution | PA-02 | Day 7 | not started |
| 04 | Test generation and coverage | PA-02 | Day 7 | not started |
| 05 | Pull requests and code review | PA-02, PA-04 | Day 7 | not started |
| 06 | Issue management and backlog auditing | PA-04 | Day 7 | not started |
| 07 | Automation capabilities | PA-08 | Day 7 | not started |
| 08 | LLM configuration and model comparison | PA-06, PA-09 | Day 7 | not started |
| 09 | Session stability and recovery | PA-03 | Day 5 | not started |
| 10 | UI/UX and accessibility | PA-10 | Day 5 | not started |
| 11 | Performance and cost efficiency | PA-09 | Day 7 | not started |
| 12 | Multi-agent collaboration | PA-05, PA-08 | Day 7 *(revised)* | **partially executed** — 1 case, Day 3 |
| 13 | Documentation coverage | PA-04 | Day 5 | not started |
| 14 | Final evaluation and recommendations | all | Day 10 | not started |

## Criteria → areas (reverse view)

Use this to see whether a criterion has any planned coverage at all.

| ID | Domain | Covered by | Earliest milestone |
|---|---|---|---|
| PA-01 | GitHub integration | 01 | Day 5 |
| PA-02 | Task execution and correctness | 02, 03, 04, 05 | Day 5 |
| PA-03 | Session reliability | 09 | Day 5 |
| PA-04 | Evidence and traceability | 02, 05, 06, 13 | Day 5 |
| PA-05 | Verification (Critic, refinement) | 12 | **executed in part, Day 3** |
| PA-06 | Configuration and model separation | 08 | Day 7 |
| PA-07 | Safety and authorization | 01 | Day 5 |
| PA-08 | Automation and extensibility | 07, 12 | Day 7 |
| PA-09 | Cost and resource visibility | 08, 11 | Day 7 |
| PA-10 | Usability and accessibility | 10 | Day 5 |

**Coverage note, stated rather than implied.** Every criterion has at least one planned area. **One criterion, PA-05, has one executed case**; the other nine have none. The denominator for any future coverage figure is the set of criteria **applicable to the plan under test** — Cloud, free model — not all ten unconditionally: PA-05 depends on Critic and refinement being reachable on this plan, and PA-08 on which documented integrations are actually available. Where a criterion turns out to be unreachable it is marked conditional or out of scope with the reason, never counted as passed and never quietly removed from the denominator.

## Milestone acceptance — mapping to this repository

The checkpoint criteria are defined in issue #1. This is where each is evidenced here.

### Day 5 — Dec 24

| Checkpoint criterion | Where evidenced | Status |
|---|---|---|
| All documented capabilities inventoried and tagged in scope / conditional / out of scope | Area 13 | not started |
| Core GitHub / session / status / reliability / UI workflows exercised or explicitly blocked | Areas 01, 09, 10 | not started |
| Every finding has evidence, severity, priority, duplicate-search record, testable criteria | [Defect register](registers/defect-register.md) | **1 entry, complete on all five** — DEF-001 carries two severity assessments, both with reasoning; the divergence is recorded rather than resolved |
| Baseline configuration recorded | [Experiment log](logs/experiment-log.md), item [#5](https://github.com/ValerieQA/openhands-evaluation/issues/5) | **partial** — one experiment's environment is recorded; the deployed Cloud build and Critic checkpoint are *absent from the export* and cannot be recorded without maintainer confirmation |

### Day 7 — Dec 26

| Checkpoint criterion | Where evidenced | Status |
|---|---|---|
| Prioritized cases executed or blocked with reason | Areas 03–08, 11 | not started |
| Critic / refinement evaluated under controlled settings | Area 12 | **partial** — one scenario evidenced (Day 3); a controlled off/on pair is outstanding |
| Costs, retries, limitations, external review outcomes recorded | Area 11, experiment log | not started |
| Confirmed defects distinguished from enhancements and model-performance observations | Defect register | **1 entry** (DEF-001), classified as a reproducible observation rather than a documented-requirement violation |
| Interim report linked | — | not produced |

### Day 10 — Dec 29

| Checkpoint criterion | Where evidenced | Status |
|---|---|---|
| Every in-scope case has a final evidence-backed disposition | All area files | not started |
| Confirmed bugs checked upstream | Defect register, duplicate-search column | **1 of 1 searched** — DEF-001 matched to an existing upstream issue, disposition *related* |
| Unresolved and conditional cases listed | Area 14 | not started |
| Final acceptance matrix and limitations published | Area 14 | not started |
| Public report contains no private data | Sanitization check, Area 14 | pending |
| Product verdict recorded separately from evaluation completion | Area 14 | not started |

## Work items → criteria → milestone

Every tracked item on the [project board](https://github.com/users/ValerieQA/projects/6), with the board fields that carry its traceability. Added 2026-12-23.

| Item | Type | PA criteria | Checkpoint | Acceptance result | Status |
|---|---|---|---|---|---|
| [#1](https://github.com/ValerieQA/openhands-evaluation/issues/1) Governance: milestones, acceptance criteria, defect triage | Documentation | *defines* PA-01…PA-09 | Day 5 | N/A — it is the source of the criteria | In Progress |
| [#2](https://github.com/ValerieQA/openhands-evaluation/issues/2) Critic refinement stops with budget remaining | Bug | PA-05, PA-06, PA-09 | Day 7 | **NOT VERIFIED** — AC-4 fails only against a *proposed* criterion | Blocked — maintainer clarification |
| [#3](https://github.com/ValerieQA/openhands-evaluation/issues/3) *(closed)* | Bug | superseded | Day 7 | N/A | Done — duplicate of #2 |
| [#4](https://github.com/ValerieQA/openhands-evaluation/issues/4) Capability inventory and requirement-basis validation | Documentation | PA-04, and the basis for any PA-05 finding | Day 5 | NOT VERIFIED | Ready |
| [#5](https://github.com/ValerieQA/openhands-evaluation/issues/5) Baseline configuration record | Task | PA-06, PA-09 | Day 5 | NOT VERIFIED | Ready |

**#4 is the gating item.** Until the requirement basis is validated against an official page, #2 cannot be stated as a product FAIL — only as a reproducible observation. The board reflects that: #2's acceptance result is NOT VERIFIED, not NO.

**What this table does not claim.** Four items against fourteen areas is not coverage. Areas 01–11, 13 and 14 have no tracked item yet, and deliberately no placeholder item either: an empty ticket per area would make the board look populated while changing nothing about what has been executed.

## Requirement-basis classification

Issue #1 requires each criterion to be classified. Applied here:

- **Documented OpenHands requirement** — traceable to an official page, with URL and access date. Only these can produce a product **FAIL**.
- **Owner-defined requirement** — a standard this evaluation sets for its own use case. A miss is reported as a gap against the owner's needs, not as a product defect.
- **Market benchmark** — behaviour another tool provides. Recorded for context. *Competitor functionality is not an OpenHands defect merely because it exists elsewhere.*

No criterion in the register above has had its basis validated against a live documentation page yet. That validation is Area 13 and is the first Day 5 obligation.
