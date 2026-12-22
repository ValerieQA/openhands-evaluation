# Methodology

How this evaluation is conducted, and the rules it holds itself to. The governance record is issue #1; this file is the working method.

## Working language

English, for every issue, test case, evidence summary and report.

## What is under test

**OpenHands as a platform**, evaluated separately from the coding model wherever the evidence permits. A result that depends on the model is attributed to the model and labelled as such. The distinction matters because a platform defect is actionable by its maintainers and a model limitation generally is not.

Four attributions are kept apart: **platform**, **model/task accuracy**, **integration/environment**, and **unknown**. "Unknown" is a legitimate outcome and is written down as such rather than assigned to the nearest plausible cause.

## Baseline configuration

The current **free OpenHands model** is the baseline and is held fixed for all platform comparisons. Paid-model comparisons are conditional, require explicit authorization, and must never be presented as part of the Cloud experiment's results.

Every test case records product/version, plan, model, reasoning settings, Critic and refinement configuration, browser/OS where relevant, and the test revision or fixture. **A result without a named configuration is not comparable to anything** and is recorded as an observation.

## The evidence rules

1. **A claim is tested against a documented reference.** The exact page URL and access date are recorded before execution. A behaviour with no documented basis is an observation, not a pass or a fail.

2. **Expected is written before, actual is written after.** They are not reconciled afterwards into a narrative that fits.

3. **Verdicts are earned by mutation, not by reading.** Where a test is claimed to detect a defect, the claim is checked by reintroducing the defect and confirming which assertion fails. A suite that passes both with and without the fix is reported as not covering it. This has already changed a verdict in practice: a change whose code was correct still failed review because two required regression tests were absent, and the gap was only visible after the mutation attempt.

4. **A green CI run or a Critic score is not acceptance.** Both are inputs to a judgement, not the judgement.

5. **Per-criterion answers, not aggregate impressions.** Every acceptance criterion gets **YES**, **NO**, **NOT VERIFIED**, **BLOCKED**, or **N/A** with documented justification. An unchecked item is not automatically a demonstrated failure, and is never reported as one.

6. **Coverage is reported as executed/applicable and verified/executed**, with explicit blocked, not-verified and out-of-scope counts. No inflated denominator and no implied full coverage of untested features.

7. **A sequential repair is not an A/B comparison.** Comparing runs requires matched prompts, fixtures, starting revisions and settings. A second attempt that follows feedback on the first measures the feedback, not the variable.

8. **Severity and priority are justified independently.** Severity is impact; priority is scheduling. They are allowed to disagree, and when they do, both get a reason.

## Defect handling

Reproduce first, then document environment, expected and actual, frequency, impact and workaround. **A hypothesis is not a root-cause finding** and is labelled as a hypothesis until it is one.

Before filing anything upstream: search the relevant upstream repositories — open and closed issues, related pull requests, release notes — using the exact error text, UI labels, synonyms, component and version. Record the date, the queries, the matching URLs, and the disposition: duplicate, related, or no match found. For a closed issue, retest against the current deployment before proposing a reopen.

**Upstream submission requires owner authorization and redaction.** Security findings go through the official private disclosure process, never a public issue.

## Confidentiality

The host repository is private and stays private. No private source, repository URL, credential, customer information or unredacted private screenshot is published.

Sanitization means: defect classes described structurally, code paraphrased or reduced to a minimal reproduction written for this repository, identifiers replaced with neutral references. Where a finding cannot be shown without exposing the host, **the finding is stated and the evidence is marked as held privately** — not quietly dropped, and not published anyway.

## Independence

Findings are reviewed against the stated acceptance criteria by someone other than whoever produced the work under review, and the reviewer's verdict is recorded with the finding. Where that separation cannot be achieved, the limitation is written down rather than glossed — an evaluation that overstates its own independence is worth less than one that reports it honestly.

## What this evaluation will not do

- Invent a result, or present an estimate as a measurement.
- Mark an untested case as passed, or close an item because a related change exists.
- Call an unpromised convenience a defect.
- Claim affiliation with, or endorsement by, OpenHands or All Hands AI.
- Publish a coverage figure whose denominator excludes what was not tested.
