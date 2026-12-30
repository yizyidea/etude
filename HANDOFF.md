# Handoff

- Updated 2026-12-30 06:31 UTC by Codex (GPT-6), branch `codex/phase-1-task-002`

## Goal
Implement [Task 002](docs/tasks/002-tutor-tool-calling.md) Stage A only.

## Progress
- Verified clean planning base `410926785742ae57f3a869a66a64b99412ae65a3` and reproduced 51 passing tests with .venv/bin/uv offline.
- Session tutor, two offline envelopes and demo pass 112 tests including baseline.

## Locked decisions
- ADR 015. No live requests, probes, scheduled runs, keys or spending until explicit owner credit confirmation. Separate model approval and opt-in required. No fallback. CR-003 stays deferred.

## Uncommitted work and blockers
- Tutor, mocks, example and tests ready for commit. SDK and model proposals pending. No offline blocker.

## Next steps
1. Implement OpenAI adapter and spending tests.
2. Run offline checks and prepare independent review.
