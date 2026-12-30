# Handoff

- Updated 2026-12-30 05:47 UTC by Codex (GPT-6)
- Branch `codex/phase-1-task-001`, initial review at `e2197a5`

## Goal
Re-review [Task 001](docs/tasks/001-bootstrap-and-shared-facts.md) fixes for CR-001, CR-002 and CR-004.

## Progress
- CR-001/002 share a check against fresh `measure` results from the prompt. If a key is missing, inconsistent or unverifiable, comparison returns Needs Review with the original submission and solution release raises IntervalError.
- CR-004 covers spelling and octave boundaries, unsupported spans, invalid revisions, empty text and the distinction between "blank" and Mark.BLANK.
- Before the fix, the expanded suite reproduced failures in nine cases. After the fix, all 51 passed.
- Offline `uv sync --locked`, README checks (pytest, Ruff, strict mypy, interval example), Ruff format check and `git diff --check` passed. The example still counted one correct attempt after solution release.

## Locked decisions
- [006–014](docs/DECISIONS.md) apply. Keep music21 behind the adapter and exercise keys private.
- CR-003 deferred to Architecture & Planning. P3, M5 and m1 still receive Incorrect under the current rubric.

## Uncommitted work and blockers
- No unrelated changes or known blockers. Use `.venv/bin/uv` if uv is missing from PATH.

## Next steps
1. Independently review `git diff e2197a5...HEAD` and rerun the offline checks.
2. Verify damaged keys cannot produce a verdict or release a solution. Report findings by review ID.
