# Defect register

Product defects in **OpenHands itself**. Defects in work OpenHands produced on the host repository are evaluation evidence and belong in the relevant area file, not here.

One entry. It is recorded as **related to an existing upstream issue**, not as a new discovery, because the evidence says so itself.

| ID | Component | Symptom | Sev | Pri | Attribution | Duplicate search | Status | Evidence |
|---|---|---|---|---|---|---|---|---|
| DEF-001 | SDK — Critic iterative refinement | Conversation finalized after a content-only agent message scoring 0.514 against a 0.9 threshold, with 2 of 3 refinement iterations unspent; only one `FinishAction` in the export | **S2** — *governing assessment, from the tracker item: a configured automatic refinement ends silently with budget remaining. Independent reassessment on 2026-12-23 proposed S3 instead (the run completes, output is usable, manual score inspection is a workaround); see the note below — the divergence is recorded, not resolved by overwriting* | **P2** — *governing assessment, from the tracker item: manual review mitigates it, no production incident demonstrated. The same reassessment proposed P1 (it bears on the credibility of a headline capability); again recorded, not overwritten* | platform — *reproduced deterministically against pinned SDK source; the Cloud build is unknown, so deployment-specific behaviour is not excluded* | 2026-12-22 — matched [software-agent-sdk#5510](https://github.com/OpenHands/software-agent-sdk/issues/5510); disposition **related**, additional scenario on an existing report. Local tracker: [#2](https://github.com/ValerieQA/openhands-evaluation/issues/2) is canonical; [#3](https://github.com/ValerieQA/openhands-evaluation/issues/3) was closed as its duplicate on 2026-12-23 | open, upstream issue exists; tracked as [#2](https://github.com/ValerieQA/openhands-evaluation/issues/2), blocked on maintainer clarification | [day-03/critic-5510](../evidence/day-03/critic-5510/README.md) |

**On the two severity assessments.** This entry carries two, and that is deliberate. The tracker item [#2](https://github.com/ValerieQA/openhands-evaluation/issues/2), filed 2026-12-22, assessed **S2 Major / P2 Planned**. An independent reassessment on 2026-12-23, written before that item was found, reached **S3 Moderate / P1**. The first is the pre-existing record and governs the board fields; the second is kept because the reasoning is on a different axis, not because it is a near miss — it weighs the practical workaround against the capability's prominence, which #2 weighs the other way round. Neither was deleted to make the register look decided. If the owner picks one, the other becomes a dated dissent rather than disappearing.

**On severity and priority disagreeing within each assessment:** they are meant to. Severity measures the impairment, priority measures when it should be answered; a defect with a workaround that still undermines a headline capability will separate them.

**On its status.** The expected behaviour is a **proposed** acceptance criterion, not a documented guarantee. Until Area 13 validates it against official documentation, DEF-001 cannot support a product FAIL — it is a confirmed *observation* of an asymmetry, with an open question about whether the platform ever promised otherwise.

## Rules

- No entry without a reproduction and a named environment.
- Severity and priority are justified separately.
- Duplicate search is recorded **before** any upstream filing: date, queries, matching URLs, and the disposition.
- The same search runs against **this repository's own issue list** before a local item is filed. Added 2026-12-23 after [#3](https://github.com/ValerieQA/openhands-evaluation/issues/3) was filed as a duplicate of [#2](https://github.com/ValerieQA/openhands-evaluation/issues/2): the rule above had been read as applying to upstream only.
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
