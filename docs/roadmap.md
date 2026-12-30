# Delivery roadmap

## Phase 1 · Conversational AI Music Theory Tutor

[ADR 006](decisions/006-conversational-tutor.md) establishes the [system architecture](ARCHITECTURE.md#system-architecture). Students can enter through dialogue, change topics, ask follow-ups, request exercises and submit answers without switching modes. Learn, Grade and Practice also remain independently callable.

### Build sequence

1. **Session and model access.** Connect a conversational interface to one Tutor Agent through the [multi-model gateway](llm-providers.md). A terminal chat is a candidate first surface. Test with two offline adapters and evaluate the dialogue with an approved real local or cloud model.
2. **Tool calling.** Expose a small allowlist of typed operations backed by music21. Validate calls and results on the host. Let the agent choose between direct replies, clarification, tools and workflows. Stop bounded loops safely.
3. **Multi-topic tutoring.** Select initial topics and supported tasks explicitly. Intervals, scales, key signatures and inversions are candidates. Track explanation, exercise and grading support separately for each topic.
4. **Close the loop.** Submit structured answers by exercise revision, explain confirmed errors and generate a fresh problem. Maintain continuity within the session. Staff display is recommended where helpful, with text alternatives. Rendering technology remains open.

| Capability | Phase 1 contract | Evidence for acceptance |
| --- | --- | --- |
| Learn | Topic, learner level and follow-up context produce verified facts, explanation steps and an example | Check factual claims and examples against independent references. Test pronouns, topic changes and corrections |
| Practice | Skill and difficulty produce an item ID, revision and public prompt. Validate the hidden expectation separately | Check solvability, skill alignment and key validity. Test for leaks through hints, tool calls and serialized results |
| Grade | Original structured attempt, independent expectation and versioned rubric produce a decision and rationale | Test all six outcomes, unsupported tasks, ambiguous references, stale attempts and resistance to verdict overrides |

### Release checks

- **Offline regression.** Run each workflow directly and through scripted agent turns. Include invalid calls, repeated requests, provider timeouts, budget exhaustion and cross-session isolation. Test adapter swaps without changing business logic.
- **Real dialogue.** Use original synthetic examples with an approved model. Run a question, follow-up, practice request, answer and explanation in one session. Switch topics and return to a prior exercise. Verify action choices, context and feedback against expected behavior. Mocks alone cannot pass this check.
- **Evaluation.** Report results by topic and task. Track unnecessary calls, wrong actions, lost references, contradictions, key leakage, grading errors, latency and usage. Require no known wrong keys, unauthorized actions or leaked solutions in the release fixtures. Measure real learning transfer separately.

### Open before implementation or live trials

Confirm the task matrix, teaching and answer-release defaults, first interface, remaining tooling and model choice. Establish data permissions and resource limits before live use. Multi-agent coordination, persistent learner profiles, RAG and vector storage are deferred.

## Proposed later milestones

| Phase | Deliverable | Exit check |
| --- | --- | --- |
| 2 · Vision benchmark | Compare approved vision adapters and local geometry on unseen synthetic layouts | Measure slot recall, crop quality, contamination, uncertain releases, time and cost |
| 3 · Teacher-assisted pilot | With privacy approval, test real homework photos and review tools | Compare blind teacher labels and manual versus assisted grading time |
| 4 · Expanded coverage | Add task types and cross-page reasoning one rubric at a time | Each task passes its own holdout and prior regressions |
| 5 · Broader release | Select delivery surfaces and operational controls | Verify access, deletion, recovery, monitoring and rollback |
