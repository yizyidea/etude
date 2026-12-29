# Decisions Log

Permanent product and technical decisions live here (newest at the bottom or top—keep entries short). Active task state lives in [`../HANDOFF.md`](../HANDOFF.md).

## 2026-12-28 · 001 · Separate `etude` from `egg-hunt`

- **Decision:** Create a standalone local repository at `/Users/justin/Projects/etude` for real development. Keep `/Users/justin/Projects/egg-hunt` (including `egg001`) strictly as an idea discovery and experiment archive.
- **Reason:** Keeps exploratory notes, old experiments, and local worksheet photos out of the production codebase.

## 2026-12-28 · 002 · Project name `Etude` (decoupled from product branding)

- **Decision:** Use `etude` as the local directory and internal project name. Defer public product branding until closer to launch.
- **Reason:** `Etude` literally means "study/practice" and fits the project's purpose cleanly, even though the bare name is crowded in public app stores.

## 2026-12-28 · 003 · Single-source-of-truth multi-agent rules

- **Decision:** Use `AGENTS.md` for lasting rules, `HANDOFF.md` for overwrite-only state (<= 100 lines), and thin pointer files (`CLAUDE.md`, `GEMINI.md`, `.agents/rules/`) for tool discovery.
- **Reason:** Allows Antigravity, OpenAI Codex / ChatGPT Cloud, Claude Code, and Gemini CLI to share one repository without diverging rules or bloating context.
