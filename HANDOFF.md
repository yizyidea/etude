# Handoff

> **Overwrite-only snapshot (strictly <= 100 lines).** Do NOT append history logs. Code history lives in `git log`; permanent decisions live in `docs/DECISIONS.md`.

- **Updated:** 2026-12-28
- **By:** Antigravity (initial scaffold)
- **Branch:** `main` (uncommitted initial scaffold)

## Current goal

Set up the local `etude` repository for multi-agent development (Antigravity, ChatGPT/Codex Cloud, Claude Code, Gemini CLI) and align on the first technical milestone.

## Progress

- Created initial multi-agent project skeleton (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `HANDOFF.md`, `README.md`, `docs/`, `src/`, `tests/fixtures/`, `data/local/`).
- Configured `.gitignore` to keep `.env`, dependencies, build artifacts, and `data/local/*` out of Git.
- Initialized local Git repository on `main` (no remote yet, no initial commit yet).

## Locked decisions

- Local project/repo name is `etude` (public product name TBD).
- Core v0 scope: **learn music theory**, **grade homework**, **generate new practice questions from homework**.
- `egg-hunt` remains a separate idea/discovery archive; do not mix exploration code or real student images into this repo.

## Uncommitted files / blockers

- Initial scaffold files have not been committed or pushed to a private GitHub remote yet.
- Tech stack, LLM provider, and test commands are not yet selected.

## Next steps

1. Make the initial commit on `main` and push to a private GitHub repository (if sharing with Codex Cloud / other machines).
2. Decide v0 tech stack and first vertical slice (e.g., interval/theory learning, homework grading, or practice generation).
3. Add standard offline `setup`, `test`, and `lint` commands to `README.md` and `AGENTS.md`.
