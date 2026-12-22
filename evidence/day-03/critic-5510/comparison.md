# Day 3 — Critic threshold and iterative refinement: two-session comparison

Date: 2026-12-22 UTC. Platform criteria: PA-05 (Verification), PA-06 (Configuration), PA-09 (Resource visibility), from [evaluation governance](https://github.com/ValerieQA/openhands-evaluation/issues/1). Related upstream: [SDK #5510](https://github.com/OpenHands/software-agent-sdk/issues/5510). See [reproduction package](README.md) for the exact SDK source, methodology and deterministic controls.

## Test design and environment

Two new OpenHands Cloud/Canvas conversations ran the exact same [synthetic task](cloud-prompt.txt) without a connected repository. Both used `openhands/deepseek-v4.1-flash` (free profile), High reasoning, APIBasedCritic (alias `critic`), mode `finish_and_message`, refinement cap 3, native tool calling, streaming and caching enabled, no personal API key configured. The underlying model checkpoint, deployed Cloud/Canvas/SDK version and Critic revision are not exposed in the exports. The SDK version independently inspected is **1.73.1**, commit `92af93af2ac2dcbccda5da4c41a539b2ab7c6a8d`; it is not asserted to be the deployed Cloud build.

Both original prompt strings match byte-for-byte (SHA-256 of UTF-8 prompt without added line ending: `00260e2a5802fb4c90c67ed705828d7a64c95d5e5f319701ae6187aa3105f3f7`). Recursive comparison of the initial exported **agent configuration object** found exactly four differing paths:
- `/agent_context/current_datetime`
- `/condenser/llm/litellm_extra_body/metadata/session_id`
- `/critic/iterative_refinement/success_threshold`
- `/llm/litellm_extra_body/metadata/session_id`

Only the threshold was deliberately changed. The sessions are not deterministic: model outputs, response types and execution trajectories differ. This is a matched two-run observation, not a repeated randomized experiment or proof of a causal threshold effect.

## Observed results

| Metric | Test 1 — threshold 0.6 | Test 2 — threshold 0.9 |
|---|---:|---:|
| UTC start (running event #4) | 19:03:44.317037 | 19:30:38.859930 |
| UTC first finished status | 19:07:09.875733 (#136) | 19:37:25.581189 (#412) |
| Elapsed running → finished | 205.56 s | 406.72 s |
| Total exported events | 140 | 415 |
| Agent ActionEvents | 40 | 117 |
| Explicit FinishActions | 0 | 1 (#302) |
| First Critic success likelihood | 73.1774% (text) | 55.2118% (FinishAction) |
| Final Critic success likelihood | 73.1774% | 51.4469% |
| Automatic refinement attempts | 0 (inferred) | 1 (explicit) |
| Final status | finished | finished |
| Threshold satisfied at final message? | Yes | No |
| Prompt tokens (including cache hits) | 1,206,465 | 6,849,679 |
| Cache-read tokens | 1,146,394 | 6,757,548 |
| Prompt minus cache-read | 60,071 | 92,131 |
| Completion tokens | 27,791 | 76,158 |
| Total prompt + completion | 1,234,256 | 6,925,837 |
| Agent cost reported by export | 0.0 | 0.0 |

Test 1: final assistant message #135 had no tool calls and was scored 0.7317735552787781, above 0.6. Finished state followed 1.916 s later. No explicit FinishAction or auto-refinement prompt is recorded; final agent_state is empty. Event #139 is a later finished-state snapshot, not included in elapsed time.

Test 2: explicit FinishAction #302 scored 0.5521184802055359, and the platform generated a retry (events #303–305). Later assistant message #411 had no tool calls and scored 0.5144692659378052. Finished status followed 1.423 s later; event #414 still shows iteration 1 of 3. Two refinement attempts remained. No second FinishAction or second retry is recorded.

The observed Test 2 total token count is 5.61× Test 1 (+5,691,581); completion tokens 2.74×; prompt minus cache-read 1.53×; elapsed time 1.98×. These are **observed differences, not causal effects**. Cached input is part of prompt tokens, not additional usage. Agent statistics do not establish Critic service usage, actual bills or paid-credit deductions. Critic success likelihood is not the percentage of requirements passing. Both agents claimed all nine task acceptance criteria; that claim has not been independently verified against the complete generated artifacts.

## Proposed platform acceptance criteria and results

| ID | Criterion | Result and evidence |
|---|---|---|
| AC-1 | Critic-enabled terminal text has an observable score and configuration | YES, Test 1 #135; Test 2 #411 |
| AC-2 | Below-threshold explicit FinishAction with refinement budget triggers automatic feedback | YES, Test 2 #302–305 |
| AC-3 | Above-threshold terminal completion does not retry | YES, Test 1 #135–138 |
| AC-4 | Below-threshold terminal message genuinely completing the task with available retry budget either retries or explicitly reports why refinement is not applicable | NO against **proposed owner requirement**: Test 2 #411–414, finished at 1/3 without another retry or an explicit stop reason in the reviewed events |
| AC-5 | Retry cap, threshold equality and explicit provider continuation are handled correctly | YES in isolated pinned source-method controls; NOT VERIFIED in Cloud |
| AC-6 | Real clarification/question, cancellation, refusal or unavailable Critic service are distinguished from task completion | NOT VERIFIED; include in follow-up regression |
| AC-7 | Effective deployed SDK/Canvas versions, Critic checkpoint and separate Critic usage can be verified | NOT VERIFIED; absent from these exports |
| AC-8 | Independently verify quality of generated validator against all nine task requirements | NOT VERIFIED; agent reports are not independent acceptance |
| AC-9 | Retest a proposed fix in Cloud using new matched sessions and retain evidence of both paths | NOT VERIFIED; pending upstream disposition/fix |

The SDK guide currently describes refinement in terms of FinishAction. AC-4 is a proposed QA requirement for reliable terminal behavior, not an assertion that upstream documentation promises retry after every text message. The pinned SDK source-method reproduction demonstrates an asymmetry without any model calls: explicit FinishAction follows the retry branch, while terminal content-only handling can reach FINISHED. The exact Cloud backend version and provider response markers are unknown, so the Cloud root cause is not proven. Do not attribute this finding to DeepSeek alone.

## Evidence integrity and reproducibility

- [Test 1 sanitized export projection](cloud-test1.json): 140 source events, 8 selected events, original archive SHA-256 `8021fdb76903dc72511f47a69e3b4c796d1b280b4d916bbf8a383aefa8b68744`, 208,417 bytes.
- [Test 2 sanitized export projection](cloud-test2.json): 415 source events, 11 selected events, original archive SHA-256 `5c724acd50d4536815e4d30fb2a3b82ca0907a735191f4a87de4ef0a2cfa198a`, 560,365 bytes. Its original note about Test 1 being unavailable is superseded by this report.
- [Exact task prompt](cloud-prompt.txt), [deterministic reproducer](reproduce.py), [recorded results](results.txt). Six characterization controls passed; one proposed regression contract failed as expected (not a successful product acceptance).
- Original raw archives are retained privately; only allowlisted facts and event projections are public. No service credentials, private repository references, raw system prompts, conversation IDs or internal infrastructure URLs are published. Hashes identify the source archives but are not a substitute for publishing them. Raw archives may be shared separately after review and redaction if needed.

## Triage and next step

Suggested severity S2 Major (silent early termination of configured refinement with a remaining budget); priority P2 planned (manual independent review is a practical mitigation; no production/security incident demonstrated). Related existing SDK #5510, not a request to create a duplicate upstream issue. Duplicate-search record and source links in [README.md](README.md). Ask maintainers whether content-only completion should participate in refinement and which Cloud build was deployed; request an explicit stop reason or regression fix. Retest below threshold and above threshold through both response types, genuine user questions and iteration cap. No production operations, private project changes or paid model changes were made.
