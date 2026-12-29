# Architecture (Provisional)

> Status: **Provisional — tech stack and providers not yet selected.**

## Core capabilities (v0)

1. **Learn:** Explain music theory concepts clearly at the learner's level.
2. **Grade:** Read and evaluate homework answers, flag uncertainty instead of guessing, and explain mistakes accurately.
3. **Practice:** Generate new, targeted practice questions based on homework topics and observed errors.

## Local vs. Cloud boundary

| Environment | Allowed / Best for |
| --- | --- |
| **Cloud agents** (e.g., Codex Cloud) | Code changes, refactors, deterministic music-theory logic, docs, offline tests using synthetic/anonymized `tests/fixtures/` |
| **Local agents** (e.g., Antigravity, local CLI) | Tasks requiring `data/local/` assets, local servers, browser inspection, or local API credentials |

## Guiding principle

Separate **deterministic music-theory checks** (exact intervals, scales, chords, key signatures) from **probabilistic model steps** (reading images, explaining concepts, generating exercises) so core correctness can be tested offline.
