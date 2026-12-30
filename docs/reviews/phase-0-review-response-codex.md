# Phase 0 architecture review response

[AGY review](phase-0-architecture-review-agy.md) at `4293bf1` · [Design baseline](https://github.com/yizyidea/etude/tree/a6e5479) · 2026-12-30

**Owner decisions · 2026-12-30.** [ADR 006](../decisions/006-conversational-tutor.md) confirms free conversation and follow-ups from the first release. One Tutor Agent chooses tools and workflows. The multi-topic scope and music21 runtime remain in effect. The initial topic matrix, concrete model and authorization for live access remain open.

**Delivery.** Test real dialogue in Phase 1 alongside offline contract checks. Keep grading deterministic and independently callable. Evaluate photo recognition separately after the structured-answer release.

## Finding-by-finding response

IDs and priorities refer to AGY's report. “Agree” records my assessment only. Timing below identifies when each check matters.

### AGY-01 · P0 · Partly agree, retain the Tutor Agent from Phase 1

My earlier agreement assumed that users would explicitly select a mode. The owner now requires natural follow-ups and transitions such as “Why?” and “Give me another one” without mode selection. A conversational agent must choose when to answer, clarify, call a tool or start a workflow. Deferring that choice would leave a core release requirement untested.

Keep AGY's direct typed entry points and deterministic workflow checks. Use a small allowlist with host-side validation and budgets. Defer a general dynamic registry, separate planner and multiple agents. Compare the dialogue path with direct calls on the same examples. Measure mistaken routing, unnecessary calls, lost context and latency.

### AGY-02 · P0 · Agree

Define the learner-facing contracts before implementation. Learn takes a topic or pitch pair, level and explanation mode. Return structured facts, checked explanation steps, a text-accessible example and a follow-up. Practice returns an opaque ID, revision, skill and public prompt. Keep its answer and variants in a separate internal record. Serialize the public projection explicitly. Check that neither answer fields nor answer-bearing hints escape. Inject contradictory facts into fixtures. Template checks provide no guarantee about unrestricted generated prose.

### AGY-03 · P0 · Agree on a usable first release across multiple topics

The owner confirmed a multi-topic Phase 1. Keep the three workflows independently accessible. Intervals, key signatures, scales and chord inversions are candidate topics. For example, a student could explore why two intervals sound alike but have different names, then switch to spelling a major scale without uploading homework.

| Capability | Proposed Phase 1 behavior |
| --- | --- |
| Learn | Accept questions across topics. Check computable claims with music21. Use an approved real model for explanations and contextual follow-ups. |
| Practice | Generate exercises by skill and difficulty. Validate the key independently before presenting a checked exercise. Keep unverified drafts out of scored practice. |
| Grade | Compare structured attempts using task-specific rubrics. Return Unsupported for uncovered tasks and Needs Review for insufficient evidence. Preserve all six outcomes. |

Track coverage by topic and workflow so that explaining a concept never implies automatic scoring support. Keep test adapters for contract checks. Live calls and photo processing require separate decisions.

### AGY-04 · P0 · Agree on corrections, qualify causal claims

Use the recount below before setting any vision baseline. My earlier summary understated the dependence on the supplementary close-up and omitted the two Q9 failures. Correct the research summary after approval. Separate measured outcomes from explanations that need controlled comparisons. These corrections affect vision pilot design and need not block offline tutoring across topics.

### AGY-05 · P1 · Disagree with replacing music21 in Phase 1

The owner selected music21 as the primary runtime theory library. Reusing it across topics reduces the amount of theory code Etude must implement and maintain. Keep library types inside an adapter. Expose typed facts to Learn, Practice and Grade. Etude decides which facts matter for a task, including spelling, direction, octave, inversion and permitted aliases.

The archival wrapper reported three exceptions and one mismatch in 2,161 pitch pairs. Reproduce those cases against a pinned library version and compare with independently reviewed examples. Test each supported topic against references independent of the production calculation. Round trips through the same library can reproduce the same error. Add a focused custom calculation only for a demonstrated gap, with a regression test. Withhold a verdict when a required fact cannot be established.

### AGY-06 · P1 · Agree on incremental delivery

Retain a thin ModelPort, stage-to-profile configuration, explicit capabilities, typed results and failures, local validation, redacted traces and limits. Test two different fake envelopes and model swaps without editing workflows. Verify rejection before dispatch for disallowed data, including alternate routes. No live fallback by default. The baseline YAML was illustrative. Delay file formats, probes and billing machinery. Require cost bounds and approved destinations before paid calls. Two fakes prove interface behavior only. Include a real model in Phase 1 dialogue evaluation. Require validated action calls, correlated public results and a safe stop on refusal. Keep LiteLLM and Pydantic AI unselected pending a demonstrated need and equivalent contract tests.

### AGY-07 · P1 · Agree for vision

Keep ambiguous drawn chords under human review. Two reads can share an error. Preserve clef, key, accidental scope and ledger lines when relevant, while keeping the target hidden. Missing or conflicting context blocks a verdict. Compare review with no review by task using errors caught, additional correct decisions referred, shared errors, unresolved releases, cost and teacher minutes. The two extra referrals in 009 show a workload cost. They do not show that referring a disagreement was unsafe.

### AGY-08 · P1 · Agree with the stronger test

The baseline already mentions response slots and unmatched regions. Make completeness explicit at both block and slot levels. Reconcile stable IDs and locations against independent anchors. Test a dropped cell, a duplicate replacing a missing cell at the same count, a missing text answer and an unverifiable freeform block. Preserve valid partial results and show a block warning even when no missing item ID can be assigned.

### AGY-09 · P1 · Agree on controls, defer provider terms to owner approval

Treat worksheet content as untrusted data. Restrict access before dispatch, disable unapproved fallback, inspect visible identifiers as well as metadata, and block export if redaction would remove essential evidence. Require explicit authorization and documented retention, training, deletion and access terms before real student material leaves the device. Recommend local-only handling until those terms are approved. Zero retention is a proposed vendor condition requiring separate confirmation.

Test that embedded instructions cannot change a rubric, trigger a tool or authorize a grade. The expected outcome depends on the evidence. Ambiguous marks can merit review. Forcing “Incorrect” in every injection fixture would violate the six-outcome policy.

### AGY-10 · P1 · Agree on rubrics, defer rendering

Version required dimensions, accepted aliases and supported conventions. For a numeric count, explicit zero can be correct for A minor and incorrect for D major. A missing numeric response is unanswered. An empty staff where no symbols are required can be ambiguous without a completion convention. Test each case. Preserve major/minor case, spelling, octave and cadence granularity. Confirm family-only and subtype questions yield different comparisons. Start with typed pitches and a readable text representation. Staff display is recommended for Phase 1. Keep the rendering choice open.

### AGY-11 · P2 · Partly agree

Propose Python 3.12, uv, frozen dataclasses, Pydantic v2 at external boundaries, pytest, Ruff and mypy. Include music21 in the Phase 1 runtime. Keep imaging and vendor SDKs optional. Measure installation and startup costs in the base environment. Test base installation in a clean environment and offline execution without network access or vendor SDKs. A fully offline installation also requires prepositioned packages. No installation was attempted for this review.

### AGY-12 · P2 · Agree, move tutor checks into Phase 1

Measure fact contradictions, hint leakage, solvability, key correctness and skill alignment from the first slice. Separately measure learner transfer on unseen items after a lesson against an initial baseline. Automated fixtures cannot establish learning gains. The original protocol already groups by worksheet and includes paired perturbations. Add student and workbook grouping, clef/key changes and label uncertainty. Three publishers would be a useful diversity target, insufficient alone for a generalization claim. Choose sample size from precision needs and independent clusters. Report raw counts when there are too few clusters for meaningful intervals.

### AGY-13 · P2 · Agree on measurement, reserve targets

Separate cold CLI startup, warm computation, interactive upload latency and batch throughput. Measure p50/p95, cost, failure rate and actual cached usage when available. Compare serial and bounded concurrency under the same quota. The proposed 100 ms, 5 s and 15 s thresholds and the abandonment claim lack user or deployment evidence. Treat them as hypotheses. Preserve isolation and retention rules when testing prompt reuse. Cancellation and retries should reuse completed work only within an authorized run and revision. Do not assume caching guarantees a charge will never recur.

### AGY-14 · P3 · Agree

Continue creating directories with their first consumer. Keep versioned prompts close to the owning adapter or stage. Avoid a config parser until real routing needs it. Check the first implementation diff for unused scaffolding.

## Independent check of the archival evidence

Read-only recount of Egg-001, without model calls, image processing or execution of experiment scripts. Joined 009 decisions to 008.1 visual references by group, question and position. All 225 matched once. For the ordinary review column, use initial Q4 decisions and final decisions elsewhere, following 009 audit logic. The same 214 verifiable and 11 unclear references apply to each row.

| Stage | Agreement among verifiable automatic grades | False accepts / rejects | All referrals | Unclear references automatically graded |
| --- | --- | --- | --- | --- |
| Initial | 209/213 | 2 / 2 | 2/225 | 10/11 |
| Ordinary review | 207/208 | 0 / 1 | 7/225 | 10/11 |
| With one extra close-up | 207/208 | 0 / 1 | 8/225 | 9/11 |

- **Denominators.** The archival README says 212 initial verifiable automatic decisions. The records give 213. The close-up added one unclear referral without changing verifiable accuracy. All seven unclear Q5 chords were graded, three correct labels and four incorrect labels with unknown truth. The experiment did not run a Q5 reread in 009, so this measures the policy's blind spot.
- **Review changes.** Ordinary review referred three initial errors and two initially accurate decisions. On Q9 items 7 and 8 the student and full-page solver both gave a minor second where the reference and pitch reread support a major second. Handwriting was visible. Causation requires varying handwriting while holding printed notation fixed. The remaining false rejection involved cadence granularity.
- **Transcription.** Among 207 matching automatic verdicts, 22 observation strings differed literally from the reference. Nine still differed after lowercasing and removing spaces for diagnostic counting only. The 009 normalizer expands B64 and D64 to major forms. The three abbreviated readings require inspection against ink and convention before calling them transcription errors. Case folding would destroy meaningful interval distinctions.
- **Scope.** Four repeated page numbers give ten distinct numbered pages across fourteen full-page images from one workbook. Q5 item 9 has a group-specific override. The chord rule compares spelled names and bass without absolute octave matching. The staff count check cannot certify crop usability. The 008.4 crop result cannot be transferred to 009 without a new audit.
- **Usage.** The 25 saved calls total 334.37 seconds, 362,754 input tokens, zero reported cached input and 6,530 output tokens. The logs do not establish why caching was absent. The historical price scenario gives $1.004835 for the full run. Neither that price nor the 340.57-second batch time establishes current single-page performance.

## Seven owner decisions

| Choice | Decision or recommendation | Status or timing |
| --- | --- | --- |
| 1. Orchestration | One Tutor Agent chooses tools and workflows. Preserve direct calls | Owner confirmed for Phase 1 |
| 2. First slice | Multi-topic conversational Learn, Grade and Practice | Owner confirmed breadth. Select topics and task coverage before implementation |
| 3. Model boundary | Multi-LLM gateway, real dialogue and offline test adapters | Architecture confirmed. Choose model and authorize access separately |
| 4. Theory | music21 behind an Etude interface, with Etude-owned rubrics | Owner confirmed music21 |
| 5. Teaching | Direct explanations in Learn, hints first in Practice, explicit reveal. Use a versioned rubric for each supported task without an exam-board claim. Keep terminology localizable and confirm bilingual demand | Before lesson content |
| 6. Evidence and privacy | Approve qualified research corrections separately. Keep private material local. Decide vendor terms before any external pilot | Before revising research or exporting private data |
| 7. Tooling | Proposed Python tooling in AGY-11, with music21 in the runtime | Before setup |

**Proposed exit check.** Exercise multiple topics across all three workflows. Report results by topic and task. For each supported task, check explanations against reviewed facts, validate seeded practice keys independently and test correct, incorrect and blank responses. Include cases outside the grading scope and test all six outcomes across the suite. Keep the four archival pitch cases as targeted regressions. Require no known wrong keys, leaked keys or missed contradictions in the frozen fixtures. Verify both fake adapters and offline workflow execution with music21 installed. Separately pass the [real multi-turn release checks](../roadmap.md#release-checks) with an approved model. Measure learning transfer and vision quality separately.
