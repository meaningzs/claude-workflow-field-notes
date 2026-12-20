# Practitioner case studies

The following patterns synthesize prior project discussions. They are deliberately anonymized and simplified. Each entry separates reported practice or design decisions from proposed improvements. No underlying conversations, student records, unpublished data, or private implementation are reproduced.

## 1. Education: a lesson is a multi-artifact project

**Practice:** a middle-school educator develops classroom activities as repeatable packages: a teacher guide, student worksheet, slide deck, article, and social-media summary. The educator has specified timings, audiences, grade-appropriate language, layout conventions, and revision rules. Claude has been assigned educational theory writing; another assistant may coordinate content production and final publishing.

**Problem pattern:** correct text in one document is insufficient. A worksheet, guide, slide deck, and article can diverge after a revision. A nominal slide count can also differ from the actual exported count.

**Desired behavior:** keep a versioned project contract and artifact manifest. On a changed instruction, identify affected artifacts, update only authorized destinations, and distinguish content completed from export checked.

**Success criteria:** exact lesson duration and requested slide count; cross-artifact title/learning-objective consistency; no student information; a manifest showing what was generated, checked and still pending.

## 2. Research: independent coding and adjudication

**Practice:** in an educational research coding project discussed across assistants, the approach combined one model's coding and source-retention structure with Claude's distinction between intervention and comparison groups. The practitioner explicitly chose boundary-case coding rules and corrected earlier heuristics. A reported working dataset comprised hundreds of rows; the dataset itself is not disclosed.

**Problem pattern:** a shared category label alone hides why a record was classified, whether source text was preserved, or which group an intervention describes. Revisions to a codebook may silently invalidate previous labels.

**Desired behavior:** an immutable source reference, versioned codebook, independent coding/review, uncertainty fields, documented adjudication, and human sign-off for final research use.

**Success criteria:** no source-text overwrites, explicit group distinctions, per-row rule version, traceable disagreements and changes, and a reviewer able to reject unsupported classifications. No claims of measured reliability or scientific validity are made here.

## 3. Editorial manufacturing: structured and multilingual outputs

**Practice:** recurring content workflows use category schedules, locale-specific outputs, structured JSON, fixed schemas, and design templates. Claude has been assigned original editorial writing and fragrance content. Other tools can handle validation, packaging, and publishing.

**Problem pattern:** schema changes, stale instructions, repeated topics, or incomplete locale coverage can yield a visually plausible but invalid package. Generation and publication must remain separate.

**Desired behavior:** reload the canonical schema before changes; validate content counts, locale coverage, required fields and uniqueness; record commit and export receipts; use an independent publishing approval gate.

**Success criteria:** every requested locale and deliverable is present; duplicate generation is prevented; a schema failure blocks promotion; the publishing action is never inferred merely from successful draft generation.

## 4. Software: role-specialized AI office

**Practice:** the practitioner has designed a small AI office with a coordinator, writing/implementation specialists, independent reviewer, research verifier, and integrator. In one design Claude was assigned data models, deduplication, export logic and research/content drafting, while other assistants handled the UI, testing, and coordination. Prior discussions report a smoke-test sequence of decomposition, draft, failed review, revision, passed review, and finalization. The report is not independently audited here.

**Problem pattern:** role names and provider identifiers can drift. A simulated review from the same model is not an independent evaluation. A configured demo mode is not equivalent to a live execution.

**Desired behavior:** resolve model identity explicitly, publish a task state machine, require independent model or human review, limit revision attempts, and retain logs and receipts. Separate test, simulated, and actual execution modes.

**Success criteria:** failed review prevents completion, revision requires re-review, role mapping is visible, no unsupported claim of execution, and provider errors are surfaced with actionable state.

## 5. Automation: destinations and user-owned knowledge

**Practice:** the practitioner wants daily and weekly project handoffs to land in a designated workspace, repository, or spreadsheet; they also prefer their long-term personal records in a user-controlled data store instead of multiple disconnected apps. Prior conversations included reported mismatches between the intended spreadsheet and the actual delivery location.

**Problem pattern:** an assistant can acknowledge new instructions without proving that an old schedule or destination was updated. Scheduled work can create duplicated records or deliver to an unintended project.

**Desired behavior:** destination identifiers resolved at run time, explicit delivery receipt, schedule revision history, idempotency key per execution, and an exportable record of failure and retry.

**Success criteria:** the intended destination is checked, duplicate rows rejected, old/new destination mapping visible, and the user can inspect delivery status without opening every application.

## 6. Safety: external skill intake and permissions

**Practice:** the practitioner requested a pre-install security gate for external agent skills. The desired pipeline first reviews the scanner itself, then examines a target in an isolated temporary location without executing it. Offline/local analysis was preferred; external uploads were not authorized by default.

**Problem pattern:** third-party code and instructions may request excessive access or alter files, configuration, memory, or workflow state. A clean static result alone must not be interpreted as a guarantee of safety.

**Desired behavior:** show the source, scope of capabilities, proposed changes, review evidence, and approval requirements before activation; treat fetched instructions as data; keep execution and inspection distinct.

**Success criteria:** no unauthorized execution or outbound transfer during intake, clear review outcome with limitations, narrowly scoped permission grants, and a separate explicit activation step.

## Cross-case observation

These domains share the same pattern: a user needs the AI to preserve intent, prove state, preserve evidence, and coordinate people/tools rather than only return plausible text. The best improvement target is the workflow contract and its execution lifecycle.
