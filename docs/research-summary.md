# Research transfer from Egg-001

Evidence reviewed through experiment 009 (2026-12-29). Source names below identify archival records. Etude needs no access to them at runtime. This review checked stored results offline without rerunning image inference.

## What was observed

The archive README, discovery register and architecture hypothesis describe an exploratory tutor. The 001–004 reviews found that repeated tool results could double-count an answer, a partial response could look complete and later model calls could see the key. Even the interval checker had four exceptional or incorrect outcomes in 2,161 boundary cases. Keep an independent item inventory and test theory boundaries.

| Trial | Method and result on the recorded sample | Limit or failure that affects design |
| --- | --- | --- |
| 006 OpenCV | Projection, staff straightening and connected components found 6/6 staves and matched accidental type/count in 31/32 cells in about 199 ms on one tuned page. | One extra sharp. Alternating clefs and eight columns assumed. Synthetic center refinement helped sharps but hurt flats. Handwritten positions lacked truth. |
| 007 benchmark | Whole page, labeled crops and masked crops each matched 34/34 counts on that page. Local extraction matched 33/34 and then 0/4 scale sequences on a new page despite finding all staves. | An early mask leaked labels. Mixed pages exposed a duplicate staff. Counts cannot verify pitch placement. No consistent masking advantage established. |
| 008 pitch | Vision transcribed two pages. music21 checked chord spelling and bass or directed transposition. Whole page matched 18/19 clear items, both row variants 19/19. | A bass pitch reading changed the result. Four ambiguous chords excluded. Fixed clefs, crops and manually entered prompts. |
| 008.1 batch | Full pages matched 212/214 verifiable transcriptions across 225 responses. Separate cross-page solving gave 211/214 verdict agreements including one abstention among the three discrepancies. | A low ledger note was misread. Solver and student both gave a minor third for B-flat to D, creating a false acceptance. Handwriting remained visible to the solver. |
| 008.2 review | Blind rereads of 40 completion and boxed interval items plus local interval calculation caught both known errors. 206/214 verifiable items remained automatic. | Eight of eleven unclear references still received verdicts. Adding chords still missed five and raised serial time 57.8%. Agreement can repeat a mistake. |
| 008.3 layout | Multi-angle detection and deduplication improved full-page staff matches from 34/64 to 63/64 with expected counts. Including the close-up, 45/48 crops passed visual screening. | Edge accidentals and ledger notes risked clipping. Labeled vs masked crops matched 37 vs 36 of 38 clear readings. Structure was supplied. |
| 008.4 structure | A thumbnail model predicted task order and staff grouping on 15/15 images including one repeat detail. Local geometry matched 65/66 staves. | Only 51/54 blocks usable (45 staff, 6 text). Edge and neighbor contamination remained. Same book and tuned parameters. No per-response recall test. |
| 009 end to end | Fresh structure, local crops, transcription, solving and selective checks caught three of four known initial verdict errors. | Known counts, ordering, page pairs and fixed answers remained. A broad authentic cadence was rejected against a subtype. |

## Audit of 009

Recounted 225 distinct page/group/position records from the item table. Columns describe final actions. References are provisional visual judgments.

| Reference | Marked correct | Marked incorrect | Referred |
| --- | ---: | ---: | ---: |
| Correct | 175 | 1 | 3 |
| Incorrect | 0 | 32 | 3 |
| Unclear | 4 | 5 | 2 |

- Agreement among verifiable automatic decisions was 207/208 (99.52%). Automatic coverage was 208/214 (97.20%). Correct automatic decisions covered 207/214 (96.73%).
- Referrals were 8/225 (3.56%). Of 217 automatic decisions, nine had unclear references, seven in drawn chords. Their correctness is unknown. Referring all nine would yield 17/225 (7.56%) in hindsight. The system could not identify them in advance.
- The 25 serial calls totaled 334.37 seconds. Wall time was 340.57 seconds for 14 pages plus a repeated close-up, or 24.33 seconds per page amortized. Repricing saved usage at the experiment's hypothetical USD 2.50/0.25/15 per million uncached input/cached input/output tokens gives $1.004835 total, about $0.0718 per page. Neither a bill nor a single-upload latency estimate.

## What remains unverified

These trials reused pages and provisional labels, sometimes reviewed after seeing predictions. Model versions were unpinned. The evidence supports testing hybrid localization and bounded review. It cannot establish independent key resolution, safe abstention, performance on unseen books, teacher agreement, economic viability or learning gains. Test these separately under the [evaluation protocol](evaluation.md).

Audit trail within the archive: numbered experiment READMEs, 008.1 analysis, 008.2 audit, 008.3 crop comparisons, 008.4 pipeline and page reports, 009 method, tasks, grade, items, metrics, request and elapsed logs. The 009 item table governs this recount. Its 179 correct and 35 incorrect reference totals match the earlier 008.2 aggregate. The samples overlap, so avoid pooling counts across runs.
