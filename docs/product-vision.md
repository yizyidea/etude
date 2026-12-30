# Product vision

Etude is an **AI Music Theory Tutor**. Students are the primary users. Parents and teachers support their learning. All three use the same core engine for Learn, Grade and Practice.

Etude teaches general Western music theory across all three capabilities. A textbook or exam syllabus may supply context without defining the core curriculum or scoring rules.

Students can start a conversation with a question, a practice request or an answer to check. In the same conversation, they can ask “Why?”, request another example and submit a new answer without switching modes.

```mermaid
flowchart LR
    L["Learn"] -->|Try a new example| P["Practice"]
    P -->|Submit an answer| G["Grade"]
    G -->|Explain a verified mistake| L
    G -->|Retry the skill| P
```

**Learn.** Ask a question without uploading homework. Explore an explanation at the learner's level, inspect a notation example and ask a follow-up. Success means the learner can apply the idea to a fresh problem.

**Grade.** Phase 1 checks structured responses and explains the decision. In the later photo workflow, account for each exercise and response, show what the student wrote, explain any verified error and identify what needs a clearer image or a human decision. Support varied books, handwriting and capture conditions without preset page coordinates.

**Practice.** Choose a topic and difficulty directly or start from a confirmed finding. Solve a new exercise with a checked answer key, get feedback and try again. A single wrong answer can motivate a retry without establishing a persistent misconception.

## Teaching behavior

| Student situation | Default response |
| --- | --- |
| Asks about a concept | Explain directly and illustrate with a checked example |
| Gets stuck during practice | Offer a hint or guiding question that leaves the student a step to solve |
| Submits work | Identify any confirmed error and explain why. Ask for clarification when evidence is insufficient |
| Explicitly asks for the answer | Provide the complete worked solution for the identified exercise, including the reasoning |

A request for a solution can come before an attempt. Keep the original prompt free of the key and distinguish a worked example from an independent attempt.

## Pilot and open questions

**Proposed grading pilot.** A teacher checks a draft report against the source crops, corrects a reading or rubric, and approves feedback. A student sees a concrete reason and can retry. A parent sees which items need a new photo or teacher help. Keep unverified results out of mistake histories and practice recommendations.

**Assumptions to test.** Teachers save time even after checking uncertain work. Students can use a spelling explanation on a fresh problem. Families can act on retake instructions. Compare teacher time with manual grading, then observe independent retries and successful recaptures. Earlier trials measured none of these outcomes.

**Open questions.** Who may share student work and feedback with others? Which conventions, acceptable variants and partial credit apply? What review burden and risk of wrongly marking a correct answer are tolerable? Persistent profiles and automatic grade publication remain deferred. Free conversation and follow-up questions are required from [Phase 1](roadmap.md).

## Long-term questions

Saved for future discussion. These questions add no Phase 1 deliverables.

| Area | Question to revisit |
| --- | --- |
| Languages | Should both the interface and theory terminology support Chinese and English? |
| Audio | Should students hear individual notes and chords? Would MIDI or another playback approach fit? |
| Learning history | What progress, if any, should persist across sessions, with what permissions and deletion controls? |
| Learner levels | How should the tutor adapt explanations and difficulty across levels over time? |
| Learning materials | Should students upload textbooks as references? What uses and retention would be permitted? |
| Multiple providers | Multi-provider support is already required. Which providers and models should be offered over time? |
| Local models | When would local inference meet teaching quality, privacy, hardware and cost needs? |
| Commercialization | Should Etude become a commercial product, and who would pay for which capabilities? |
