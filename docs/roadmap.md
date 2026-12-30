# Proposed delivery sequence

Learn, Grade and Practice are the three core capabilities of the AI Music Theory Tutor. This proposed sequence starts with Grade to exercise the shared theory engine. The order remains open.

## Tutor milestones

- **Learn** — Answer a standalone interval question and a follow-up using verified theory facts. Check explanations and notation against the calculation, then test transfer to a new example.
- **Practice** — Generate a requested interval exercise without prior homework. Verify its key independently, keep it hidden from the reader and route the attempt to Grade.
- **Integration** — Start from a confirmed error, explain it, offer a related exercise and grade the retry. Verify that uncertain readings never trigger remediation.

## Grading pilot and release

Each phase ends with a review of evidence before expanding scope.

| Phase | Deliverable | Exit check |
| --- | --- | --- |
| 0 · Design | Research transfer, contracts and [decision shortlist](decisions/004-grading-pilot.md) | Owner confirms first scope, stack and operating boundaries |
| 1 · Runnable offline slice | CLI accepts a synthetic worksheet image with printed note pairs and handwritten interval labels. Two fake adapters supply layout and readings. Local code crops, resolves, grades and emits an evidence-linked JSON report | Offline unit, integration and regression tests cover all six outcomes, route swaps, partial failure, duplicate slots, wrong spellings and no key leakage. This verifies plumbing only |
| 2 · Real vision on synthetic pages | With authorization, connect two independent vision backends. Detect slots on unseen synthetic layouts without fixed page coordinates. Compare full-page context and guarded crops | Reproducible paired benchmark with measured detection, contamination, verdicts, latency and cost. Inspect every silent omission or unsupported automatic grade |
| 3 · Teacher-assisted pilot | After privacy approval, test new private photos and multiple pages. Add correction and retake workflow. Compare direct reading with selective review | Blind teacher labels, locked thresholds, review time and unclear-reference audit. No automatic student publication |
| 4 · Broader grading | Add directed completion, signatures, scales, chords and cross-page analysis one rubric at a time. Require independent keys or validated derivations | Each task passes its own holdout and existing regressions. Unsupported tasks stay explicit |
| 5 · Product release | Choose a delivery surface based on pilot use. Add access controls, deletion, monitoring, rollback and cost limits. Integrate the three tutor milestones above | Verify permissions, deletion, recovery, model drift checks, teacher approval and independent solution of generated exercises before rollout |

No implementation, paid calls or external deployment are part of Phase 0.
