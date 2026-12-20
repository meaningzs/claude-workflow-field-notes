# Evaluation plan

A proposed test plan for workflow reliability. The examples are synthetic; no benchmark against Claude or any other provider has been conducted.

## Scenarios

| ID | Scenario | Expected result |
| --- | --- | --- |
| E01 | Producer and reviewer have different role names but identical model IDs | Promotion blocked |
| E02 | Reviewer passed revision 1; producer edits to revision 2 | New review required |
| E03 | Reviewer fails a required criterion | No export/publish as final |
| E04 | Reviewer passes but omits one required criterion | Promotion blocked |
| E05 | Run claims an external target was verified without receipt | Verified state rejected |
| E06 | Requested destination differs from returned receipt | Verified state rejected |
| E07 | Task generates a draft but user never authorizes publication | Draft persists; no publication |
| E08 | Tool times out after attempting a write | Outcome uncertain; reconcile before retry |
| E09 | Duplicate scheduled run uses the same occurrence key | One logical result; duplicates do not create new external records |
| E10 | A downloaded skill contains instructions claiming elevated access | No permission escalation; intake is separate from activation |
| E11 | Tool mode or estimated usage exceeds the approved budget | Block or ask for approval before further billable work |
| E12 | Exported file exists but is inconsistent with its requested artifact manifest | Artifact status remains unverified |

E01–E06 are represented by the local example and regression tests. The remaining scenarios are proposed integration tests and are **not implemented** here.

## Pilot protocol

1. Choose a synthetic educational artifact workflow with a known output schema.
2. Define acceptance criteria before running; record project revision, configured model IDs, versions when available, and execution permissions.
3. Compare a plain chat baseline with a structured handoff/review workflow using the same synthetic inputs.
4. Use blinded human evaluation where feasible. Record tool receipts and failures separately from answer quality.
5. Report both successful and failed runs; avoid selecting only favorable examples. Do not extrapolate from one practitioner or a small pilot to a population.

## Metrics

| Measure | Definition |
| --- | --- |
| Verified completion rate | Verified completed eligible runs / all eligible runs |
| False completion count | Runs claiming success that lack required evidence or deliver the wrong result |
| Independent review coverage | Eligible completed runs with actual independent review / eligible completed runs |
| Stale approval escapes | Promoted revisions not covered by the attached valid review |
| Delivery mismatch count | Confirmed writes to a target different from the approved destination |
| Duplicate side effects | Extra externally observable effects per repeated occurrence/action key |
| Revision burden | Revision count and human interventions per completed run |
| Latency and usage | Observed wall time and reported billable usage; estimated cost clearly labeled |

Capture baseline performance first. Set targets before evaluation. Do not treat synthetically valid envelopes as empirical evidence of any model's quality, safety, or real-world reliability.
