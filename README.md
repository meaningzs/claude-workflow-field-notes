# Claude Workflow Field Notes

**A practitioner-to-product-team brief on trustworthy, cross-model AI work.**

This is an independent, public-safe synthesis of one practitioner's recurring AI workflows across education, research, content production, and personal software development. It is intended to start a constructive conversation with the Claude and Anthropic product teams.

> The next step beyond excellent individual answers is dependable, user-governed work across projects, agents, artifacts, and time.

Claude has been assigned substantive work in these workflows: drafting educational and editorial material, implementing backend/data-processing components, and independently reviewing outputs from other models. The goal is not to make Claude imitate another assistant or to rank providers. It is to make Claude a stronger collaborator in real, long-running work.

**Status:** independent field notes and product proposals, not an official Anthropic project, benchmark, or report of verified product defects. The example is synthetic, runnable, and uses no model APIs. No private conversation transcripts, unpublished research records, student information, private repositories, account identifiers, or credentials are included.

## Executive summary

| What work looks like | What would make it dependable |
| --- | --- |
| A teacher/researcher commissions multiple related documents and expects consistent revisions | Durable project-level instructions, artifact manifests, and revision-aware outputs |
| Research and software work are divided among independent models | Explicit handoffs, provenance, reviewer independence, and actionable failure reasons |
| A recurring editorial workflow produces structured, localized artifacts | Schema validation, scheduled execution with transparent delivery, and publishing approvals |
| A personal AI office coordinates cloud jobs, files, and agents | Reliable run states, idempotent recovery, spending ceilings, and user-controlled exports |
| Agents consume third-party instructions and tools | Pre-install review, least privilege, and explicit authorization boundaries |

## Six concrete product proposals

1. **Portable project contracts:** a versioned, inspectable instruction bundle that follows a project rather than requiring repeated prompt reconstruction.
2. **Structured cross-agent delegation:** a handoff envelope with inputs, artifacts, owner, next reviewer, acceptance criteria, and status.
3. **Independent review as a workflow primitive:** explicitly distinguish the producing model from the reviewing model, preserve failure reasons, and require a new review after revision.
4. **Reliable background work:** clear queued/running/blocked/failed/completed states, timeouts, retries, duplicate prevention, and the ability to recover without losing source text.
5. **Artifact and destination awareness:** verify that files and records actually reach the intended repository, sheet, or project; never substitute a text-only success claim for an executed action.
6. **User-governed tools and cost:** inspect skills before use, restrict capabilities, separate subscription and API entitlements, and honor budgets/approval gates.

These are desired behaviors, not assertions that any specific Claude release lacks them.

## Read the evidence and proposals

| Document | Purpose |
| --- | --- |
| [Letter to the Claude team](docs/LETTER_TO_ANTHROPIC.md) | A concise message suitable for sending with this repository |
| [Practitioner case studies](docs/CASE_STUDIES.md) | Six anonymized, real-world workflow patterns and lessons |
| [Product requests and acceptance criteria](docs/PRODUCT_REQUESTS.md) | Prioritized proposals that can be converted into engineering tickets |
| [Reference architecture](docs/REFERENCE_ARCHITECTURE.md) | A vendor-neutral, auditable model for long-running work |
| [Evaluation plan](docs/EVALUATION_PLAN.md) | Reproducible test scenarios and measurement boundaries |
| [Evidence and disclosure policy](docs/EVIDENCE_AND_PRIVACY.md) | What is established, reported, proposed, and deliberately excluded |
| [한국어 요약](docs/KO.md) | Korean overview |

## Try the synthetic handoff gate

Python 3.10+; standard library only. No installation, external calls, credentials, or posting.

```sh
python3 -m unittest discover -s tests -v
python3 examples/validate_handoff.py examples/valid_handoff.json
python3 examples/validate_handoff.py examples/invalid_same_reviewer.json
```

The first example passes. The second is rejected because the people-like role names differ but the underlying producer/reviewer model identifiers match. This is a small reference contract, not a Claude integration or a security guarantee. See [the example notes](examples/README.md).

## How to engage

Product feedback, questions, and counterexamples are welcome through repository issues. Please use synthetic examples only; do not post confidential messages, student materials, unpublished datasets, or secrets.

A reasonable first pilot would be to implement the handoff and receipt contract for one recurring document workflow, measure the results, then expand to cross-project scheduling. The owner retains final authority over publishing and consequential actions.
