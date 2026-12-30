# Etude

Etude is an **AI Music Theory Tutor** designed primarily for students, with parents and teachers in supporting roles.

- **Learn** music theory through explanations, notation examples and follow-up questions.
- **Grade** homework with evidence for each decision and human review when needed.
- **Practice** a chosen skill or revisit a confirmed mistake with new, independently checked exercises.

The [system architecture diagram](docs/ARCHITECTURE.md#system-architecture) shows how one conversational Tutor Agent coordinates workflows, shared tools and multiple models.

**Phase 1 · Implementation planning.** The owner approved a [conversational first release](docs/decisions/006-conversational-tutor.md) across multiple topics, with music21 for theory calculations. The [Phase 1 plan](docs/roadmap.md) pairs a lightweight Web Playground and real LLM dialogue with parallel work on teaching and structured grading. See the [long-term questions](docs/product-vision.md#long-term-questions) for deferred ideas. Start with [Task 001 · Bootstrap and shared theory facts](docs/tasks/001-bootstrap-and-shared-facts.md). Implementation and model selection are pending.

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

For documentation changes run `git diff --check` and check relative links, including new files. Add offline setup, test and lint commands here and in AGENTS.md when tooling is approved.
