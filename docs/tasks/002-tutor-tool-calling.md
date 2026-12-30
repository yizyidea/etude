# Task 002 · Tutor Agent, model gateway and interval tool calling

**Goal.** Demonstrate a real, bounded teaching conversation in which a model requests a verified interval measurement, uses the returned facts and understands a follow-up. Keep all standard checks offline. This is a developer example for the future Web Playground.

## Current assignment · Offline development only

**Live tests are on hold until the owner explicitly confirms that API credits have arrived.** This applies to development, CI and review, including model discovery, credential checks, balance queries, probes and test calls. Do not call a live model through another provider or a signed-in Codex CLI. A date, an available key, a configured live flag or a model choice cannot lift the hold.

- **Stage A · Now.** Implement the full gateway, agent, host and OpenAI adapter. Exercise the adapter with injected fake transport and synthetic request/response fixtures, including failures. Run the multi-turn demo offline. Test that even a configured credential and live-mode request cannot dispatch while the hold is active. Use dummy credentials in such tests. Do not request an API key for this stage.
- **Stage B · Later.** Only after explicit owner confirmation of credit receipt, apply the [live test controls](#live-test-controls), including separate model confirmation and explicit opt-in. Do not schedule an automatic test. Keep the original caps even when credits pay for usage.

## Start and scope

1. Read [HANDOFF.md](../../HANDOFF.md) first, then [AGENTS.md](../../AGENTS.md). Check Git status, branch and history. Use a separate worktree if another session is editing. Preserve unrelated changes.
2. The verified code baseline is [main at c56d13b](https://github.com/yizyidea/etude/commit/c56d13b59798ac466d506ece5f093894cfd30540). Branch from the **updated planning commit containing the offline-only assignment** on `origin/codex/phase-1-task-002-planning` so the handoff and ADR travel with the code. Use `codex/phase-1-task-002`. If already on that branch, resume it. Record the full starting SHA for review before editing.
3. Read [ADR 015](../decisions/015-task-002.md), [ADR 006](../decisions/006-conversational-tutor.md), [architecture](../ARCHITECTURE.md), [gateway design](../llm-providers.md), [teaching defaults](../product-vision.md#teaching-behavior) and [Task 001 acceptance](../reviews/task-001-acceptance.md). Reproduce the [offline baseline](../../README.md#phase-1-development).

**Already approved.** One Tutor Agent, OpenAI as the first live API provider, two offline adapters, synthetic text only and the spending limits in ADR 015. Do not reopen the Task 001 stack or replace its interval math.

**Open.** Before adding dependencies, present the owner with an adapter recommendation and tradeoffs. An official SDK can reduce protocol maintenance but adds dependencies and may need explicit retry controls. A standard-library transport keeps the dependency set small but requires more error and response handling. Prefer a thin SDK adapter if its controls fit. Before live use, propose a specific model and an alternative based on current official tool support and pricing. Show a conservative cost bound and obtain model confirmation. Proceed with provider-neutral code and offline tests while those choices are open.

## Demonstration

Use original synthetic prompts. The exact wording below is illustrative. Do not hardcode answers or route by matching the fixture.

| Turn | Expected behavior |
| --- | --- |
| “What interval is C4 to F♯4? Explain how you know.” | The model requests `measure_interval`. The host calls the Task 001 adapter. Explain four letter positions, six semitones and an augmented fourth |
| “What if I spell that upper note G♭4 instead?” | Resolve C4 from this session. Recompute with the new spelling. Explain five positions, six semitones and a diminished fifth |
| “Why do they sound alike?” | Relate both checked results to equal temperament without changing the spelling distinction |
| New session, “What if I change the upper note?” | Ask for missing context. Never borrow the previous session's pitches |

Record actual tool requests, validated results and final responses for evaluation using only these synthetic examples. Test another pitch pair independently. A plausible explanation without an actual model-selected call does not demonstrate tool calling.

## Implementation boundaries

- **Gateway.** Define small typed requests, responses, action requests, tool results and failures. Keep provider names, SDK types, model IDs and wire parsing out of business logic. Validate required capabilities and action schemas locally. Support two offline adapters with distinct envelopes and a separately enabled OpenAI adapter. Inject configuration and transport for tests.
- **Tutor.** Keep session-local history and versioned instructions. Allow a reply, clarification or one named operation. Return a correlated public tool result to the model for explanation. Preserve the student's original wording. Bound model turns, tool executions and elapsed time. Reject duplicate call IDs and stop repeated actions safely.
- **Host.** Allow only `measure_interval(start, end)` with typed, spelled pitches. Reuse [measure](../../src/etude/theory/interval.py) and its range checks. Reject extra fields, invalid types, missing arguments and unsupported operations before execution. Do not parse calls from prose. Surface a controlled limitation if calculation fails. Do not invent facts or silently overwrite a conflicting tool result.
- **Disclosure.** Provide no grading, answer-key lookup or file access tool. Keep exercises and private facts host-side. Use a synthetic active-exercise fixture to prove that hint-only turns cannot use the measurement tool to recover the answer. Restrict the tool and public result at the host boundary. A prompt instruction alone is insufficient.
- **Observability.** Record per-dispatch IDs, requested and returned model when available, adapter, prompt/schema versions, elapsed time, usage, cost estimate and failure reason. Preserve unknown fields as unknown. Redact credentials, headers and free-form content from operational logs. Keep the demo transcript separate.
- **Entry point.** Provide a documented, repeatable developer demo with offline and explicit live modes. Missing configuration or credentials should produce actionable errors without exposing secrets. Ordinary tests and imports must never open a network connection.

## Live test controls

**Stage B only. Live API access is currently paused.** Once the owner confirms receipt of API credits, run only explicitly enabled local OpenAI tests. Use a locally supplied API key. Never ask the owner to paste it into chat. Do not rely on a Codex login. No real homework, personal data, production conversations or archival samples. Limit live inputs to the approved synthetic scenarios. No other providers, remote tools or fallback routes.

1. Check model confirmation, current official pricing, supported limits and the remaining allowance before dispatch. Record pricing source and date. Include instructions, schemas, history, tool outputs and all billable output in the bound. Assume no cache discounts. Reject unknown or unbounded cost.
2. Cap the **entire test run at USD 0.50**, including every turn. Cap **all Task 002 runs together at USD 5.00**, including retries, aborted tests, development and review. These are ceilings, not spending targets. Disable hidden retries. Reserve a conservative upper bound before every call. Stop before either limit would be exceeded.
3. Keep one local, ignored spending record under `data/local/` across restarts. Use one designated live runner and ledger across worktrees. Do not reset the allowance for a fresh checkout. If prior spending is uncertain, pause live calls until reconciled. Retain reservations for uncertain charges. Report consumed, reserved and remaining amounts without secrets.
4. If a live check is blocked, finish the offline deliverables and mark the live criteria NOT VERIFIED. Do not substitute a mock result or declare full acceptance.

## Acceptance matrix

| ID | Required evidence |
| --- | --- |
| AC-01 | Swap provider and model configuration without changing the Tutor or theory code. Reject unsupported capabilities |
| AC-02 | Run the same contract tests on two distinct offline adapters, including malformed responses |
| AC-03 | A confirmed real OpenAI model selects the interval tool, receives the correlated result and produces an explanation |
| AC-04 | Follow-up resolves the previous pitches, changes the intended note and respects a new session boundary |
| AC-05 | Tool facts exactly match direct Task 001 measurements for the demonstration and an unseen pair |
| AC-06 | Reject forbidden actions, extra arguments, invalid pitch values and forged tool results without unsafe execution |
| AC-07 | Bound repeated and duplicate calls, turn count, deadline and costs. Test both budget limits across simulated restarts without paid traffic |
| AC-08 | Mock timeouts, refusal, rate limit, malformed output and missing credentials return controlled failures with no fallback |
| AC-09 | No private key or derivation in model messages, hint responses, logs or exceptions. Block a solve request disguised as a hint |
| AC-10 | Redacted trace identifies adapter, model, prompt revision, call IDs, latency, usage and estimated cost. Missing usage never reads as zero spend |
| AC-11 | Default tests and offline demo run without API credentials or network access |
| AC-12 | Retain all 51 Task 001 tests. Pass new tests, Ruff lint and format, strict mypy, the original example and diff checks |
| AC-13 | Run the synthetic multi-turn script with the confirmed real model. Compare each factual claim with the verified result and report observed failures, usage and spend |

### Offline handoff

Report evidence for AC-01, AC-02 and AC-04 through AC-12 using offline fixtures. Label simulated results clearly. Mark **AC-03 and AC-13 NOT VERIFIED** pending credit confirmation. Show zero live requests and zero API spend for Stage A. Hand off the offline implementation for review without waiting for credits. Keep the task open until live evidence is verified against the final implementation.

## Delivery and review

Use small commits. Update setup and execution instructions in README and AGENTS when commands change. Keep non-secret examples in the repository. Run the following after setup, plus the new offline demo. Document the separate paid command without credentials.

```sh
uv run --offline --frozen pytest -q
uv run --offline --frozen ruff check .
uv run --offline --frozen ruff format --check .
uv run --offline --frozen mypy --strict src/etude
uv run --offline --frozen python -m etude.examples.interval
git diff --check
```

Review the full task diff. Update HANDOFF.md. Report in Chinese with base/head SHAs, setup and demo commands, test counts, AC-01 through AC-13 evidence, live-call totals, remaining budget and open risks. Keep review offline during Stage A. Any later live checks count against the same shared allowance. Only publish the development branch under owner authorization. Do not merge.

**Out of scope.** No Web Playground implementation, notation renderer, second topic, second live vendor, automatic fallback, photo pipeline, persistence of learner history, deployment or CR-003 rubric change. The [roadmap](../roadmap.md) retains those later product decisions and milestones.
