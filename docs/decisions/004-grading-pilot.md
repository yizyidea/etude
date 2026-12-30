# ADR 004 · First grading pilot

**Status: partially superseded on 2026-12-30.** [ADR 006](006-conversational-tutor.md) replaces the grading-first sequence and confirms music21. The remaining options below concern a future grading pilot.

## Original proposal

The research shows promising transcription on familiar pages, incomplete crop protection and uncertain references receiving grades. Prioritize observable errors and a short path to a teacher-reviewed result.

| Decision | Recommendation and cost | Alternative and tradeoff |
| --- | --- | --- |
| First task | Teacher-reviewed interval naming from printed pitch pairs. Small rubric isolates handwriting from solving. Limited coverage | Directed note completion exercises more geometry early but mixes printed and pencil notes |
| Execution | Modular monolith, fixed stages and CLI. Easy replay, explicit completion, no interactive review UI yet | Model-led loop handles varied requests but complicates budgets and omission detection. Web first improves usability with extra deployment work |
| Language and tools | Python 3.12, uv lockfile, typed dataclasses, Pydantic at external boundaries, mypy, Ruff and pytest. Direct path to the trial libraries, extra validation tooling | TypeScript with strict checking shares web types but needs equivalent theory and imaging validation. Standard-library Python reduces dependencies with more manual validation |
| Imaging | OpenCV with NumPy for geometry plus model layout. More boundary checks and tuning | Whole-page vision is simpler but less precise to audit. Local-only recognition failed on new scales |
| Theory | Wrap music21 behind typed operations and verify against independently derived examples. Limit unsupported edge cases | A small custom interval calculator minimizes dependencies but adds maintenance as tasks expand |
| Model integration | Own a thin gateway and adapter tests. Two fakes first, then compare two approved vision APIs on identical synthetic input. Per-adapter maintenance | A unified third-party gateway reduces adapter work but adds a dependency and may hide capability or usage differences. Local inference limits data transfer but needs hardware evaluation |
| Data and reports | In-memory evidence and explicit local JSON export for synthetic cases. No private retention by default. Limited resume support | SQLite supports recovery and audit history but needs migration, access and deletion policies |
| Review and release | Require teacher confirmation in the pilot and one bounded blind reread for recoverable risk. Higher human effort | Reviewing every item twice costs more and can repeat the same error. Unattended grading lacks independent validation |

## Approval sequence

1. **Before Phase 1** confirm the task, CLI workflow, language, tools, imaging and theory dependencies, offline gateway and report format. No live provider needed.
2. **Before live comparisons** choose providers, model revisions, authorized data classes, fallback destinations, per-run spend and latency ceilings. Candidates include OpenAI, Gemini, Claude and compatible endpoints. No comparative evidence currently favors a vendor.
3. **Before private use** decide consent, access, retention, teacher rubric and release authority. Set the [evaluation gates](../evaluation.md) before inspecting holdout predictions.

Use the [current roadmap](../roadmap.md) for sequencing. Revisit the stack if installation, portability or correctness tests fail.
