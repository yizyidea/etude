# Etude · AI Music Theory Tutor

**Accepted scope.** Learn, Grade and Practice are peer capabilities. See the [learning loop](product-vision.md).

**Proposed design.** One tutor agent coordinates multiple workflows and shared tools in a modular monolith. The boxes below describe responsibilities within the application. They do not require separate deployments. Frameworks, providers, dependencies and persistent storage remain open.

## System architecture

```mermaid
flowchart TB
    Users["Students · Teachers · Families"] --> Entry["CLI · Future web and mobile clients"]
    Entry --> API["Application API"]
    subgraph Session["Application and orchestration"]
        API --> Context["Session context and permissions"]
        Context --> Agent["Etude Agent · intent and planning"]
        Agent --> Learn["Learn · guided dialogue"]
        Agent --> Grade["Grade · fixed workflow"]
        Agent --> Practice["Practice · exercise workflow"]
        API -->|Explicit grading request| Grade
    end
    Agent -->|Direct tool call| Registry
    Learn --> Registry
    Grade --> Registry
    Practice --> Registry
    subgraph Tools["Shared tools"]
        Registry["Tool registry · validation and dispatch"]
        Registry --> Theory["Theory engine"]
        Registry --> Images["Image processing"]
        Registry --> Render["Notation rendering"]
        Registry --> Search["Knowledge retrieval"]
        Registry --> Generate["Exercise generation"]
        Registry --> Review["Validation and review"]
    end
    Agent -.-> Gateway
    Learn -.-> Gateway
    Grade -.-> Gateway
    Practice -.-> Gateway
    subgraph Models["Model access"]
        Gateway["Unified LLM gateway · stage routing and budgets"]
        Gateway --> Adapters["Provider adapters"]
        Adapters --> Cloud["OpenAI · Gemini · Claude · Compatible endpoints"]
        Adapters --> Local["Local models · Offline mocks"]
    end
    subgraph Data["Logical data resources"]
        Knowledge[("Reviewed theory material")]
        Results[("Homework evidence and revisions")]
        History[("Optional learning history")]
        Settings[("Versioned prompts and routes")]
    end
    Search --> Knowledge
    Grade --> Results
    Context --> History
    Gateway --> Settings
```

Solid arrows show calls or resource access. Dashed arrows show model requests. Results return to the caller. All entry paths enforce the same permissions and budgets. A host can invoke Grade directly for a batch or CLI run without a conversational model.

## Agent, workflows and tools

The agent interprets a request, asks for missing information and selects a permitted action. A workflow owns its required steps, completion checks and failure handling. A tool performs one bounded operation. The application validates arguments and outputs against typed contracts and enforces a per-task tool allowlist, call limit and deadline.

| Capability | Execution path | Output and handoff |
| --- | --- | --- |
| Learn | Interpret the question and learner level, retrieve reviewed material when useful, calculate exact facts and optionally render notation. Check the explanation against those facts | Explanation, example and follow-up. Offer Practice on the same concept |
| Grade | Inventory responses, isolate evidence, resolve expectations, compare with a rubric and review risks | Evidence-linked report. The agent may explain a released decision but cannot change it or skip review |
| Practice | Select a topic and difficulty, generate an exercise, independently solve it and reject ambiguous or invalid items | Present the prompt separately from its key. Submit attempts to Grade using the exercise revision |

For example, a learner asks why C4 to F♯4 is an augmented fourth. Learn uses the theory engine to check four letter positions and six semitones. Practice can offer C4 to G♭4. Grade checks the new answer against the independently computed diminished fifth. A follow-up can then contrast the spellings.

### Shared services and boundaries

- **Model access.** A single agent can use different models for explanation, visual recognition and review. The [gateway](llm-providers.md) selects an adapter per stage. Exact calculations run locally. A single agent keeps context and budgets easier to trace than separate agents for each skill.
- **Knowledge and context.** Keep reviewed definitions and rubrics separate from student work. Start with session context. Persistent learning profiles require a separate decision on consent, retention and correction. Only confirmed findings can inform future recommendations.
- **Evidence isolation.** Pass each stage only the information it needs. Never send the tutoring conversation, prior feedback or hidden exercise key to the student-answer reader. Keep unresolved observations out of learner history.
- **Delivery.** Share domain operations across all three workflows. The proposed [first grading pilot](decisions/004-grading-pilot.md) can validate tools before dialogue, retrieval infrastructure or persistent memory are introduced.

## Grade workflow

A host calls `grade(submission, policy, services) -> report`. A CLI comes first. A batch job, REST endpoint, web or mobile client can later use the same application boundary. The domain imports no model SDK, image library, file reader or evaluation package. The host injects image operations, theory functions, model gateway and a clock. The workflow owns completion and budgets.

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
