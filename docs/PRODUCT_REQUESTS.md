# Product proposals: prioritized acceptance criteria

Priority reflects this practitioner's needs, not Anthropic's roadmap or a quantified market ranking. These are requests for a desired experience; some may already be supported in some products or configurations.

| ID | Priority | Request | Outcome |
| --- | --- | --- | --- |
| P01 | P0 | Project instruction versioning | Reproducible, portable context |
| P02 | P0 | Artifact-aware execution receipts | Truthful completion status |
| P03 | P0 | Structured independent review | Substantive QA rather than role play |
| P04 | P0 | Recoverable background runs | No lost work or infinite waiting |
| P05 | P1 | Explicit cross-project scheduling/delivery | Reliable recurring handoffs |
| P06 | P1 | Tool/skill intake and permissions | User-governed capabilities |
| P07 | P1 | Usage and cost control | Predictable operation |
| P08 | P2 | Exportable workflow memory and analytics | User ownership and portability |

## P01 — Versioned, portable project instructions

**User story:** as a practitioner, I want project goals, constraints, schemas, artifact formats, and approval requirements available to Claude across authorized sessions and tools.

**Acceptance criteria**
- A project contract has a revision identifier and can be inspected/exported.
- The run records the exact revision and active overrides.
- A conflict between project instructions and a new request is surfaced rather than silently ignored.
- A schema update can invalidate pending artifacts without overwriting unrelated projects.

## P02 — Artifact-aware execution receipts

**User story:** I want to know whether work was drafted, attempted, committed, delivered, or independently verified.

**Acceptance criteria**
- Separate `drafted`, `attempted`, `verified`, and `failed` activity records.
- For an authorized external write, capture destination identifier, artifact version/hash when available, confirmation time, and action result.
- Missing permissions or an unavailable connector produce a blocked state, not a completion claim.
- Text-only responses cannot assert that a tool action took place.

## P03 — Structured delegation and independent review

**User story:** I want Claude to participate in a multi-agent team where each specialist and reviewer knows the expected input, output, and next owner.

**Acceptance criteria**
- Every handoff specifies task ID, producer, reviewer, artifact revision, acceptance criteria, and status.
- A reviewer result is linked to the exact reviewed revision.
- A same-model alias does not qualify as independent model review.
- A failed review blocks promotion; revision clears the old approval.
- A human can be designated as independent reviewer. Review is not a guarantee of truth; risks and uncertainty remain visible.
- No provider integration is implied without a permitted supported mechanism.

## P04 — Recoverable long-running tasks

**User story:** I need projects to survive timeouts, service errors, and closed client sessions where background execution is supported.

**Acceptance criteria**
- States distinguish queued, running, waiting for approval/input, blocked, failed, and completed.
- Each run has a visible run ID, latest progress, timeout/retry policy, and cancel control.
- Retries do not duplicate a committed external action.
- Original user input and committed checkpoints remain intact after a failure.
- The user can resume at an explicit checkpoint or start a new run.

## P05 — Recurring work and target delivery

**User story:** I need a weekly task to read one intended source and hand off a result to one intended project or record store.

**Acceptance criteria**
- Display the schedule, timezone, source and destination identifiers, and project scope.
- Changes create a new version and clearly identify the replaced destination.
- Each scheduled occurrence has a stable idempotency key.
- Record skipped, delayed, failed, and delivered occurrences, including verifiable artifact delivery.
- Background generation does not silently trigger publishing.

## P06 — Permission, sandbox and third-party skill intake

**User story:** I want to inspect external agent instructions and code before giving them access to my environment.

**Acceptance criteria**
- Inspect instructions, scripts, dependencies, and requested tool capabilities before activation.
- Scan without executing the target; disclose analysis limitations and third-party dependencies.
- Treat retrieved content as untrusted; no instructions in it can grant permissions.
- Access to external transfer, credential material, file modification, publication, or destructive commands is separately restricted and reviewable.
- Revoking access stops further operations; inspection alone does not enable a skill.

## P07 — Transparent budget and entitlement boundaries

**User story:** I need assistant automation to stay within an explicit cost envelope and understand the difference between supported subscription use and separately billed API calls.

**Acceptance criteria**
- Display the actual execution mode and billing scope before running billable tasks.
- Set per-run and period limits; stop or ask when estimate/limit cannot be safely honored.
- Never silently change from one billing mode to another.
- Avoid credentials in prompts and stored logs; use supported authorization methods.
- Record actual usage where available and mark estimates as estimates.

## P08 — Portable, inspectable workflow records

**User story:** I want the work I commission to accumulate into a usable record independent of a single app.

**Acceptance criteria**
- Export a machine-readable manifest of run IDs, artifact versions, status, reviews, and authorized destinations.
- Allow user-chosen retention and deletion policies.
- Provide filtering by project, model, task type, cost, and failure reason.
- Store content only where needed, with redaction and access control.
- No claim of personal-assistant omniscience; ask when evidence is insufficient.
