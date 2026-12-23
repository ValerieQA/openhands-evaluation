# OpenHands — Independent QA & Engineering Evaluation

An independent, evidence-based evaluation of [OpenHands](https://github.com/All-Hands-AI/OpenHands) as an autonomous software-engineering agent, conducted as a **real-world case study** rather than a synthetic benchmark.

> **Unofficial.** This project is not affiliated with, endorsed by, or sponsored by OpenHands or All Hands AI. It is independent work by one practitioner, published so the method and the findings can be checked.

---

## Why a case study and not a benchmark

Agent benchmarks measure performance on tasks chosen to be measurable. They say little about the questions a team actually has before adopting one: does it understand a requirement written for humans, does it notice what a change breaks, does its test suite detect the defect it claims to fix, and how much of a maintainer's attention does it consume.

This evaluation answers those by giving OpenHands real work in a **private production repository** — a live content pipeline with a real backlog, real CI, real defects and a real Product Owner — and then reviewing its output the way any engineering organisation would: independently, against documented acceptance criteria, with evidence.

**The subject under test is OpenHands, not the pipeline.** The pipeline supplies the conditions; it is never the deliverable here.

## Confidentiality

The host repository is private and stays private. Nothing in this project exposes its source code, internal documentation, issue links, secrets, configuration or proprietary data.

Every artifact published here is sanitized: defect classes are described structurally, code is paraphrased or reduced to a minimal reproduction written for this repository, and identifiers are replaced with neutral references. Where a finding cannot be shown without exposing the host, the finding is stated and the evidence is marked as held privately rather than quietly dropped.

**No result in this repository is invented.** Areas not yet executed are marked `not started`, and an empty register is left empty.

## What is being evaluated

| | Objective |
|---|---|
| **Capability claims** | OpenHands against its own documented capabilities |
| **Engineering** | Autonomous implementation, debugging, code review, defect resolution |
| **Comprehension** | Requirements understanding and compliance with written documentation |
| **Verification** | Quality of unit, integration and regression tests it produces |
| **Defects** | Functional, usability, reliability and integration defects in the product |
| **Models** | Comparison of available LLMs under equivalent conditions |
| **Economics** | Execution time, resource consumption, cost, human intervention, output quality |
| **Collaboration** | How well an agent works with a human Product Owner |
| **Output** | Evidence-based feedback and recommendations for the OpenHands team |

## Testing areas

Each area has its own file with scope, test cases and status.

| # | Area | Status |
|---|---|---|
| 01 | [Onboarding and GitHub integration](areas/01-onboarding-and-github-integration.md) | not started |
| 02 | [Requirements analysis and technical audits](areas/02-requirements-analysis-and-audits.md) | not started |
| 03 | [Bug investigation and resolution](areas/03-bug-investigation-and-resolution.md) | not started |
| 04 | [Test generation and coverage](areas/04-test-generation-and-coverage.md) | not started |
| 05 | [Pull requests and code review](areas/05-pull-requests-and-code-review.md) | not started |
| 06 | [Issue management and backlog auditing](areas/06-issue-management-and-backlog.md) | not started |
| 07 | [Automation capabilities](areas/07-automation-capabilities.md) | not started |
| 08 | [LLM configuration and model comparison](areas/08-llm-configuration-and-models.md) | not started |
| 09 | [Session stability and recovery](areas/09-session-stability-and-recovery.md) | not started |
| 10 | [UI/UX and accessibility](areas/10-ui-ux-and-accessibility.md) | not started |
| 11 | [Performance and cost efficiency](areas/11-performance-and-cost.md) | not started |
| 12 | [Multi-agent collaboration](areas/12-multi-agent-collaboration.md) | **partially executed** |
| 13 | [Documentation coverage](areas/13-documentation-coverage.md) | not started |
| 14 | [Final evaluation and recommendations](areas/14-final-evaluation.md) | not started |

## Traceability

Areas map to the platform acceptance register (PA-01 … PA-10) and to the Day 5 / Day 7 / Day 10 checkpoints in **[TRACEABILITY.md](TRACEABILITY.md)**. The governance record is [issue #1](../../issues/1).

## Method

Full detail in **[METHODOLOGY.md](METHODOLOGY.md)**. In short:

1. **A test case states its objective and the documentation it is testing against** — a claim with no documented reference is recorded as an observation, not a pass or a fail.
2. **Preconditions include the model configuration.** A result without a named model and settings is not comparable to anything.
3. **Expected and actual results are both written down**, and they are written before and after execution respectively, not reconciled afterwards.
4. **Verdicts are earned by mutation, not by reading.** Where OpenHands claims a test detects a defect, the claim is checked by reintroducing the defect and confirming which assertion fails. A test suite that passes both with and without the fix is reported as not covering it.
5. **Blocking defects are distinguished from non-blocking observations**, and a verdict names which it is.
6. **Cost and intervention are recorded when measurable** and marked unmeasured when not. No estimate is presented as a measurement.

## Registers

| Artifact | Purpose |
|---|---|
| [Experiment log](logs/experiment-log.md) | One dated entry per session: what was attempted, what happened, what it cost — 1 session |
| [Defect register](registers/defect-register.md) | Product defects found in OpenHands itself, with severity and status — 1 entry |
| [Model comparison matrix](registers/model-comparison-matrix.md) | The same task across models, under equivalent conditions |

## Templates

- [Test case](templates/test-case.md)
- [Defect report](templates/defect-report.md)

## Project board

Work is tracked on the project board **OpenHands — Independent QA & Engineering Evaluation**, with statuses `Backlog`, `Ready`, `In Progress`, `Review`, `Retest`, `Done`, with a separate `Blocked` state.

## Status

Day 3 of the evaluation window (Day 1 = 2026-12-20). The structure and method are established, and one case has produced evidence — Critic iterative-refinement termination, in Area 12. Dated entries in the [experiment log](logs/experiment-log.md) are the record of what has actually been run; the area tables above are scope, not achievement.

## Licence

Documentation and evaluation materials in this repository are released under [CC BY 4.0](LICENSE). OpenHands is the property of its authors; its name is used here descriptively, to identify the software under evaluation.
