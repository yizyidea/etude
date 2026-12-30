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

## Status and new records

Entries 001–003 are accepted. New ADRs live in [decisions/](decisions/). Record status, context, alternatives, consequences and approval date. Supersede a prior choice explicitly and preserve its rationale.

- **Required by the Phase 0 brief** — Support multiple providers and models from the first slice. Preserve original observations, independent expectations and six grading outcomes. Keep evaluation truth outside grading and the engine independent of delivery frameworks. No personal CLI login dependency.
- **Partially superseded** — [004 · Grading pilot choices](decisions/004-grading-pilot.md). See 006 for the first release and theory runtime. Other pilot choices remain proposals.
- **Accepted 2026-12-30 · 005 · AI Music Theory Tutor** — The owner confirmed Learn, Grade and Practice as the three core capabilities. Exercise generation belongs to Practice. The [product vision](product-vision.md) defines how learners move between them. See 006 for the delivery decision.
- **Accepted 2026-12-30 · 006** — [Conversational tutor in Phase 1](decisions/006-conversational-tutor.md). One Tutor Agent chooses tools and workflows across topics. Etude owns grading and uses music21 for theory calculations.
