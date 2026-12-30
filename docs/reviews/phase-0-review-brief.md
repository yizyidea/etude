# Phase 0 independent architecture review

- **Reviewer** — Antigravity (AGY)
- **Design under review** — [a6e5479](https://github.com/yizyidea/etude/commit/a6e54797fe60b15a7a27c5eaefc2d2a954515c33)
- **Deliverable** — `docs/reviews/phase-0-architecture-review-agy.md` on `agy/phase-0-review`

Etude is an **AI Music Theory Tutor**. Learn, Grade and Practice are equally important and independently accessible. Evaluate the design as a software architect, AI engineer and music educator. Identify what the evidence supports, challenge assumptions and recommend the smallest useful first release. The architecture and grading-first sequence are proposals.

## Start from the handoff

Read [HANDOFF.md](../../HANDOFF.md) first and follow [AGENTS.md](../../AGENTS.md). Check the branch and working tree before editing. In a clean checkout, create the review branch from the commit that introduced this brief so it includes the assignment. Evaluate the design at the pinned revision above.

```sh
git status --short --branch
git fetch origin
git log --diff-filter=A --format=%H origin/codex/phase-0-planning -- docs/reviews/phase-0-review-brief.md
```

Use the returned commit as the starting point for `git switch -c agy/phase-0-review <brief-commit>`. If the review branch already exists, inspect and resume it. Preserve unrelated work. Use `git show a6e5479:docs/ARCHITECTURE.md` and equivalent paths to check the original design.

## Evidence to inspect

- Read the [overview](../../README.md), [vision](../product-vision.md), [system diagram](../ARCHITECTURE.md), [provider design](../llm-providers.md), [grading rules](../grading-principles.md), [evaluation plan](../evaluation.md), [roadmap](../roadmap.md), [decision register](../DECISIONS.md) and [pilot proposal](../decisions/004-grading-pilot.md).
- Independently compare the [research summary](../research-summary.md) with the Egg-001 README, research notes, prior reviews and experiments 006, 007, 008, 008.1–008.4 and 009. The local-only archive is the sibling directory `../egg-hunt/egg001` relative to the Etude root. Read existing reports, code and anonymized aggregates in place. Leave the archive untouched. If unavailable, record the gap and continue the document review.
- Check the denominators in 009, ambiguous references that received grades, fixed answers and item counts, sample reuse and possible leakage. Cite paths, sections or experiment IDs. Distinguish independent checks from reported results and assumptions.

## Questions to resolve

Lead with three recommendations. Does Etude need a top-level LLM agent? Should it own a thin model gateway or adopt an existing library? Should Phase 1 start with Learn or Grade? Compare choices against the same criteria, including user value, reliability, complexity and cost.

| Area | Review questions |
| --- | --- |
| Product | Can a learner start without a worksheet? Does grading dominate the design? How should explanations, follow-ups and targeted practice work without a persistent profile? |
| Orchestration | Compare direct workflow routing, one agent and multiple agents. Which steps must stay deterministic? What would justify a planner, router, tool registry, memory or retrieval? |
| Models | Compare a small adapter layer with options such as LiteLLM and Pydantic AI. Identify their respective roles, capability gaps, lock-in, privacy boundaries, fallback risks and model-switch regression tests. Preserve multi-provider support. |
| Grading | Assess hybrid localization across layouts, independent observation and solving, silent omissions, misleading agreement, uncertainty and teacher escalation. Identify where OpenCV or music21 might fail. |
| Stack | Assess Python 3.12, uv, Pydantic, OpenCV, music21, pytest, Ruff and mypy. Compare viable alternatives and identify dependencies that can wait. |
| Evaluation | Propose independent holdouts, leakage controls and paired model comparisons. Include explanation accuracy, learning transfer, exercise solvability, key validity, grading risk and teacher effort. |
| Delivery | Assess privacy, security, cost, latency and operational complexity. Define a minimal vertical slice, explicit exclusions and measurable exit criteria. |

## Report and handoff

Write in English. Include Executive Summary, Architecture Assessment, Validated Strengths, Critical Issues, Missing Considerations, Alternative Architecture, Technology Stack Recommendations, Simplification Opportunities, Recommended Phase 1 and Decisions Required from Product Owner. If recommending structural changes, include a Mermaid diagram and explain the differences.

Give each finding a stable ID such as `AGY-01`, priority, evidence, impact, recommendation, tradeoffs and a way to verify the recommendation. State explicitly when no blockers were found. Avoid inventing issues to fill sections.

| Priority | Meaning |
| --- | --- |
| P0 | Resolve before development |
| P1 | Address during Phase 1 |
| P2 | Schedule for a later phase |
| P3 | Optional improvement |

Only change the review report and [HANDOFF.md](../../HANDOFF.md). Keep the handoff within 100 lines. Leave designs and decisions unchanged. No application code, dependency installation, paid calls, deployments or private data exports. The owner makes final decisions.

After reviewing the diff and checking links, publish the report only on the review branch.

```sh
git add -- docs/reviews/phase-0-architecture-review-agy.md HANDOFF.md
git diff --cached --name-only
git diff --cached --check
git commit -m "Review the Phase 0 AI Music Theory Tutor architecture"
git push -u origin agy/phase-0-review
```

Confirm the remote commit matches local HEAD. Summarize the findings, recommendations and open decisions in Chinese for the owner, with the report link and commit ID. Codex can then respond by finding ID in a separate `docs/reviews/phase-0-review-response-codex.md` before the owner approves any changes.
