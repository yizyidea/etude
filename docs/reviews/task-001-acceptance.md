# Task 001 · Technical acceptance

**Accepted on 2026-12-30.** [Task brief](../tasks/001-bootstrap-and-shared-facts.md) · [Implementation diff](https://github.com/yizyidea/etude/compare/968dad5...701057c) · [Final review delta](https://github.com/yizyidea/etude/compare/e2197a5...701057c)

| Boundary | Revision |
| --- | --- |
| Planning baseline | [PR #1](https://github.com/yizyidea/etude/pull/1) merged 968dad5 into main at 6b611b1 |
| Independently approved head | `701057c3eff4fb04b600d98ada68a76126b96ba7` |
| Integrated main | [PR #2](https://github.com/yizyidea/etude/pull/2) merged the approved head at `c56d13b59798ac466d506ece5f093894cfd30540` |

The independent reviewer approved the final revision. Architecture & Planning accepted the offline example, package and tests. Both merge commits preserve ancestry. The integrated tree and approved head have identical Git tree IDs. The handoff at the reviewed head describes the earlier pending review.

## Review disposition

| ID | Outcome | Evidence or next action |
| --- | --- | --- |
| CR-001 | Resolved | Recompute facts before grading a stored exercise. Invalid keys preserve the observation and produce Needs Review |
| CR-002 | Resolved | The same verification prevents release of a damaged solution |
| CR-003 | Deferred | Decide how to explain impossible quality and number combinations before learner-facing interval grading |
| CR-004 | Resolved | Regression tests cover spelling, octave, revision and blank input boundaries |

The independent reviewer reported testing 11 damaged keys and 33 affected grading cases. The integration check separately used a fresh export of main, a new virtual environment and locally cached packages. With uv 0.14.0 and Python 3.12.16, offline locked sync, 51 pytest cases, Ruff lint and format, strict mypy, the interval example and diff checks passed. The example reported one correct attempt after a separate solution request. No live model, web interface or image workflow was tested.

## Open follow-up · CR-003

Architecture & Planning and the owner should decide whether clear but impossible labels such as P3, M5 and m1 should keep Incorrect with a specific teaching reason. Currently they receive Incorrect. Contrast these with ambiguous input such as M? and add regression cases when the rubric is decided. Keep this separate from Task 002.
