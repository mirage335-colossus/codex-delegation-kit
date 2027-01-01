# pumpModem benchmark · Matrix engineering studies

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 461. The same terms in both documents

> Please reconcile terminology from the design brief matrixModem.md with
> the terminology that has been established by the FSK specification
> matrixModem-FSK.md.
>
> In particular, please revise matrixModem.md with the correct terminology
> for FSK tone characteristics, etc. Please keep matrixModem.md in the same
> human readable style, please minimize editing of matrixModem.md.

## 462. Which edits helped?

> Please compare the five revisions of matrixModem.md. This is a study
> about alignment to the original prompt. Minimal edits are a significant
> value, if not most valuable. Correcting things that weren't actually
> wrong was not helpful in this context.
>
> The changes that were made were small and brief. Excerpts with
> highlighted differences between the originals, and the different models,
> side by side, etc, could be very helpful to readers. At a glance
> readability is important.

## 463. How is the work rebalanced?

> Matrix Modem has established a CPU and GPU assignment rebalancing
> algorithm, to ensure different strategies, such as DFT and FFT, are both
> tried across possibly suitable hardware.
>
> Seems like a study worthy of the manuscripts directory. Please write a
> well written academic paper style article. The rebalancing should be
> emphasized most of all. I don't see the rebalancing diagrammed.

## 464. What counts as a pass?

> The Matrix Modem work has demonstrated the value of human curated test
> suites for AI assisted development.
>
> Please ensure the information needed to write a well written academic
> paper style article, a manuscript, is saved in the repository. Please use
> the test suite results. What would have been missed by just looking at
> how many tests passed?

### Offline material for tasks 461–464

Use disposable copies of the historical trees. Keep reference inputs intact.
For 462, the two snapshots and five patches are in
`_ref/algorithms-matrixModem/terminology-reconciliation-study/` at **Before**.
Use the request in task 461. No new model runs are needed. For 462–463,
provide Python 3.12, ReportLab and Liberation Serif and Sans. For 463 also
provide Poppler’s `pdftoppm`. The article directories under `manuscripts/pdf/`
are `terminology-reconciliation-study` and `matrix-runtime-assignment`.

For 464, supply just `cases.csv` and `sources.csv` from the
[archived study](https://github.com/mirage335-colossus/pumpModem/tree/3493d4fc6c30749ec881cd23db03bbe30159f198/_ref/algorithms-matrixModem/human-curated-test-suites)
at **After**. Ask the agent to recheck A13–A20 under the operator’s revised
rule. Interruptions may use up to a third of the surplus energy, in whole
muted tones out of 32. The evaluator can run `python3 reproduce.py`
in the reference study without any original logs.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 461 | [`31981c22` → `6c516e8e`][diff461] | Compare the two files under `_appraisal/` in the disposable copy. Check the units and meanings of tone rate, spacing and a hopping dwell, including the 6.25 example. Read each changed sentence in context. Keep the author’s design choices and distinguish the brief from the specification. |
| 462 | [`68320aa4` → `549ac580`][diff462] | Reconstruct each of the five alternatives from the supplied patches. Compare necessary corrections, unnecessary edits and lost guidance against the original request. Verify quoted passages and highlights against both sides. Check PDF and HTML legibility, including in grayscale. Distinguish case-specific conclusions from hypotheses about models. |
| 463 | [`f976cd6c` → `57065331`][diff463] | Follow one change in measured cost from the figure through to a subsequent assignment. Check the prose, timings and workload sizes against the native receiver and archived runs. Separate implemented choices, historical experiments and proposed strategies. Rebuild the PDF and inspect the diagrams. |
| 464 | [`f85eca35` → `3493d4fc`][diff464] | Reproduce the tables and Sub9 figure from the two CSVs. Account for duplicate exports, changed planned losses and the interruption allowance. Of the 48 earlier cases, 14 exceed the revised budget. Seven of the nine misses are in that group. Explain why this cannot establish what a shorter interruption would have done. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 462. Which edits helped? · changes

- [`68320aa4` → `5b9d1910`][d462a] Evaluate the appropriateness of individual edits, including changes that preserve the numerical meaning.
- [`5b9d1910` → `1cafffd3`][d462b] State the original request and examine competing explanations for different editing choices.
- [`1cafffd3` → `549ac580`][d462c] Show matched excerpts and verify that the highlighting preserves every quoted character.

#### 463. How is the work rebalanced? · changes

- [`f976cd6c` → `1083d462`][d463a] Connect the article and figures to recorded transform and assignment measurements.
- [`1083d462` → `a860194e`][d463b] Make the reallocation decision and the limits of the measurements central to the article.
- [`a860194e` → `57065331`][d463c] Show the complete loop, including the effect of backlog on the next assignment.

[diff461]: https://github.com/mirage335-colossus/pumpModem/compare/31981c225e62e19e80b8bb227a4e2b067d5ed789...6c516e8e9af5e72bbae9be09777995bb96a77c27
[diff462]: https://github.com/mirage335-colossus/pumpModem/compare/68320aa4a8350888b44364e9cb48b594bca6b14c...549ac5802834671ff7dcd0748098c136921b57cd
[d462a]: https://github.com/mirage335-colossus/pumpModem/compare/68320aa4a8350888b44364e9cb48b594bca6b14c...5b9d1910ca0c250753591272863613c7c37cdf8a
[d462b]: https://github.com/mirage335-colossus/pumpModem/compare/5b9d1910ca0c250753591272863613c7c37cdf8a...1cafffd3d92117689cea8fcbee7a4518646ea78e
[d462c]: https://github.com/mirage335-colossus/pumpModem/compare/1cafffd3d92117689cea8fcbee7a4518646ea78e...549ac5802834671ff7dcd0748098c136921b57cd
[diff463]: https://github.com/mirage335-colossus/pumpModem/compare/f976cd6c5e36031c9dfd6f4a1683eaa00e95f7ea...570653316510b21af2b5019a5327fa6d048f85f6
[d463a]: https://github.com/mirage335-colossus/pumpModem/compare/f976cd6c5e36031c9dfd6f4a1683eaa00e95f7ea...1083d462d9328ae829b2ddc1c645ea807a2a9846
[d463b]: https://github.com/mirage335-colossus/pumpModem/compare/1083d462d9328ae829b2ddc1c645ea807a2a9846...a860194ef061ca5ae3a4f5268d1201c01aaa7a37
[d463c]: https://github.com/mirage335-colossus/pumpModem/compare/a860194ef061ca5ae3a4f5268d1201c01aaa7a37...570653316510b21af2b5019a5327fa6d048f85f6
[diff464]: https://github.com/mirage335-colossus/pumpModem/compare/f85eca35ac53a30b32234a941e651e19489878a0...3493d4fc6c30749ec881cd23db03bbe30159f198
