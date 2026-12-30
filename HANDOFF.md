# Handoff

- Updated 2026-12-30 04:52:23 UTC by Codex (GPT-6)
- Branch `codex/phase-0-review-response`

## Goal
Prepare the [Phase 1 conversational tutor](docs/roadmap.md) for implementation planning.

## Progress
- [ADR 006](docs/decisions/006-conversational-tutor.md) records the owner decision. The system diagram and [AGY response](docs/reviews/phase-0-review-response-codex.md) reflect it.
- Real multi-turn evaluation and offline workflow tests are separate release checks.

## Locked decisions
- Decisions 010–013 cover [teaching defaults](docs/product-vision.md#teaching-behavior), real LLM dialogue, a lightweight Web Playground and parallel teaching and grading milestones. [Long-term questions](docs/product-vision.md#long-term-questions) are deferred.
- A single natural-language conversation covers Learn, Grade and Practice without mode selection (decision 009).
- Use general Western music theory across all three capabilities, independent of any textbook or exam syllabus (decision 008).
- Students are the primary users. Parents and teachers support them through the same core engine (decision 007).
- One Tutor Agent handles free conversation, follow-ups and tool or workflow selection from Phase 1.
- Learn, Grade and Practice remain independently callable across multiple topics. Use music21 for theory calculations and Etude rules for grading.
- Enforce permissions and budgets in the host. Use provider-neutral model access. Keep assessment evidence independent and private samples local.
- Phase 1 grades structured attempts. Photo grading follows later.

## Uncommitted work and blockers
- Decisions 007–013 are documented. No live service enabled, dependencies installed or application code changed.
- Topic coverage, web and notation tooling, remaining development tools and model access are open.

## Next steps
1. Confirm topic and grading coverage and propose web and notation tooling for owner review.
2. Select tooling and an approved real inference route with data and spending limits.
3. Implement on a dedicated branch after approval. Verify both direct workflows and multi-turn dialogue.
