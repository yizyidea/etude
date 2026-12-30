# Etude

Etude is an **AI Music Theory Tutor** designed primarily for students, with parents and teachers in supporting roles.

- **Learn** music theory through explanations, notation examples and follow-up questions.
- **Grade** homework with evidence for each decision and human review when needed.
- **Practice** a chosen skill or revisit a confirmed mistake with new, independently checked exercises.

The [system architecture diagram](docs/ARCHITECTURE.md#system-architecture) shows how one conversational Tutor Agent coordinates workflows, shared tools and multiple models.

**Phase 1 · Shared theory facts.** The owner approved a [conversational first release](docs/decisions/006-conversational-tutor.md) across multiple topics, with music21 for theory calculations. The [Phase 1 plan](docs/roadmap.md) pairs a lightweight Web Playground and real LLM dialogue with parallel work on teaching and structured grading. See the [long-term questions](docs/product-vision.md#long-term-questions) for deferred ideas. Start with [Task 001 · Bootstrap and shared theory facts](docs/tasks/001-bootstrap-and-shared-facts.md). Model selection remains open.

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
after setup. The example uses synthetic inputs and needs no credentials.

```sh
uv run --offline --frozen pytest -q
uv run --offline --frozen ruff check .
uv run --offline --frozen mypy src/etude
uv run --offline --frozen python -m etude.examples.interval
git diff --check
```

Check relative links when editing documentation.
