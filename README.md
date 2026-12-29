# Etude

Local-first project for **learning music theory**, **grading homework**, and **generating targeted practice questions from homework**.

- **Scope (v0):** Learn music theory · Grade homework · Generate new practice items from homework.
- **Naming note:** `Etude` is the internal project/repository name. The public product name can be decided later.
- **Collaboration model:** Designed to be shared across multiple AI coding agents (e.g., Antigravity, OpenAI Codex / ChatGPT Cloud, Claude Code, Gemini CLI) with this Git repository as the single source of truth.

## Key files

| File | Purpose |
| --- | --- |
| [`AGENTS.md`](AGENTS.md) | Primary instructions for all AI agents (single source of truth) |
| [`HANDOFF.md`](HANDOFF.md) | Short overwrite-only snapshot for cross-agent handoffs (<= 100 lines) |
| [`CLAUDE.md`](CLAUDE.md) | Thin pointer to `AGENTS.md` and `HANDOFF.md` for Claude Code |
| [`GEMINI.md`](GEMINI.md) | Thin pointer to `AGENTS.md` and `HANDOFF.md` for Gemini CLI |
| [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) | Provisional architecture and local-vs-cloud boundaries |
| [`docs/DECISIONS.md`](docs/DECISIONS.md) | Recorded product and technical decisions (ADR-style log) |

## Repository layout

```text
etude/
├── AGENTS.md           # Single source of truth for agent rules
├── HANDOFF.md          # Current state snapshot (overwrite, <= 100 lines)
├── CLAUDE.md           # Pointer for Claude Code
├── GEMINI.md           # Pointer for Gemini CLI
├── docs/
│   ├── ARCHITECTURE.md
│   └── DECISIONS.md
├── src/                # Application code (language/stack TBD)
├── tests/
│   └── fixtures/       # Small anonymized/synthetic test fixtures (safe for Cloud)
└── data/
    └── local/          # Git-ignored local-only files (real worksheets, private data)
```

## Setup & verification

Tech stack is not yet selected. Once chosen, add standard `setup`, `test`, and `lint` commands here and in `AGENTS.md`. Core tests should run offline using `tests/fixtures/` without private images or paid API keys.

## Git workflow

- Keep `main` clean. Do work on short-lived branches such as `codex/<topic>`, `agy/<topic>`, or `claude/<topic>` and merge via PR.
- Before ending a session or switching tools/models, update `HANDOFF.md` (overwrite, keep under 100 lines).
