# Etude

Etude is an **AI Music Theory Tutor** designed primarily for students, with parents and teachers in supporting roles.

- **Learn** music theory through explanations, notation examples and follow-up questions.
- **Grade** homework with evidence for each decision and human review when needed.
- **Practice** a chosen skill or revisit a confirmed mistake with new, independently checked exercises.

The [system architecture diagram](docs/ARCHITECTURE.md#system-architecture) shows how one conversational Tutor Agent coordinates workflows, shared tools and multiple models.

**Phase 1 · Tutor tool calling.** The owner approved a [conversational first release](docs/decisions/006-conversational-tutor.md) across multiple topics, with music21 for theory calculations. The [Phase 1 plan](docs/roadmap.md) pairs a lightweight Web Playground and real LLM dialogue with parallel work on teaching and structured grading. See the [long-term questions](docs/product-vision.md#long-term-questions) for deferred ideas. The [Task 001 offline example](docs/reviews/task-001-acceptance.md) is merged. Next is [Task 002 · Tutor tool calling](docs/tasks/002-tutor-tool-calling.md). OpenAI is the first approved API provider for synthetic tests. The owner selected `gpt-5.4-mini-2026-03-17`. [Stage A](docs/reviews/task-002-stage-a.md) is offline only.

| Question | Read |
| --- | --- |
| Who uses this and what counts as success? | [Product vision](docs/product-vision.md) |
| What did the research actually establish? | [Evidence and limitations](docs/research-summary.md) |
| Where do stages and data belong? | [Architecture and proposed tree](docs/ARCHITECTURE.md) |
| When may the system grade? | [Grading principles](docs/grading-principles.md) |
| How do we change models? | [Provider contracts](docs/llm-providers.md) |
| How will we compare runs? | [Evaluation protocol](docs/evaluation.md) |
| What has been approved? | [Decision register](docs/DECISIONS.md) |

## Contributing

Read [HANDOFF.md](HANDOFF.md) and follow [AGENTS.md](AGENTS.md). Use a task branch. Keep private samples in ignored `data/local/` and only small synthetic or anonymized fixtures in `tests/fixtures/`. The research archive is unnecessary for setup or execution.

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

### Interval example

Use `measure` for facts and `explain` for text. This slice accepts A–G,
single flats, naturals and single sharps in octaves 0–9. It requires a
positive semitone span and a written number from 1 through 8.
Unsupported inputs or calculation failures raise `IntervalError`.

Keep the `Exercise` returned by `practice` on the host. Share only its
`prompt` and offer `prompt.hint` when needed. Call `worked_solution()` on
explicit request. Only `grade` produces a decision. Submit a matching ID
and revision with a short label (P, M, m, A or d followed by 1–8).
Whitespace is optional. Use `Mark.BLANK` for intentional blanks and
`Mark.UNREADABLE` for synthetic unreadable evidence. Missing or ambiguous
answers require review.

### Tutor example

Run `uv run --offline --frozen python -m etude.examples.tutor` to print
two synthetic sessions. The offline policy extracts spelled pitches,
requests a measurement and uses the returned facts. It simulates dialogue.
For a different offline envelope, inject `MockB(script)` and `fixture_2`
into `Gateway`. Create a fresh `Tutor(gateway)` for each session.
See the [offline evidence and limits](docs/reviews/task-002-stage-a.md).

**Stage B only, local and potentially paid.** The reserved command is
`uv run --offline --frozen python -m etude.examples.tutor --live`.
Stage A always rejects it, including when a credential exists. The uv flag
controls dependency resolution only. The application enforces the live hold.
Do not run paid tests before the owner confirms credit receipt and the
[remaining controls](docs/tasks/002-tutor-tool-calling.md#live-test-controls)
are verified.
