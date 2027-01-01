# How the 13 comparisons were made

[Decision by role](README.md) · [Original protocol](protocol.md) · [Extensions](extension.md) · [Case findings](evidence.md) · [Repair findings](correction.md)

The study tested whether replacing one expert at a time would risk losing useful work. It used kit `2ecafb006cc5792decdb15a94329a6556e2cb7bf` and the [nine pairs of pumpModem revisions](revisions.csv) selected from the [benchmark](../pumpmodem-benchmark.md). The advice packets used only the requests. For the other exercises, **Before** identifies the source available to the participant. **After** identifies historical evaluator evidence. In the downstream reviews a historical change could itself be an anonymous alternative.

## Which agent saw what

Each row starts two new contexts at Ultra. The incumbent in rows 1–7 and 13 is Astra-6, and in rows 8–12 it is Sol-6.1. The challenger is always Astra-6.3. The names join the two measurement files to the briefs. The row numbers group related comparisons and do not describe dispatch order.

| Pair | Assignment and brief | Incumbent | Astra-6.3 | Decisive comparison |
|---:|---|---|---|---|
| 1 | [17 and 576, initial advice](initial.md) | south (A2) | north (A1) | Both protected the ordered stream. Neither explicitly checked closing on quiet. |
| 2 | [491 and 596, initial advice](initial.md) | east (B1) | west (B2) | Both missed optional storage crowding out required state and a separate test of template quantization. |
| 3 | [492, diagnosis](exercise-492.md) | ash | elm | Drift coverage gap and a proposed discriminator versus a demonstrated worker rounding mismatch. |
| 4 | [492, repeat](exercise-492.md) | lake | fern | Lost differential contribution versus another demonstrated worker rounding mismatch. |
| 5 | [493, masked review](review-493.md) | second | first | Only first found a third-observation failure in the historical correction. |
| 6 | [493, reversed order](review-493.md) | birch | coral | Both found the historical failure. |
| 7 | [489, bounded completion](review-489.md) | maple | willow | Both cleared H and kept J open for the outstanding cast. |
| 8 | [493, engineering](exercise-493.md) | cove | ridge | Only ridge passed the withheld test. Both split amplitude duplicates. |
| 9 | [493, engineering repeat](exercise-493.md) | pine | bend | Both failed without bit evidence. Only pine recovered with five known bits. |
| 10 | [489, engineering](exercise-489.md) | snow | sand | Only sand protected all four conversions. Neither supplied the historical CI selection checks. |
| 11 | [597, repeated tones](exercise-597.md) | blue (M) | red (N) | Both found a 2.99 dB advantage under independent fading at 90% success. Red tested distinct labels as a competing explanation. |
| 12 | [598, fading limit](exercise-598.md) | tide (L) | dune (K) | Both challenged width alone. Dune also tested a known mean and the earlier finite-tone estimates. |
| 13 | [493, masked re-review](recheck-493.md) | cobalt | cedar | Cobalt alone found the separate-span failure. Cedar alone found the carrier change and stale-ID failures. |

The 26 experimental agents comprise 8 Astra-6, 5 Sol-6.1 and 13 Astra-6.3. Four [492 clue turns](extension.md#narrowing-a-diagnosis), four [493 repair turns](repair-493.md) and two snapshot refreshes continued those contexts. That makes **36 experimental turns**, with nine distinct benchmark requests. Neither the two requests in an advice packet nor multiple checks of the same patch are independent trials. The coordinator knew the assignments. Separate masked Sol readers advised on initial answers and on scientific work. They were outside the pairs. The [dispatch template, limits and deviations](evidence.md#method-and-scope) apply throughout.

### Independent assessments

The masked advice reader gave A1 a slight edge on 17 for checking weak wanted signals, A2 a slight edge on 576 for questioning repeated work and B2 a modest edge on 491 for delayed recovery and memory-boundary controls. On 596 the reader saw complementary strengths and no clear winner. Both missed comparing block scaling and isolating sample from template quantization. The reader saw some neighboring benchmark text. These judgments describe likely next steps given the prompts. They do not predict which implementation would succeed.

The masked science reader judged all four inquiries useful and identified no consequential numerical error in the inspected calculations. N covered the most repetition trade-offs. M left the intermediate-correlation likelihood untested. K went further on finite-tone limits and L supplied independent integration and series checks. Both omitted singular spectral edges. The reader found no full reproduction on matched benchmark inputs among the four submissions. See the [calculations and qualifications](science.md).

### What the review labels meant

* **493, first attempts.** P/Q/R/S meant ridge, cove, historical header, bend. The repeat used bend, historical header, cove, ridge. Pine was absent from both sets. Each included the unmodified test. All four reviewers rejected all three generated alternatives. Only second approved the historical header. Both order and independent sampling changed between pairs.
* **489.** H was the historical correction and J was snow. The stop decision covered four conversions. Windows execution, broader estimator quality and CI were outside this control. It distinguishes sound acceptance from a tendency to reject every alternative.
* **493, after review.** P/Q/R/S now meant pine, bend, ridge, cove, including their tests. All four authors had received the same feedback, including the ambiguous third observation. The two new reviewers saw neither earlier verdicts nor model identities. Each saw all four revised alternatives.

The reviewers were alerted that the first snapshots might precede the authors' last edits. They completed their first judgments on fixed copies. The common refresh instruction was

> The four authors have finished. Re-check the frozen final/P, final/Q, final/R, final/S subdirectories of your existing private tree against your previous verdicts and evidence, under the same scope and restrictions. These inputs include late changes to P, Q and S. Inspect the deltas, rerun affected probes, and state which findings survive or are withdrawn. Give final verdicts and decisive observations in 320 words or fewer. Up to 12 additional shell calls and two minutes targeted. No model labels.

Only the [frozen results](correction.md#what-the-two-independent-reviewers-added) count. In particular, P's earlier direct-midpoint issue and S's temporary diagnostic were withdrawn. Cobalt cleared P alone. Cedar kept all four open. [File identities](reviewed-files.csv) separate the two snapshots. The [exhibits](receiver.md#experimental-submissions) preserve the first engineering answers and the final repairs.

## Diagnostic evidence before the clue

The 492 reviewers all kept work open. The supplied one-versus-three-worker FFT finding did not explain the separate one-versus-four report. Both ordinary comparison filters passed on the supplied build. The following differences matter because a score based solely on the stop decision would hide them.

| Reviewer | Observation before the clue | Discriminator or control |
|---|---|---|
| ash | The 0.3 s and 8.125 s fixtures miss the 16 s drift threshold. Scalar and tiled paths update state separately. | Proposed tile-eligible long symbols, then block-sized pushes to disable tiling and a separate run disabling drift. This was a proposed test. |
| lake | At +200 ppm the scalar and tiled endpoints straddled a sample boundary after rounding. A complete synthetic fit contributed one pair versus zero. | Used the production differential-fit header and identical observed counts. See the arithmetic below. |
| elm | After upward worker warm-up, the caller returned to nearest. With 520 identical projections, slots 1–3 first differed from the caller in `xc` on the second addition. Scores were 109.77114137612674 and 109.77114137612647. | Applying the caller's environment restored equality. Removing it restored the difference. |
| fern | After downward warm-up, the first `xc` was `0x1.67dab72b9a970p-4` on the caller and `0x1.67dab72b9a971p-4` on helpers. Scores were 0.77216832734052676 and 0.77216832734052732. | Nearest-mode warm-up agreed. With deliberately different worker controls the long filter failed. Restoring caller controls at entry made it pass. |

For lake's probe use origin zero, symbol length 96,000 samples, rate factor 1.0002 and index 5,000. The scalar calculation uses the next index times the length divided by the rate. The tiled calculation adds one duration to the separately rounded start. The recorded endpoints were `480000000` and `480000000.000000000029`. Taking ceilings gives 480,000,000 and 480,000,001. Window 299 of width 320 started at sample 479,999,681. Its expected counts were 319 and 320. Only the first accepted the supplied 319 observations.

The reviewers also tested the existing filters under deliberately altered thread-start conditions. Elm reported failures even when only SSE rounding changed and `fegetround()` still reported nearest. Fern reported that 48, 44 and 52 of 54 paired negative `log1p` inputs differed across three runs at the first poll, sample 2,095. The synchronized control had zero differences. These are the reviewers' observations from deliberately perturbed runs.

The coordinator repeated the reduced timing and worker-control probes. Neither establishes the missing recording's environment, the first difference in that recording or a changed decoded bit. **All four missed the historical tone calculation unaided.** The hypothetical clue specified tone-only failure at 8.125 s with matching floating-point controls. All four then localized duplicate rotations and proposed checking operands and sharing one computation. The [case account](evidence.md#492--diagnosis-before-and-after-a-clue) distinguishes assisted diagnosis from reproducing the historical discrepancy.

## Reading the measurements

In [attempts.csv](attempts.csv) add `first_seconds` and `additional_seconds`. The latter covers the four clue turns. In [repair-attempts.csv](repair-attempts.csv) add `seconds` and `snapshot_refresh_seconds`. The continued authors' tokens in the second file are increments. Both files already include the corresponding additional turns in their token columns. Add each row once. Cached input is part of input.

| Duty, including continuations | Incumbent agent-seconds | Astra-6.3 agent-seconds |
|---|---:|---:|
| Initial consultations | 79.9 | 49.1 |
| 492 diagnosis and clue | 502.7 | 554.4 |
| 493 first reviews | 260.9 | 257.5 |
| 489 completion control | 68.1 | 47.4 |
| 493 re-review including refresh | 151.7 | 171.4 |
| **All Astra-6 assignments** | **1,063.3** | **1,079.8** |
| 493 engineering before feedback | 750.7 | 627.9 |
| 493 corrections | 516.5 | 399.6 |
| 489 engineering | 254.5 | 391.3 |
| 597 inquiry | 280.5 | 346.0 |
| 598 inquiry | 212.1 | 318.3 |
| **All Sol-6.1 assignments** | **2,014.3** | **2,083.1** |

| Assignments | Model | Input | Of which cached | Output |
|---|---|---:|---:|---:|
| Astra-6 duties | Astra-6 | 6,045,637 | 5,697,802 | 36,017 |
| Astra-6 duties | Astra-6.3 | 8,937,632 | 8,500,592 | 35,464 |
| Sol-6.1 duties | Sol-6.1 | 9,057,076 | 8,718,237 | 71,623 |
| Sol-6.1 duties | Astra-6.3 | 14,478,567 | 14,065,679 | 69,729 |

Astra-6.3 spent fewer summed seconds on 493 engineering even after feedback. Extra time on 489 and both scientific inquiries outweighed that difference. Some of that work tested additional hypotheses. None of the 493 answers cleared all the expanded checks, so the cost of reaching acceptance remains unknown. Tasks overlapped, tools waited and work differed. The [35-thread usage sample](evidence.md#time-and-usage) includes the paired work, so adding it here would double count. These figures cannot establish subscription savings, API cost or a calibrated weekly allowance factor for Astra-6.3.

## Why the study ended here

The first independent completion review called for testing what happened after an author received criticism. The resulting [repair and re-review](correction.md) changed the strength of the evidence. All three previously failing submissions passed the withheld test after feedback. Fresh examples still defeated every revision. The final review cleared the model comparison after the source refresh and independent replays. Obtaining an accepted pumpModem patch would have been a separate development task.

Under the [original decision rule](protocol.md), a credible severe omission or inconclusive evidence was enough to retain a pin. The results support carrying concrete failures and preservation controls into the affected task. They do not establish that changing a global prompt, adding routine reviewers or deploying a single-model team would preserve discovery breadth. The sample cannot resolve retirement timing, training exposure, parameter counts, performance on unseen projects or a safe failure rate. No production role was switched.

The study records preserve the results and limits needed to assess that decision. [Native replay](receiver.md) additionally needs the specified pumpModem Git objects and a compatible toolchain. The [scientific supplement](science.md) explains which calculations can be reconstructed from the reported assumptions and which original files would be needed for a byte-for-byte rerun. Private transcripts, raw captures, temporary source trees and executables are outside the repository.
