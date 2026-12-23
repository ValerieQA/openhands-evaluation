# Defect register

Product defects in **OpenHands itself**. Defects in work OpenHands produced on the host repository are evaluation evidence and belong in the relevant area file, not here.

One entry. It is recorded as **related to an existing upstream issue**, not as a new discovery, because the evidence says so itself.

| ID | Component | Symptom | Sev | Pri | Attribution | Duplicate search | Status | Evidence |
|---|---|---|---|---|---|---|---|---|
| DEF-001 | SDK — Critic iterative refinement | Conversation finalized after a content-only agent message scoring 0.514 against a 0.9 threshold, with 2 of 3 refinement iterations unspent; only one `FinishAction` in the export | S3 — *material impairment of a verification feature; the run completes and output is usable, so there is a practical workaround (inspect the score manually)* | P1 — *next cycle: it affects the credibility of the verification stack, which is a headline capability, but blocks no workflow* | platform — *reproduced deterministically against pinned SDK source; the Cloud build is unknown, so deployment-specific behaviour is not excluded* | 2026-12-22 — matched [software-agent-sdk#5510](https://github.com/OpenHands/software-agent-sdk/issues/5510); disposition **related**, additional scenario on an existing report | open, upstream issue exists | [day-03/critic-5510](../evidence/day-03/critic-5510/README.md) |

**On DEF-001's severity and priority disagreeing:** they are meant to. The impairment has a workaround, so it is not S2; but it undermines a capability the platform leads with, so it is not P2. Both reasons are stated above, as the governance record requires.

**On its status.** The expected behaviour is a **proposed** acceptance criterion, not a documented guarantee. Until Area 13 validates it against official documentation, DEF-001 cannot support a product FAIL — it is a confirmed *observation* of an asymmetry, with an open question about whether the platform ever promised otherwise.

## Rules

- No entry without a reproduction and a named environment.
- Severity and priority are justified separately.
- Duplicate search is recorded **before** any upstream filing: date, queries, matching URLs, and the disposition.
- Attribution distinguishes platform, model, integration/environment and unknown. A hypothesis stays labelled as one.
- Upstream submission requires owner authorization and redaction. Security findings use the official private disclosure process.

## Counts

| | |
|---|---|
| Confirmed reproducible | 1 |
| Open / unconfirmed | 0 |
| Related to an existing upstream issue | 1 |
| Established as a documented-requirement violation | **0** |
| Not reproducible | 0 |
| Newly filed upstream by this evaluation | 0 |

The last two lines matter. DEF-001 reproduces deterministically, and it is **not** yet established as a violation of anything OpenHands documents — those are different claims, and only the first is currently evidenced.
