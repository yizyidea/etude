# Handoff

- Updated 2026-12-30 06:36 UTC by Codex (GPT-6)
- Branch `codex/phase-1-task-002`
- Review base `410926785742ae57f3a869a66a64b99412ae65a3`

## Goal
Independent offline review of [Task 002](docs/tasks/002-tutor-tool-calling.md) Stage A. Full acceptance remains open.

## Progress
- Reproduced 51 baseline tests. Final offline checks passed 151 tests, Ruff lint and format, strict mypy, both examples and diff checks.
- See [Stage A evidence](docs/reviews/task-002-stage-a.md). AC-03 and AC-13 NOT VERIFIED. Zero real requests, USD 0 spent and USD 0 reserved.
- Use .venv/bin/uv if uv is missing from PATH on this machine.

## Locked decisions
- [ADR 015](docs/decisions/015-task-002.md) governs. Owner selected `gpt-5.4-mini-2026-03-17`. No new SDK or dependencies.
- No real API calls, probes, credential checks, key requests or scheduled tests until explicit owner confirmation of credit receipt. Separate live opt-in required. No fallback.
- Synthetic scenarios only. USD 0.50 per entire run and USD 5.00 across development and review. All USD 5.00 remains on hold.
- Keep Task 001 theory and grading unchanged. CR-003 remains with Architecture.

## Uncommitted work and blockers
- No pending implementation edits. Live transport is intentionally unwired. Input accounting and shared ledger readiness require Stage B verification.

## Next steps
1. Review the development head against the planning base offline. Do not merge.
2. After explicit credit confirmation, recheck rates, bounds and shared ledger. Connect a no-retry transport only behind the approved live controls.
3. Verify AC-03 and AC-13 with the selected real model and record claims, usage and spend.
