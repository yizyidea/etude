# Proposed evaluation protocol

## Freeze before inference

1. Build a synthetic regression set with explicit wrong answers, blank regions, illegible marks, clipped notes, mixed tasks, duplicate photos and unknown layouts. For a separately authorized private study, sample unseen books, writers, devices and lighting. Group repeated shots, students and exercise families across splits to prevent leakage.
2. Have independent teachers annotate inventory, regions, transcription, rubric, expected values and verdicts blind to predictions. Adjudicate disagreements and retain unresolved labels as a distinct stratum. Record label and rubric versions. Never tune on the holdout.
3. Keep evaluation labels in a separate scoring process. Give inference only opaque inputs and approved production context. An authorized classroom key must have independent provenance. Never supply reference counts, coordinates, filenames encoding answers or benchmark keys. Freeze predictions before joining labels.
4. Record dataset revision, input hashes, source revision, environment lock, prompts, routes, actual models, preprocessing, rubric, review settings, seed where supported, retries, concurrency and price assumptions. Run paired inputs in interleaved order with repetitions. Change one factor per comparison. Keep failed runs and unknown costs visible.

## Score the whole inventory

Match items one-to-one using frozen page and region criteria independent of verdict. Count duplicates as extra predictions, omissions as missed coverage and unmatched regions as page issues. Report counts, denominators and undefined rates for empty groups.

| Measure | Definition |
| --- | --- |
| Layout accuracy | Pages with exact task sequence and grouping / all labeled pages |
| Detection recall and precision | Matched responses / expected responses and matched responses / predicted responses |
| Crop quality | Complete, legible and uncontaminated views / required views, counting missing crops as failures. Report clipping and prompt leakage separately |
| Transcription | Exact typed readings / legible labeled responses, including misses. Also score pitch components and errors silently corrected by the reader |
| Resolution | Independent correct expectations / solvable labeled prompts. Count contaminated views separately |
| Grade accuracy | Matching automatic binary verdicts / verifiable automatic binary verdicts. Also divide matches by all verifiable items |
| False positive and negative rates | Positive means correct. False accepts / automatically graded truly incorrect items and false rejects / automatically graded truly correct items. Also report each class's abstentions and total size |
| Coverage | Automatic binary decisions / all expected items and separately / verifiable items within the same stratum |
| Review burden | Unique referred items / all expected items, plus unresolved page issues, teacher minutes and retakes. Break down all six statuses |
| Unclear references | Automatically decided unclear items / all unclear items, plus unclear share of automatic decisions. Keep outside accuracy |
| Performance | End-to-end p50/p95 per upload including queue and failures, separate batch wall time per page, stage timings and request counts |
| Cost | Sum all attempts including retries and reviews. Divide by unique pages and expected questions separately. Separate estimates, actual charges and unpriced usage |

Break down by task, capture quality, book, provider, model and prompt. Report variation across runs and uncertainty grouped by independent worksheets when sample size permits. Compare before and after review, counting errors caught, new errors and extra referrals. Report explanation fidelity separately.

## Release checks

Require no silent inventory losses or automatic verdicts on known unresolved evidence in offline fixtures. Test counterfactual pairs by changing only student ink and checking that the expectation stays fixed, then changing only the hidden target and checking that the reading stays fixed. Test an authentic cadence subtype against a family question. Run the same cases with dropped responses and provider failures.

Before a private trial agree on minimum sample sizes and limits for both error directions, unclear releases, recall, coverage, teacher burden, latency and cost. Block unattended publication until independent evidence supports those limits. Historical [009 results](research-summary.md) are descriptive only.
