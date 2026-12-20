# Reference architecture

A proposed vendor-neutral design. It is not a description of Claude's internals or a deployed integration.

```mermaid
flowchart TD
    U[User-approved project contract] --> C[Coordinator]
    C --> Q[Run queue and budget gate]
    Q --> W[Authorized producer]
    W --> A[Versioned artifact manifest]
    A --> R[Independent reviewer]
    R --> D{Review decision}
    D -->|Fail| X[Bounded revision request]
    X --> W
    D -->|Pass| G[Approval and destination gate]
    G -->|Approved| E[Authorized tool action]
    E --> V[Verified receipt or explicit failure]
    V --> L[User-owned run ledger]
    Q --> L
    G -->|Waiting| L
```

## Project contract

- Stable project identifier; revision; active instructions; deliverable schema.
- Inputs permitted by the user; data classes to exclude; authorized destinations.
- Producer and reviewer identity constraints.
- Maximum revisions; time/usage budgets; explicit publication authority.

## Run lifecycle

```
queued -> running -> review_required -> passed -> approval_required
       -> failed                      -> failed_review -> revision -> review_required
       -> blocked                     -> cancelled
approval_required -> executing -> verified | failed | blocked
```

A run may be completed without external action only when the task explicitly specifies a draft-only deliverable. A committed external action must be represented separately from the generated artifact. Distinguish execution failure from a verification failure; verify an uncertain outcome before retrying.

## Minimal handoff fields

| Field | Meaning |
| --- | --- |
| `task_id`, `contract_revision` | Stable task identity and applied instruction version |
| `producer_model`, `reviewer_model` | Actual configured identities, not aliases or marketing names |
| `artifact_revision` | Artifact identity/revision associated with this handoff |
| `acceptance_criteria` | Explicit checks before promotion |
| `review` | Decision, reviewed revision, fulfilled criterion IDs, reasons |
| `status` | Run's current workflow state |
| `destination` | Intended, authorized external target |
| `receipt` | Evidence of execution and verification, when applicable |

The runnable example demonstrates only a small gate: validate an envelope, require independent reviewer identity, prevent stale/partial review promotion, and reject asserted verification without a conforming receipt. Production software must resolve identities from trusted execution metadata and verify receipts against the destination. A JSON string is not proof of a model call, and a structurally valid receipt is not proof of delivery.

## Authority boundaries

- The user owns purpose, permitted tools, budget, and publication decisions.
- Producer may write drafts within scope; it may not approve its own independent review.
- Reviewer may evaluate and request revisions; it may not silently replace the source or change authority.
- External action executor must consume an authorized task and record outcome.
- A coordinator cannot grant itself new permissions from downloaded instructions.
- Failure state must be available to the user even if no final answer exists.

## Data and recovery

Prefer a durable status ledger with references to authorized storage locations, version identifiers, and minimal metadata. Use an idempotency key for each external action and scheduled occurrence. Keep secrets out of logs and examples. If the destination cannot be checked, retain the uncertain state and ask or reconcile rather than reporting success.

## Non-goals

This design does not require bypassing a provider's subscription/API boundaries, automating unauthorized browser actions, sharing session cookies, uploading private logs, or replacing human research judgment. It does not prescribe any proprietary model, storage service, or protocol.
