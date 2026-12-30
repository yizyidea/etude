# Task 001 · Bootstrap and shared theory facts

**Phase 1 · Proposed first coding task** · Owner of implementation: a fresh Coding Session. The Architecture & Planning session coordinates scope and reviews the result.

## Start here

Read [HANDOFF.md](../../HANDOFF.md) first, then [AGENTS.md](../../AGENTS.md). Check the current branch and working tree. Start from the planning commit containing this file on `codex/phase-1-planning`, based on `b267656`. The older `main` branch lacks the approved design. Use a separate worktree for concurrent sessions. In a clean checkout of the planning commit, create `codex/phase-1-task-001` with `git switch -c codex/phase-1-task-001`. If already on the task branch, resume it. Preserve unrelated edits.

Read [decisions 006–013](../DECISIONS.md), [ADR 006](../decisions/006-conversational-tutor.md), [architecture](../ARCHITECTURE.md), [teaching defaults](../product-vision.md#teaching-behavior), [research findings](../research-summary.md), [grading rules](../grading-principles.md) and [roadmap](../roadmap.md). Earlier review suggestions to defer the Tutor Agent or replace music21 were superseded.

## Objective

Give the Tutor Agent one reliable operation it can later call. From a clean checkout, a developer can run an offline example that explains one interval, poses a related question and grades an answer using the same typed facts. This tests the boundary between music21 calculations and Etude decisions before UI or provider integration.

The student experience for Phase 1 remains a multi-topic Web Playground with real model inference. The offline example is a developer check. Intervals exercise spelling, octave and quality in a small fixture. They do not determine the full topic list.

## Confirm before implementation

The owner selected music21 and provider-neutral access. Resolve the following proposals together in Chinese if the kickoff message has not already approved them. Record the outcome in the decision register. Do not ask again for confirmed choices.

| Choice | Recommendation | Alternative and tradeoff |
| --- | --- | --- |
| Environment | Python 3.12 and uv with a committed lockfile for repeatable setup | venv and pip require fewer tools but need a separate reproducibility plan |
| Tests and checks | pytest, Ruff and mypy for parameterized examples, lint and type checks | unittest and compileall minimize dependencies but provide less static checking |
| Scope | One ascending simple interval naming example, including an octave, using typed inputs and standard-library dataclasses | Bootstrap alone gets setup ready sooner but leaves the shared boundary untested |

Defer additional runtime dependencies until a boundary needs them. No web framework, renderer, vendor SDK, credentials, live calls, private data or deployment is needed here. Use a project-local environment. Separate dependency downloads during setup from offline verification.

## Deliver in two small steps

1. **Bootstrap.** Configure the package under `src/etude/` and tests under `tests/`. Add project metadata, approved lint and test configuration and dependency lock. Verify local imports in a clean environment without custom path edits. Document setup, offline checks and the example command in README and AGENTS. Update the phase-specific verification guidance when checks become available.
2. **Shared facts.** Implement one music21-backed operation and a small deterministic example that exercises Learn, Practice and Grade. Keep the theory adapter separate from comparison and feedback. Use original synthetic examples only. Provide one runnable entry point such as `python -m etude.examples.interval`. Keep the actual command in sync with the docs. A test must exercise the same public functions as the example.

### Proposed contract

| Boundary | Inputs | Required result |
| --- | --- | --- |
| Theory | Two spelled pitches with letter, alteration and octave | Typed pitches, letter count including both endpoints, semitones, quality, number and direction. Keep music21 types and exceptions inside the adapter |
| Learn | Verified interval facts | A short explanation citing both counts and label, with the written pitches preserved for future notation |
| Practice | A synthetic pitch pair and item revision | A public prompt with opaque ID and revision. Compute its expected answer from the pitches independently of the student's response. Keep the key and derivation private |
| Grade | Item ID, revision and original structured response | Preserve the raw observation. Normalize separately, compare quality and number under an explicit rubric and return status plus reason. Reject mismatched bindings before comparison |

Use explicit data for the six statuses. An intentional blank and a missing submission have different meanings. An unreadable marker is a synthetic evidence state only. Unsupported tasks, unclear answers and calculation failures must never silently become incorrect. A hint must leave the task unsolved. A requested worked solution must not count as a successful attempt.

Keep the operation directly callable without an LLM, browser or database. Do not create a second theory engine, agent loop, plugin registry or production CLI for this task. No model calls occur here. The first model-using task must use the [multi-provider boundary](../llm-providers.md).

## Acceptance cases

Expected values below are independently specified test evidence. Production logic must never read test labels.

| Case | Expected observation |
| --- | --- |
| Explain C4 to F♯4 | Four letter positions and six semitones give an augmented fourth |
| Practice C4 to G♭4 | Five positions and six semitones give a diminished fifth. Public prompt and hint contain no key |
| Submit A4 then d5 as interval labels for that pair | Incorrect then Correct on separate attempts. Preserve both original responses. Explain why equal semitone counts do not imply equal spelling |
| Compare C4–E4 and C4–E♭4 | M3 and m3 stay distinct through normalization |
| Compare B3–C4 and C4–C5 | Minor second and perfect octave. Preserve the octave boundary |
| Blank, explicitly unreadable, unsupported task, stale revision | Unanswered, Unreadable, Unsupported and Needs Review respectively |
| Missing response, invalid pitch or simulated adapter failure | Explicit input error or Needs Review, no fabricated verdict and no uncaught library exception |
| Change only the student answer | Expectation remains identical. Changing the key cannot mutate the raw observation |

Verify all six outcomes and the example with network disabled or no external calls, no API keys and no private assets. Include a check that a worked solution does not increment correct attempts. Record actual commands and results, including failures. If the recommended tools are approved, the intended checks after setup are:

```sh
uv sync --locked
uv run --offline --frozen pytest -q
uv run --offline --frozen ruff check .
uv run --offline --frozen mypy src/etude
uv run --offline --frozen python -m etude.examples.interval
git diff --check
```

These are implementation targets. The planning branch does not yet have a package or lockfile.

## Handoff for independent review

Review the diff against the planning commit. Update [HANDOFF.md](../../HANDOFF.md) with branch, scope, checks, unresolved issues and next steps. Report in Chinese with the example output, changed files, test counts and any deviations. Follow the owner's Git instructions for publishing the task branch. Leave main unchanged.

Next proposed integration: connect one Tutor Agent to the checked operation through the provider-neutral gateway and a minimal Web Playground. Confirm the provider, data and spend limits, web stack and notation renderer first. Expand to another approved topic and verify real dialogue before calling Phase 1 complete.
