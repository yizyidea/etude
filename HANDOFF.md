# Handoff

- Updated 2026-12-30 04:43 UTC by Codex (GPT-6)
- Branch `codex/phase-0-review-response`

## Goal
Prepare the [Phase 1 conversational tutor](docs/roadmap.md) for implementation planning.

## Progress
- [ADR 006](docs/decisions/006-conversational-tutor.md) records the owner decision. The system diagram and [AGY response](docs/reviews/phase-0-review-response-codex.md) reflect it.
- Real multi-turn evaluation and offline workflow tests are separate release checks.

## Locked decisions
- One Tutor Agent handles free conversation, follow-ups and tool or workflow selection from Phase 1.
- Learn, Grade and Practice remain independently callable across multiple topics. Use music21 for theory calculations and Etude rules for grading.
- Enforce permissions and budgets in the host. Use provider-neutral model access. Keep assessment evidence independent and private samples local.
- Phase 1 grades structured attempts. Photo grading follows later.

## Uncommitted work and blockers
- Documentation only. No live service enabled, dependencies installed or application code changed.
- Topic coverage, teaching defaults, first interface, remaining tooling and model access are open.

## Next steps
1. Confirm topic and grading coverage, pedagogy defaults and interface with the owner.
2. Select tooling and an approved real inference route with data and spending limits.
3. Implement on a dedicated branch after approval. Verify both direct workflows and multi-turn dialogue.
