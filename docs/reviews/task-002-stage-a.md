# Task 002 · Stage A development evidence

**Offline only. Independent review pending.** Base `410926785742ae57f3a869a66a64b99412ae65a3`.
Use the head of the development branch for review. The [brief](../tasks/002-tutor-tool-calling.md)
and [ADR 015](../decisions/015-task-002.md) keep real calls on hold.

## Reproduce

Use the [locked setup and checks](../../README.md#phase-1-development).
The baseline passed 51 tests. The Stage A suite passed 151, including the
unchanged baseline. Lint, format, strict typing, both developer examples
and the full diff check passed. No new dependencies. All inputs are synthetic.

| Criterion | Stage A result | Reproducible evidence |
| --- | --- | --- |
| AC-01 | PASS offline | [Tutor tests](../../tests/test_tutor.py) swap adapters and fixture models. Unsupported routes stop before invocation |
| AC-02 | PASS offline | Same parameterized contract, malformed, error and refusal cases on mapping and sequence envelopes |
| AC-03 | NOT VERIFIED | Real tool selection awaits owner confirmation of API credits |
| AC-04 | PASS offline | Fresh tutor asks for missing notes. [Simulated Responses exchange](../../tests/test_openai.py) checks all six payloads across two sessions |
| AC-05 | PASS offline | Compare C4–F♯4, C4–G♭4 and D4–B♭4 against direct measurements. E4–G♯4 also round-trips as JSON |
| AC-06 | PASS offline | Forbidden operations, forged results, surplus fields, missing pitches, booleans and out-of-range values fail before execution |
| AC-07 | PASS offline | Two dispatches, one measurement and 30 seconds per question. Replay, deadline and [restart tests](../../tests/test_budget.py) include both caps |
| AC-08 | PASS offline | Timeouts, refusal, 429, malformed envelopes, missing credential and provider failures. No retry or fallback |
| AC-09 | PASS offline | Active exercise returns its public hint locally. A disguised solve request cannot reach the adapter or create a trace |
| AC-10 | PASS offline | Dispatch and run IDs, hashed call correlation, revisions, elapsed time, usage, failure and cost. Unknown usage leaves the reservation outstanding |
| AC-11 | PASS offline | Socket guards and fresh-process audit cover imports and demo. Explicit live mode stops even with a dummy credential |
| AC-12 | PASS offline | See checks above and [original tests](../../tests/test_interval.py) |
| AC-13 | NOT VERIFIED | No real conversations, factual assessment or observed model usage until owner confirms credits |

## Boundaries and observation

[The tutor](../../src/etude/application/tutor.py) accepts text through
`ask` and returns a reply or typed failure. Clarification is a text reply.
Completed turns are session-local. If explanation fails, `last_result`
preserves the verified measurement separately from conversational history.
The host accepts only typed calls. Free-form prose cannot change the facts.
The application does not certify the truth of model prose. Compare every
claim during Stage B. Deadlines are checked between synchronous operations
and passed to the transport, which must honor the timeout.

[The demo](../../src/etude/examples/tutor.py) prints synthetic transcript
data separately from [gateway traces](../../src/etude/providers/gateway.py).
The observed offline sequence was as follows.

| Session | Request | Checked result or response |
| --- | --- | --- |
| 1 | demo_1 measure_interval C4 F♯4 | 4 letter positions, 6 semitones, augmented fourth |
| 1 | demo_2 measure_interval C4 G♭4 | 5 letter positions, 6 semitones, diminished fifth |
| 1 | Compare the two | Same six-semitone span in equal temperament, distinct spellings |
| 2 | Change the upper note | Asks for both pitches and octaves |

## Provider and budget

The owner selected [GPT-5.4 mini](https://developers.openai.com/api/docs/models/gpt-5.4-mini)
snapshot `gpt-5.4-mini-2026-03-17`. Standard uncached text prices checked
2026-12-30 were USD 0.75 input and 4.50 output per million tokens.
[GPT-5.4](https://developers.openai.com/api/docs/models/gpt-5.4) also supports
function calling at USD 2.50 and 15.00 respectively. No automatic switching.
The [Responses codec](../../src/etude/providers/openai.py) uses standard
library JSON, one strict [function](https://developers.openai.com/api/docs/guides/function-calling)
and an injected fake. This keeps the lockfile unchanged and leaves protocol
maintenance with Etude. An [official SDK](https://github.com/openai/openai-python#retries)
would require dependency approval and explicit retry suppression.

The simulation reserves 12,000 input and 1,000 output tokens per dispatch,
including history, instructions, schema and public facts. At the selected
rates this represents USD 0.0135 per dispatch and USD 0.108 for up to eight.
The serialized byte check and framing allowance are simulation assumptions.
They require independent verification before paid use. The temporary ledger
uses integer billionths of a dollar and retains uncertain charges.
No real API requests, charges or reservations. All USD 5.00 remains on hold.

## Stage B prerequisites

1. Wait for explicit owner confirmation of credit receipt. Recheck snapshot,
   price, complete input bound, output ceiling and shared spending history.
   Reject unbounded requests. Never schedule automatic checks.
2. Wire a local no-retry sender behind explicit opt-in for the fixed scenarios.
   Use a single designated runner and reconciled ledger under ignored
   `data/local/` across worktrees and restarts. Never initialize a fresh
   allowance on checkout. Respect USD 0.50 per run and USD 5.00 combined
   across development, review and uncertain charges.
3. Capture tool selection, correlation, claim comparison, failure cases,
   actual usage, cost, reservations and remaining amounts. Reassess AC-03
   and AC-13 against the reviewed code. Keep CR-003 separate.
