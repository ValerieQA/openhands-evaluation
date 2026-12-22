# OpenHands SDK #5510 — Critic iterative-refinement termination asymmetry

Independent QA evidence, 2026-12-22 (Never Blank / OpenHands evaluation, Day 3). Related upstream issue: https://github.com/OpenHands/software-agent-sdk/issues/5510. This is an additional scenario, not a claim that the existing issue was first discovered here.

## Environment and provenance

| Item | Value |
|---|---|
| Observed environment | OpenHands Cloud / Agent Canvas, new conversation without a connected repository |
| Agent model/profile | `openhands/deepseek-v4.1-flash` (free), High reasoning |
| LLM settings | API mode auto, native tool calling true, streaming true, prompt caching true |
| Critic | APIBasedCritic, model alias `critic`, mode `finish_and_message` |
| Iterative refinement | enabled, threshold 0.9, max refinements 3 |
| Cloud SDK / Canvas build, Critic checkpoint | **Unknown** — not recorded in export; request confirmation from maintainers |
| Independently inspected SDK | Package version 1.73.1 at commit `92af93af2ac2dcbccda5da4c41a539b2ab7c6a8d` |
| Local verification environment | Python 3.12.16, standard library, extracted upstream methods with mocked boundary dependencies |
| Raw data | Private Test2.zip, 560,365 bytes, SHA-256 `5c724acd50d4536815e4d30fb2a3b82ca0907a735191f4a87de4ef0a2cfa198a` |

The exact SDK release deployed in Cloud is not inferred from the public repository. The model name is the observed routing alias, not a verified underlying model checkpoint. 415 events were examined; 11 allowlisted events are included in [cloud-test2.json](cloud-test2.json). Raw transcripts, IDs, infrastructure endpoints, credentials, filesystem paths, and unrelated conversations are not published.

## Manual Cloud reproduction (non-deterministic)

1. Open Settings → Verification. Enable Critic and Iterative Refinement. In All, use Finish and Message, threshold 0.9, maximum refinement iterations 3; leave custom Critic URL/model/key blank. Save.
2. Start a new conversation with **no connected repository**. Select the free `openhands/deepseek-v4.1-flash` profile, High reasoning. Do not use private or production data.
3. Submit the exact [cloud-prompt.txt](cloud-prompt.txt). It requests a standalone synthetic Python validator, nine acceptance criteria, no external APIs or GitHub access.
4. Do not send another human message during execution. Observe Critic evaluations, automatic follow-up and completion.
5. Export the conversation from Canvas. Compare the initial/final configuration, final action/message, score, iteration counter and execution status with this evidence. A single stochastic model run may not repeat the same response type or score; the isolated test below controls those variables.
6. Expected QA contract: if the agent is genuinely attempting to complete the task and a successful Critic evaluation falls below 0.9 while retry budget remains, refinement continues or the platform explicitly explains why it stopped. Genuine questions to the user, refusal, cancellation and provider continuation need distinct handling. This is a **proposed** acceptance criterion, not a claim that all textual replies are currently guaranteed to trigger refinement.

## Observed event sequence (UTC, zero-based export index)

| Event | Time | Observation |
|---|---|---|
| 0 | 19:30:38.312 | Initial config: threshold 0.9, max 3, no prior refinement |
| 302 | 19:35:03.415 | ActionEvent: FinishAction, score 0.5521184802055359 |
| 303–305 | 19:35:05.996–19:35:06.010 | FinishObservation; iteration counter 1; auto-generated retry feedback |
| 411 | 19:37:24.158 | Agent MessageEvent, tool_calls=null, score 0.5144692659378052 |
| 412 | 19:37:25.581 | Environment sets execution_status=finished |
| 414 | 19:37:25.617 | Final state confirms threshold 0.9, max 3, iteration counter 1 |

Only one FinishAction occurs in the 415-event export (index 302). Finalization follows the content-only message after about 1.423 seconds; no subsequent FinishAction is recorded. The remaining refinement budget is two. Normalized events do not establish whether a provider continuation marker was present in the raw response.

| Agent usage | Before first retry (301) | Final (413) | Delta |
|---|---:|---:|---:|
| Prompt tokens | 3,863,161 | 6,849,679 | 2,986,518 |
| Cache-read tokens | 3,792,556 | 6,757,548 | 2,964,992 |
| Prompt minus cache-read | 70,605 | 92,131 | 21,526 |
| Completion tokens | 50,012 | 76,158 | 26,146 |
| Prompt + completion | 3,913,173 | 6,925,837 | 3,012,664 |

These are agent-reported statistics, not an invoice and not a measurement of separate Critic API usage. Agent accumulated cost reported as zero. The comparison is within the same conversation; it does not establish a causal cost effect across different runs. The subsequently supplied Test1.zip verifies the threshold-0.6 run (Critic 73.1774%, no retry; 1,234,256 total tokens). See [two-session comparison](comparison.md) and [sanitized Test 1 export](cloud-test1.json). Both prompts and initial agent configuration were compared directly; this matched observation is not a controlled causal counterfactual.

## Deterministic source-method reproduction

Run with Python 3.11+ (verified using 3.12.16). No API keys, LLM calls, Critic calls, SDK install, or access to Cloud backend are required. The optional download fetches only the publicly available pinned SDK source files from GitHub.

```bash
python reproduce.py --source-root ./sdk-source --download
python reproduce.py --source-root ./sdk-source --assert-contract
```

Alternatively, clone the upstream SDK, check out commit `92af93af2ac2dcbccda5da4c41a539b2ab7c6a8d`, and use its root as `--source-root` without `--download`. The reproducer verifies Git blob SHA-1 hashes of four Python files and pyproject.toml before executing the original selected methods via AST extraction. This is not a full installed SDK or end-to-end SDK runtime test. State/event models, transport, token emission, and framework callbacks are lightweight stubs; the FinishAction is represented by its already-evaluated ActionEvent. The text-message evaluation uses the original CriticMixin method and a deterministic mock Critic. No network service is called during the controlled tests.

| Controlled case | Result |
|---|---|
| Replay first low score through FinishAction; second low score through content-only branch | FINISHED, iteration 1, no additional retry |
| Same initial sequence and scores; second low score through FinishAction | RUNNING, iteration 2, retry emitted |
| Score exactly threshold | FINISHED |
| Refinement max reached | FINISHED |
| Provider explicitly continues text-only turn | RUNNING |
| Refinement disabled | FINISHED |

**6/6 characterization controls pass (exit 0), 1/1 proposed regression contract fails as expected (exit 1).** A pass of the characterization suite confirms the observed asymmetry, not product acceptance. See [results.txt](results.txt).

## Primary sources at exact commit

- [SDK package version](https://github.com/OpenHands/software-agent-sdk/blob/92af93af2ac2dcbccda5da4c41a539b2ab7c6a8d/openhands-sdk/pyproject.toml)
- [classify_response, lines 56–84](https://github.com/OpenHands/software-agent-sdk/blob/92af93af2ac2dcbccda5da4c41a539b2ab7c6a8d/openhands-sdk/openhands/sdk/agent/response_dispatch.py#L56-L84)
- [content response handler, lines 268–294](https://github.com/OpenHands/software-agent-sdk/blob/92af93af2ac2dcbccda5da4c41a539b2ab7c6a8d/openhands-sdk/openhands/sdk/agent/response_dispatch.py#L268-L294) — supports provider continuation; otherwise transitions to FINISHED after emitting the message.
- [message event and Critic, lines 327–366](https://github.com/OpenHands/software-agent-sdk/blob/92af93af2ac2dcbccda5da4c41a539b2ab7c6a8d/openhands-sdk/openhands/sdk/agent/response_dispatch.py#L327-L366)
- [FinishAction batch finalization, lines 502–537](https://github.com/OpenHands/software-agent-sdk/blob/92af93af2ac2dcbccda5da4c41a539b2ab7c6a8d/openhands-sdk/openhands/sdk/agent/agent.py#L502-L537)
- [CriticMixin retry check, lines 76–138](https://github.com/OpenHands/software-agent-sdk/blob/92af93af2ac2dcbccda5da4c41a539b2ab7c6a8d/openhands-sdk/openhands/sdk/agent/critic_mixin.py#L76-L138)
- [CriticBase threshold check, lines 109–114](https://github.com/OpenHands/software-agent-sdk/blob/92af93af2ac2dcbccda5da4c41a539b2ab7c6a8d/openhands-sdk/openhands/sdk/critic/base.py#L109-L114)
- [OpenHands official Verification Stack overview](https://www.openhands.dev/blog/20260506-the-verification-stack) — describes enabling automatic refinement in Cloud/Canvas.
- [SDK Critic guide](https://docs.openhands.dev/sdk/guides/critic) — experimental feature, describes refinement in terms of FinishAction. The distinction between explicit finish and terminal text should be clarified; we do not treat the proposed acceptance criterion as settled upstream policy.

## Triage

Suggested local severity: Major; priority: P2; platform behavior confirmed in one Cloud session and reproducible in pinned isolated source methods. Related issue #5510 and linked discussion reviewed, including GPT-family observations and provider continuation markers. Additional search for Critic + iterative refinement + content-only did not surface a clearly matching dedicated issue. Not a new model defect claim, not a claim of a production backend root cause, and not a request to force continued execution after all assistant messages. No product or upstream source modifications made.
