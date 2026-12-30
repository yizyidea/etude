# Etude

Etude is an **AI Music Theory Tutor** for students, teachers and families.

- **Learn** music theory through explanations, notation examples and follow-up questions.
- **Grade** homework with evidence for each decision and human review when needed.
- **Practice** a chosen skill or revisit a confirmed mistake with new, independently checked exercises.

The [system architecture diagram](docs/ARCHITECTURE.md#system-architecture) shows how one proposed tutor agent coordinates workflows, shared tools and multiple models.

**Phase 0 · Design review.** No runnable grader, selected stack, live provider or deployment yet. Start with the [decision shortlist](docs/decisions/004-grading-pilot.md) and [milestones](docs/roadmap.md).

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
