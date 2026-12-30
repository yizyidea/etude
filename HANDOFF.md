# Handoff

- Updated 2026-12-30 06:08 UTC by Codex (GPT-6), Architecture & Planning
- Branch `codex/phase-1-task-002-planning` based on verified main `c56d13b59798ac466d506ece5f093894cfd30540`

## Goal
Start [Task 002 · Tutor tool calling](docs/tasks/002-tutor-tool-calling.md) in a new Development Session. Use the planning commit containing this handoff as the review base.

## Progress
- [Task 001 accepted](docs/reviews/task-001-acceptance.md) at `701057c`. PRs #1 and #2 merged in order. Main has the same tree as the accepted head.
- Fresh offline locked sync on main passed 51 tests, Ruff lint and format, strict mypy, interval example and diff checks.
- Task 002 is planned only. No paid requests were made during planning.

## Locked decisions
- [Decisions 006–015](docs/DECISIONS.md) govern. A single conversational Tutor Agent uses checked music21 facts. Etude owns grading, tool permissions and answer release.
- [ADR 015](docs/decisions/015-task-002.md) approves a provider-neutral gateway, two offline adapters and OpenAI as the first live provider. Synthetic text only. Explicit live opt-in, USD 0.50 per run and USD 5.00 total for Task 002 across all sessions. No fallback or private data.
- Web Playground, notation and additional topics remain Phase 1 goals outside Task 002.

## Uncommitted work and blockers
- Planning documentation only. Specific model and new dependencies require owner confirmation. Offline work can proceed independently.
- CR-003 stays separate. Resolve impossible interval label feedback before learner-facing interval grading.

## Next steps
1. Read AGENTS.md and the brief. Verify the planning base. Create or resume `codex/phase-1-task-002` and record the starting SHA.
2. Build the offline gateway and host checks. Discuss adapter dependencies and real model choice with the owner before the corresponding work.
3. Verify AC-01 through AC-13, report live spending and hand off the exact head for independent review.
