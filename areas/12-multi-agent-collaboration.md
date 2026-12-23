# Area 12 — Multi-agent collaboration

**Platform acceptance criteria:** PA-05, PA-08
**Target milestone:** Day 7 *(revised from Day 10 — Critic work was executed on Day 3, ahead of the original plan)*
**Status:** partially executed
**Executed cases:** 1 · **Verified YES:** 0 · **Verified NO:** 0 · **NOT VERIFIED:** 1 · **BLOCKED:** 0

> One case has produced evidence. Its acceptance criterion is recorded as **NOT VERIFIED** rather than NO, because the evidence establishes an observed asymmetry and explicitly does not establish the proposed contract as a documented guarantee. See the reasoning below — this distinction is the finding's own, not an addition.

## Scope

Critic and iterative refinement under controlled settings; agent-to-agent and agent-to-owner handoff.

## Requirement basis

Each case must name, before execution, the exact documentation page or owner requirement it tests against, with source URL and access date, and whether the basis is a **documented OpenHands requirement**, an **owner-defined requirement**, or a **market benchmark**.

For the executed case below the basis is explicitly **proposed** — the evidence states it as "a **proposed** acceptance criterion, not a claim that all textual replies are currently guaranteed to trigger refinement." It is therefore an owner-defined requirement awaiting validation against official documentation, not a documented OpenHands requirement, and it cannot by itself produce a product FAIL.

## Test cases

| Case | Criterion | Milestone | Result | Evidence |
|---|---|---|---|---|
| Critic iterative-refinement termination asymmetry | PA-05 | Day 3 | NOT VERIFIED — observed asymmetry, proposed contract not yet validated as documented | [evidence/day-03/critic-5510](../evidence/day-03/critic-5510/README.md) |

### What the executed case established

A conversation configured with threshold 0.9 and a maximum of three refinements recorded a single `FinishAction` scoring 0.552, one retry, and then finalized after a content-only agent message scoring 0.514 — with **two refinement iterations still unspent**. Only one `FinishAction` appears in the 415-event export; finalization followed the content-only message by ~1.4 seconds with no subsequent `FinishAction`.

The evidence pairs the non-deterministic Cloud reproduction with a **deterministic source-method reproduction** that needs no API key, no Critic call and no Cloud access — which is what makes the asymmetry inspectable independently of a stochastic run.

### What it deliberately does not establish

Recorded here because the limits are part of the finding:

- The Cloud SDK build and Critic checkpoint are **unknown** — not present in the export, and not inferred from the public repository.
- The model name is the observed routing alias, not a verified underlying checkpoint.
- Token deltas are agent-reported statistics, not an invoice, and not a measurement of separate Critic API usage.
- The threshold-0.6 comparison is a matched observation, **not a controlled causal counterfactual**.
- Whether a provider continuation marker was present in the raw response is not established by normalized events.

### Upstream disposition

Related upstream issue: [software-agent-sdk#5510](https://github.com/OpenHands/software-agent-sdk/issues/5510). The evidence states this is "an additional scenario, not a claim that the existing issue was first discovered here" — recorded as **related**, not as a new discovery. See the [defect register](../registers/defect-register.md).

## Remaining in this area

Not started: Critic off versus on as a controlled pair; refinement off versus on; the configured iteration cap tested at its boundary; score visibility; agent-to-owner handoff. The executed case covers one scenario within PA-05 and leaves the rest of the criterion unexercised.

## Notes

Use [templates/test-case.md](../templates/test-case.md). Every criterion gets YES / NO / NOT VERIFIED / BLOCKED, or N/A with documented justification and owner agreement. An unchecked item is not automatically a demonstrated failure.
