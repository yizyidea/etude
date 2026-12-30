# Etude · AI Music Theory Tutor

**Accepted scope.** Learn, Grade and Practice are peer capabilities. See the [learning loop](product-vision.md).

**Accepted architecture · [ADR 006](decisions/006-conversational-tutor.md).** A single LLM Tutor Agent handles free conversation from Phase 1. It can answer, clarify, call a shared tool or compose workflows. The host controls execution. Etude owns assessment policy and uses music21 through a typed theory adapter.

## System architecture

```mermaid
flowchart TB
    User["Student, parent or teacher"] <-->|Question, follow-up or feedback| Chat["Web Playground · dialogue and staff notation"]
    Chat <--> Agent["Single Tutor Agent"]
    Agent <-->|Current topic and exercise| Context["Session context"]
    Agent <-->|Dialogue and tool requests| Gateway["Multi-LLM gateway"]
    Gateway <--> Models["Configured local or cloud adapters"]
    Gateway -.-> Fakes["Offline test adapters"]
    Agent -->|Propose action| Host["Host validates permissions, arguments and limits"]
    Direct["Explicit application calls"] --> Host
    Host -->|One operation| Tools
    subgraph Workflows["Deterministic workflows"]
        Learn["Learn · checked explanation"]
        Practice["Practice · generate and verify"]
        Grade["Grade · compare and review"]
    end
    Host --> Learn
    Host --> Practice
    Host --> Grade
    Learn --> Tools
    Practice --> Tools
    Grade --> Tools
    Tools["Shared typed tools"] --> Theory["Theory adapter · music21"]
    Tools --> Rules["Etude rubrics and validators"]
    Tools --> Staff["Staff notation and text alternative"]
    Tools -.-> Photos["Photo processing · Phase 2+"]
    Host -->|Validated public result| Agent
```

The host collects results from each call and releases only the fields permitted for that turn. Dotted links indicate test-only or proposed extensions. Direct callers can use each workflow without a chat session. The same validation and grading policy applies on both paths.

## Agent, workflows and tools

The agent chooses **what to do next**. A tool performs one operation. A workflow owns its required sequence, completion checks and failure handling. The host validates each requested action against the active task, session, exercise revision, arguments, data permissions, call budget and deadline. No model can execute arbitrary code, change the rubric or override a verdict.

| Student intent | Agent action | Enforced behavior |
| --- | --- | --- |
| Ask a definition or clarify a reference | Reply directly or ask a follow-up | Resolve ambiguous references before scoring. Use a tool for exact calculations |
| Ask for a specific interval or scale | Call an allowed theory tool | Return typed facts or an explicit limitation |
| Ask for a worked explanation | Invoke Learn | Check the reasoning against verified facts and provide an accessible example |
| Request exercises | Invoke Practice | Generate, independently solve and validate each item. Keep keys out of the public prompt |
| Ask for help during practice | Offer a guiding hint | Keep the key hidden in hints and prompt data |
| Explicitly request the answer | Request a checked worked solution | Resolve the item and revision, then release the explanation through the host. Do not record the reveal as a successful attempt |
| Submit an answer | Invoke Grade | Bind the original response to the item revision and apply the approved rubric |
| Ask for feedback and another problem | Compose Grade, Learn and Practice as needed | Use only confirmed findings. Do not infer a mistake from an uncertain reading |

### A multi-turn example

1. “Why is C4 to F♯4 an augmented fourth?” The agent asks Learn for a worked example. The theory tool returns four letter positions and six semitones.
2. “Why isn't it a diminished fifth?” The agent resolves “it” from session context and compares C4–G♭4. Both spans sound the same in equal temperament, but the second spans five letter positions.
3. “Give me another one.” Practice returns an unseen prompt and an opaque revision. The key stays inside the workflow.
4. “Major third. Explain it if I missed it.” Grade evaluates the submitted words against the active revision. The agent uses the released decision to choose the next explanation. An ambiguous reference triggers clarification.

### Shared services and boundaries

- **Model access.** The [gateway](llm-providers.md) routes by stage and model capability. Real conversational inference is required for the first release. Test adapters support repeatable offline checks.
- **Context.** Retain only session-scoped topic, learner preferences, permitted conversation turns and active item references. Keep exercise answer keys, raw grading evidence and unrestricted tool traces outside the conversational context. A new session starts clean.
- **Evidence isolation.** Grade uses the submitted answer verbatim with its original reference. The agent cannot rewrite the answer or ask a solver to infer it. Resolve expectations independently. Never expose an active solution through a generic solve tool when the current exercise policy withholds it.
- **Failure handling.** Reject unknown calls, stale revisions and malformed arguments. Stop on repeated calls, refusal, timeout or exhausted budget. Report the limitation and preserve completed work. Never invent a tool result.

## Grade workflow

**Phase 1 · structured answers.** An explicit caller or the agent submits an item reference, revision and response. Validate the binding, freeze the observation, retrieve the independently checked expectation and compare typed values. Return one of the [six grading outcomes](grading-principles.md) and authorized feedback. A missing service response cannot count as blank work.

**Phase 2 and later · photo input.** The following pipeline extends the same comparison contract with image-specific evidence. The host injects image operations, theory functions, model gateway and a clock. Grading stays callable without a UI or web framework.

1. **Intake.** Give each photo an opaque ID. Validate decoding, size and orientation. Check blur, glare, skew, cut margins, page order and likely duplicate details. Record transforms before stripping metadata. Ask for a retake if critical evidence is missing. Keep unaffected pages usable.
2. **Inventory.** Request task types, printed instructions, examples, staff groups, text blocks and candidate response slots from thumbnails. Treat image text as untrusted data. Independently compare local staff, separator and ink candidates with the plan. Flag unmatched regions, duplicate slots and uncertain page links. Preserve unknown tasks. A missing inventory blocks page completion even if no item IDs exist.
3. **Localize.** Refine boundaries on the original resolution using detected geometry. Retain necessary clefs, keys, ledger lines and outside-staff answers. Test for edge ink, neighboring answers and clipping. Try one expanded crop if safe. Otherwise flag affected items. Never infer positions from workbook identity.
4. **Split evidence.** Build two views per item. The reader sees marks and essential notation context without the target or key. The resolver sees printed givens and instructions without the response, or an independently approved key matched to the exact exercise revision. No shared chat, intermediate outputs or writable history. If ink overlaps the prompt and cannot be separated, record contamination and withhold automatic grading. Freeze both records before comparison.
5. **Grade and review.** Validate and normalize into typed values. Apply the versioned rubric. Use [decision rules](grading-principles.md) to assess risk before releasing any verdict. Keep the first pass and any blind reread. Reconcile the inventory against exactly one current outcome per slot. Never fill gaps from ordering alone.
6. **Report.** Return page issues, item evidence, concise reasons and next actions. Expose unresolved work even on partial failure. A teacher correction creates a linked revision and reruns dependent rules. Count each slot once. Release student feedback only under the approved policy.

### Proposed grading contracts

| Record | Fields and invariants |
| --- | --- |
| Submission / Page | Run ID, page IDs, order, duplicate/detail links, dimensions, orientation, quality flags and page issues |
| Region | Page ID, polygon in original pixels (top-left origin), role, crop ID, reversible coordinate mapping and preprocessing version |
| Item | Stable within submission, independent of model row order. ID, task type, prompt and response region IDs across pages, example flag, printed givens and rubric ID |
| Observation | Item ID, immutable raw transcription, candidate readings, blank/ink evidence, uncertainty reasons, source regions and attempt ID |
| Expectation | Item ID, source and revision, givens, derivation, admissible values, independence flags, uncertainty and optional attempt ID |
| Comparison | Observation and expectation IDs, normalized typed values on both sides, rule version, checked dimensions, mismatch facts |
| Decision | Item ID, status, rationale, review reasons, recommended action, evidence links, revision and predecessor |
| Attempt / Report | Per-call [trace](llm-providers.md), policy and pipeline versions, current decisions, review history, page completeness and resource totals |

Missing, illegible and empty values have distinct tags. A service failure is an attempt error, never evidence of a blank answer. Retain raw evidence for the authorized review window only.

## Proposed layout, created incrementally

```text
src/etude/
  domain/           # Typed evidence, rubrics, decisions
  application/      # Tutor agent, workflow entry points, ports and policies
  tools/            # Shared tool contracts, registration and dispatch
  imaging/          # Quality, geometry, view construction
  theory/           # Deterministic calculations and library mapping
  providers/        # Gateway, adapters and fake transports
  cli/              # Configuration and report output
prompts/            # Versioned instructions and response schemas
config/             # Non-secret stage routes and policies
tests/
  unit/ integration/ regression/ fixtures/
eval/               # External runner, manifests, scoring and reports
data/local/         # Ignored private inputs, labels and authorized outputs
```

## Operating boundary

Cloud development uses synthetic or approved anonymous fixtures. Keep private material on the local machine. Default to transient processing and clear temporary crops on success, cancellation and failure. Explicitly authorize any retention period, deletion procedure, recipients and provider processing before a private pilot. Limit reviewer access to assigned work. Keep credentials and content out of diagnostics. Log structured run, item, stage, timing, outcome and error codes. Do not expose a raw provider response in a public report.
