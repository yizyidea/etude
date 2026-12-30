# Delivery roadmap

## Phase 1 · Conversational AI Music Theory Tutor

[ADR 006](decisions/006-conversational-tutor.md) establishes the [system architecture](ARCHITECTURE.md#system-architecture). Students can enter through dialogue, change topics, ask follow-ups, request exercises and submit answers without switching modes. Learn, Grade and Practice also remain independently callable.

### Development tasks

- **Accepted and merged.** [Task 001](tasks/001-bootstrap-and-shared-facts.md) established a locked development environment and an offline interval example across Learn, Practice and Grade. See [acceptance evidence and CR-003](reviews/task-001-acceptance.md).
- **Next.** [Task 002](tasks/002-tutor-tool-calling.md) connects the existing interval operation to one Tutor Agent through a provider-neutral gateway. Verify real multi-turn tool selection under [ADR 015](decisions/015-task-002.md).
- **Later in Phase 1.** Integrate the Web Playground, notation display, conversational practice and grading, and a second approved topic. Resolve CR-003 before learner-facing interval grading. The developer demo alone cannot satisfy the Phase 1 release checks.

### Parallel delivery

Build both tracks against the same theory operations, exercise revisions and feedback contracts. Integrate at each milestone. The milestones below are a proposed breakdown.

| Milestone | Learn and Practice | Grade |
| --- | --- | --- |
| Shared facts | Explain a topic with a verified notation example | Compare a structured answer against an independent key using the same theory facts |
| Active exercise | Generate a checked prompt and guide the learner with hints | Bind a submission to the correct revision, preserve the answer and explain the decision |
| Web Playground | Continue the dialogue, show a requested solution and offer another exercise | Show feedback in the conversation, flag ambiguity and keep assisted examples distinct from independent attempts |

### Shared implementation requirements

1. **Session and model access.** Connect a lightweight Web Playground to one Tutor Agent through the [multi-model gateway](llm-providers.md). Use real inference for conversation and tool selection in the first release. Test with two offline adapters and evaluate the dialogue with an approved real local or cloud model.
2. **Tool calling.** Expose a small allowlist of typed operations backed by music21. Validate calls and results on the host. Let the agent choose between direct replies, clarification, tools and workflows. Stop bounded loops safely.
3. **Multi-topic tutoring.** Select initial topics and supported tasks explicitly. Intervals, scales, key signatures and inversions are candidates. Track explanation, exercise and grading support separately for each topic.
4. **Close the loop.** Submit structured answers by exercise revision, explain confirmed errors and generate a fresh problem. Maintain continuity within the session. Display staff notation, notes and accidentals alongside text alternatives in the same conversation. Rendering technology remains open.

| Capability | Phase 1 contract | Evidence for acceptance |
| --- | --- | --- |
| Learn | Topic, learner level and follow-up context produce verified facts, explanation steps and an example | Check factual claims and examples against independent references. Test pronouns, topic changes and corrections |
| Practice | Skill and difficulty produce an item ID, revision and public prompt. Validate the hidden expectation separately | Check solvability, skill alignment and key validity. Test for leaks through hints, tool calls and serialized results |
| Grade | Original structured attempt, independent expectation and versioned rubric produce a decision and rationale | Test all six outcomes, unsupported tasks, ambiguous references, stale attempts and resistance to verdict overrides |

### Release checks

- **Offline regression.** Run each workflow directly and through scripted agent turns. Include invalid calls, repeated requests, provider timeouts, budget exhaustion and cross-session isolation. Test adapter swaps without changing business logic.
- **Playground.** Verify the [teaching defaults](product-vision.md#teaching-behavior) in one browser session. Check that a hint preserves the challenge, a requested solution explains the steps and a wrong attempt receives specific feedback. Inspect staff notation and accidentals against the computed pitches.
- **Real dialogue.** Use original synthetic examples with an approved model. Run a question, follow-up, practice request, answer and explanation in one session. Switch topics and return to a prior exercise. Verify action choices, context and feedback against expected behavior. Mocks alone cannot pass this check.
- **Evaluation.** Report results by topic and task. Track unnecessary calls, wrong actions, lost references, contradictions, key leakage, grading errors, latency and usage. Require no known wrong keys, unauthorized actions or leaked solutions in the release fixtures. Measure real learning transfer separately.

### Open before implementation or live trials

Confirm the specific OpenAI model and any new dependencies for Task 002. Its spending and data permissions apply only to that task. Confirm the broader task matrix, web and notation tooling before the relevant integration work. Multi-agent coordination, persistent learner profiles, RAG and vector storage are deferred.

## Proposed later milestones

| Phase | Deliverable | Exit check |
| --- | --- | --- |
| 2 · Vision benchmark | Compare approved vision adapters and local geometry on unseen synthetic layouts | Measure slot recall, crop quality, contamination, uncertain releases, time and cost |
| 3 · Teacher-assisted pilot | With privacy approval, test real homework photos and review tools | Compare blind teacher labels and manual versus assisted grading time |
| 4 · Expanded coverage | Add task types and cross-page reasoning one rubric at a time | Each task passes its own holdout and prior regressions |
| 5 · Broader release | Select delivery surfaces and operational controls | Verify access, deletion, recovery, monitoring and rollback |
