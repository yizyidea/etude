# Working on Etude

These rules are the **single source of truth** for every AI agent and developer working in this repository (Antigravity, OpenAI Codex / ChatGPT Cloud, Claude Code, Gemini CLI, etc.).

Tool-specific entry files (`CLAUDE.md`, `GEMINI.md`, `.agents/rules/`) must only point here—do not duplicate or fork these rules.

## Project scope

Etude is an **AI Music Theory Tutor** with three core capabilities.
1. **Learn** through explanations, examples and follow-up questions.
2. **Grade** music theory homework with evidence and review.
3. **Practice** with checked exercises based on a chosen topic, homework or confirmed mistakes.

Keep all three independently accessible. The proposed grading pilot is one delivery milestone. See [system architecture](docs/ARCHITECTURE.md) for the agent, workflows and shared tools.

Keep designs minimal and aligned with this scope. Discuss significant additions with the user first.

## Start of session

1. Read `HANDOFF.md` first to understand the active branch, current progress, decisions, and next step.
2. Check `git status` and the current branch before editing files.
3. Read `docs/ARCHITECTURE.md` or `docs/DECISIONS.md` only when relevant to the task.

## Handoff rules (critical)

- Update `HANDOFF.md` whenever you finish a meaningful step, hit a blocker, approach a quota/token limit, or prepare to hand off to another agent/model.
- **Overwrite in place—do NOT append history.** Keep `HANDOFF.md` strictly **<= 100 lines**.
- Include only:
  - Updated timestamp, agent/model, and active branch
  - Current goal
  - Current progress (short bullets; remove details already captured in `git log`)
  - Locked decisions that the next agent must not reopen
  - Modified/uncommitted files and known blockers/errors
  - Next 1–3 concrete steps
- Permanent architecture/product decisions belong in `docs/DECISIONS.md`, not in `HANDOFF.md`.

## Git & multi-agent collaboration

- Work on a dedicated branch per task/agent (e.g., `codex/<topic>`, `agy/<topic>`, `claude/<topic>`). Do not push directly to `main` when working concurrently.
- Keep commits small, focused, and easy to review.
- Do not modify files outside the task scope or revert another agent's work without confirmation.

## Privacy, secrets & local-vs-cloud boundary

- **Never commit** API keys, `.env` files, credentials, real student homework photos, or personally identifiable information.
- Store real/private samples strictly under `data/local/` (git-ignored).
- Keep `tests/fixtures/` small, anonymized or synthetic, and safe to run in cloud sandboxes (e.g., Codex Cloud).
- Clearly label any command or task that requires local-only assets or paid API keys.

## Engineering & decision guardrails

- Discuss significant technical choices (tech stack, frameworks, LLM providers, storage schema, paid APIs, new dependencies) with the user before implementing. Present options, tradeoffs, and a recommendation.
- Separate facts/observations from assumptions and proposals.
- Before finishing work: review changed files, run relevant offline checks/tests (once configured), note any failures or limitations honestly, and update `HANDOFF.md`.

## Grading project rules

- Communicate with the project owner in Chinese. Write code, comments and engineering documentation in English.
- Read [research findings](docs/research-summary.md) before extending grading. Egg Hunt is read-only. Reimplement supported findings without importing experiment code, paths, environments or worksheet templates.
- Keep grading callable without a UI or web server. Route model work through provider-neutral contracts from the first slice. Never depend on Codex CLI or a personal subscription for runtime.
- Freeze observations with source regions before comparison. Resolve expectations independently. Prefer deterministic, task-specific theory rules. Preserve ambiguous, blank, illegible and unsupported outcomes per [grading principles](docs/grading-principles.md).
- Keep evaluation labels outside inference and grading. Report coverage and uncertain-reference decisions alongside accuracy. Treat research scores as historical observations only.
- Record significant proposals in `docs/decisions/` and link them from [the register](docs/DECISIONS.md). Only mark decisions accepted after explicit agreement. Do not enable paid services or deploy externally without approval.

## Phase 1 development

Install uv (tested with 0.14.0). From the repository root, run `uv sync --locked`
to provision Python 3.12 and install the locked dependencies in `.venv`.
Initial setup may download Python and packages. Run these checks offline
after setup. Both examples use synthetic inputs and need no credentials.

```sh
uv run --offline --frozen pytest -q
uv run --offline --frozen ruff check .
uv run --offline --frozen ruff format --check .
uv run --offline --frozen mypy --strict src/etude
uv run --offline --frozen python -m etude.examples.interval
uv run --offline --frozen python -m etude.examples.tutor
git diff --check
```

Check relative links when editing documentation.
