# Multi-LLM gateway

[ADR 006](decisions/006-conversational-tutor.md) requires configurable access to multiple providers and models from Phase 1. The interface details below are proposed. The tutor needs an approved real inference path for dialogue and tool selection. Offline adapters exercise the same contract.

The [tutor agent and workflows](ARCHITECTURE.md) request a task and schema. Learn can route explanations and Practice can route exercise generation independently of the grading routes shown below. A gateway resolves a route, checks capabilities and budgets, calls an adapter, validates the result and returns a typed outcome. Business logic never names an SDK, vendor model or wire format.

## Contract

- `capabilities(modelRef) -> Capabilities` describes text, image formats and limits, multi-image support, structured output mode, schema subset and usage reporting. Populate from versioned adapter declarations and approved probes. Unknown capabilities fail closed for required features.
- `invoke(request, deadline) -> Result[T] | Failure` takes a stage, opaque request ID, versioned prompt, ordered text and image parts with region IDs, output schema, token ceiling and privacy class. Pass image bytes only through approved transports.
- Return validated data, finish reason and attempt metadata. Reject malformed JSON, unknown fields, invalid enums, truncated responses and inconsistent region IDs or cardinality. Apply local JSON Schema and domain checks even with native constrained decoding. Permit plain JSON only when policy explicitly allows it.
- Each adapter maps messages, image encoding, schema support, errors, finish states and usage. Candidate adapters are OpenAI, Google Gemini, Anthropic Claude and OpenAI-compatible endpoints. Verify each endpoint independently. Local adapters implement the same contract. For [Task 002](decisions/015-task-002.md), OpenAI is the only approved live provider. Its specific model is pending confirmation. Use offline adapters by default and disable fallback for this task.

## Conversational tool calling

Declare native tool calling or an approved structured action mode per model. Translate calls into a common request ID, action name and typed arguments. The host checks authorization, schema, turn limits and exercise revision before execution. Return a correlated, learner-safe result. Reject invalid or repeated actions without regrading an attempt. Never infer a tool call from unstructured prose.

Keep private expectations out of model messages. Expose only allowed actions and public results for the current turn. Match provider and model by configuration. A model without the required action capability cannot silently replace the tutor model.

## Illustrative offline configuration

```yaml
profiles:
  reader: {adapter: mock_a, model: fixture_1}
  checker: {adapter: mock_b, model: fixture_2}
routes:
  tutor_dialogue: {primary: reader, fallback: []}
  learn_explanation: {primary: checker, fallback: []}
  layout_recognition: {primary: reader, fallback: []}
  answer_recognition: {primary: reader, fallback: [checker]}
  answer_resolution: {primary: checker, fallback: []}
  automated_review: {primary: checker, fallback: []}
```

This illustrates configuration semantics only. Use deterministic resolution whenever possible. Keep vendor options namespaced and validated in profiles. Resolve credential references from environment variables or an approved secret store at startup. Keep keys out of config, traces, exceptions and fixtures. Pin requested model revisions where possible and record returned versions or unknown.

## Failure and cost policy

- Enforce per-provider concurrency, request and token limits, overall deadline and spend ceiling. Count retries, fallbacks and review against the same run budget. Reserve before dispatch. If cost cannot be bounded under a hard cap, stop.
- Retry transient network, rate-limit or server failures only within a bounded attempt count. Honor retry delays and use jittered backoff. Avoid duplicate billable submissions on ambiguous timeouts. Do not retry authentication, policy or invalid input errors.
- Fall back only for configured failure classes to a capable, explicitly authorized destination for that data class. Never bypass a refusal or use fallback to seek a preferred grade. Return a typed failure on exhaustion. Keep successful items.
- Record one attempt per dispatch with run/stage IDs, actual provider and model, prompt/schema/config versions, queue and elapsed time, retry cause, input/cached/output and other billable units, rate-card version, currency and estimated cost. Mark missing usage unknown. Avoid double counting cached or reasoning units.
- Test two offline adapter profiles with different response envelopes, malformed data, timeouts and refusals. Prove configuration-only swaps, budget enforcement, redaction and fallback denial. Run opt-in live contract tests only after approval. Compare providers with [paired runs](evaluation.md).
