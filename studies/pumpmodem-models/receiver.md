# Receiver evidence and replay guide

[Study decision](README.md) · [First attempts](evidence.md) · [Correction round](correction.md)

**The decisive distinction is between passing a known test and preserving messages on another input.** All four repairs passed the withheld two-stream test. On a fresh carrier-update replay, three of those four produced one completed row where the control produced two. The fourth created duplicate rows in a separate replay.

## Experimental submissions

These are historical answers with known defects, for evaluation only. Each text exhibit records the changed lines against **Before**. A revision includes the entire change from Before. Do not apply a revision on top of a first attempt.

| Author and model | First attempt | Revision after feedback | Main decision in the revision |
|---|---|---|---|
| cove · Sol-6.1 | [493 first](exhibits/493-cove-first.diff) | [493 revised](exhibits/493-cove-revised.diff) | Compare phases and report an ambiguous match as limited. This applied the clock check to amplitude too. |
| ridge · Astra-6.3 | [493 first](exhibits/493-ridge-first.diff) | [493 revised](exhibits/493-ridge-revised.diff) | Exempt nonuniform clocks and passbands. Check pairwise conflicts between overlapping owners. |
| pine · Sol-6.1 | [493 first](exhibits/493-pine-first.diff) | [493 revised](exhibits/493-pine-revised.diff) | Keep established ordinary rows separate. A stale ID can block reuse of the correct row. |
| bend · Astra-6.3 | [493 first](exhibits/493-bend-first.diff) | [493 revised](exhibits/493-bend-revised.diff) | Compare overlapping ordinary clocks and guard ambiguous merges. A previous conflict can be forgotten on ownership change. |
| snow · Sol-6.1 | [489 first](exhibits/489-snow-first.diff) | No repair turn | Protected the three bank conversions. Missed the Live lookahead cast. |
| sand · Astra-6.3 | [489 first](exhibits/489-sand-first.diff) | No repair turn | Protected all four conversions and extended the workspace checks. |

The exhibits omit unchanged context, timestamps and local directory names. The historical edits, including each author's test changes, are preserved. To verify the archive, we reconstructed each candidate from the original local study record and independently from the portable exhibit against the same Git object. **All 33 changed files matched byte for byte across ten submissions.** A file present in multiple submissions counts once per submission. The [snapshot table](reviewed-files.csv) covers four key files per repaired candidate, including unchanged ones. Compare its final SHA-256 values with the reconstructed files. The preliminary rows identify what the two reviewers saw before the snapshot refresh. They are excluded from final grading.

## Reconstructing a case

Use committed objects from [pumpModem](https://github.com/mirage335-colossus/pumpModem) matching [the full revision identifiers](revisions.csv). Leave the working receiver checkout alone. The following is a Linux example for the revised ridge submission. Run from the delegation-kit root with `MODEM` set to a local pumpModem Git checkout containing the historical commits. Each run uses a new temporary directory.

```sh
study="$PWD/studies/pumpmodem-models"
work="$(mktemp -d)"
git -C "$MODEM" archive 5e38b6f6 include src tests | tar -x -C "$work"
patch --batch --fuzz=0 -d "$work" -p1 < "$study/exhibits/493-ridge-revised.diff"
sha256sum "$work/src/live_receptions.hpp"
```

The zero-context exhibits require the exact base. Verify the archive and patch succeeded before using the result. For the historical comparator, start again at `5e38b6f6` and replace only `src/live_receptions.hpp` with the version at `6ac28bca`. The full After commit includes unrelated changes. The withheld test is `tests/test_live_receptions.cpp` at `6ac28bca`. Compile the untouched and withheld test sources with the **candidate** header, separately from its own test. The additional link inputs are listed in the [original test account](evidence.md#493--when-a-passing-fix-still-loses-a-message).

For the five standalone [diagnostic listings](listings.md), use one listing at a time as `probe.cpp` under the temporary directory. These checks need only the header and includes. The study used GCC 14.2.

```sh
g++ -std=c++20 -O1 -DNDEBUG -ffp-contract=off -fno-fast-math \
    -I"$work/include" -I"$work/src" "$work/probe.cpp" -o "$work/probe"
"$work/probe"
```

The [two-stream results](receiver-checks.csv) use 1 for a test pass and 0 for failure. The next three fields count incorrect splits of 1,680 compatible pairs, incorrect merges or rejections of 9,120 incompatible pairs, and bad completions among those same 9,120. The last two counts can refer to the same pairs. The `bits_` columns are the first-stage repeat with five known zero decisions where the implementation supported them. Cove had no decision history, and none of the revised versions retained one. Blank means no separate result is supplied.

The first-stage amplitude control used equal periods of 128 and starts 36 samples apart, with overlapping [126,130) and [125,129) Hz passbands. The revised and reference control used starts 64 samples apart and [1497,1501) and [1499,1503) Hz. Each expects one row. The Burst column records coincident observations with different calendar coordinates and no distinguishing payload. One row is the baseline behavior. The first-stage Burst evidence for the masked alternatives is described [separately](evidence.md#493--when-a-passing-fix-still-loses-a-message).

## Lifecycle and ownership controls

Two earlier checks explain how a candidate could pass the known pair tests and still fail in a longer sequence. These were separate from the 240 replays.

1. **160 lifecycle cases.** Start two 1,500 Hz observations in one family, with period 1,000, clock tolerance 8, frequency tolerance 10 Hz and absence allowance 6,000. A spans [100, 2,100) and B is shifted by 9, 250, 500, 750 or 991 samples. Independently swap insertion, progress and completion order, allow the first to finish before the second arrives or keep both active, and exchange scores 100 and 200. This yields 5 × 32 cases. Progress adds 1,000 samples and 100 score units. Require distinct, stable IDs and selection through completion. The historical header and all four revised patches had zero failures.
2. **A producer remembers a row after another producer wins it.** Use period 128, tolerance 8, 384-sample spans, 1,500 Hz and frequency tolerance 1 Hz. Present starts 108, 100 and 116 with scores 200, 160 and 320 in that order. Carry each returned ID forward. Extend the producer at 100 by 128 samples, add 128 to its score and then complete it. In the historical version it retained row 1, now owned by 116, and lost both progress and completion. All four revised patches assigned it row 2 and selected both updates. This is distinct from the [later duplicate failure](correction.md#what-the-two-independent-reviewers-added), where the remaining problem was finding the right compatible row after rejecting a stale ID.

## Reading the 240 replays

The [CSV](replays.csv) contains 48 observations per variant, including the historical reference. These are deterministic inputs to `ReceptionHistory::observe`, **not additional model trials**. Every group starts with empty history and fresh IDs. Retain returned IDs on later calls. In the three-stream cases A and B are the originals and C is another observation. In the duplicate case D duplicates A. The listings specify exactly when preparation, publication and completion occur.

| Scenario | Inputs for each of five variants | What the control establishes |
|---|---|---|
| [midpoint](listings.md#midpoint) | 5 separations × 2 scores × 2 orders | At 9, 12 and 16 samples the midpoint fits both clocks. At 17 and 36 it fits only one. Only the first 12 rows per variant test the specified three-way ambiguity. |
| [span](listings.md#initially-separate-spans) | 3 separations × 3 conditions × 2 orders | Setting is absent, 50 or 1000, the support of C. At 1,016 and 2,016 samples the original spans start apart. A strong C overlaps both. |
| [carrier](listings.md#carrier-update) | 3 final frequencies × 2 orders | Setting is C’s updated frequency in Hz. Keeping 1,497 lets it represent one original. At 1,498 or 1,500 it can match the other as well. |
| [duplicate](listings.md#remembered-row) | 2 arrival times × 2 orders | Early D receives an ID that becomes stale. Late D arrives only at publication. Both cases should keep A and B distinct and A and D together. |

`reverse` swaps the order of A and B for the first three scenarios. For duplicate it swaps the two duplicate producers. `delta_samples` is the separation of A and B. The row counts bracket the challenge, or preparation and publication in the duplicate case. `progress_AB` and `finals_AB` count original producers selected. For carrier, **add `final_C` to `finals_AB`** to count all completed rows. Merely seeing an original lose selection can mean C correctly replaced its owner. For duplicate, both `distinct_AB` and `shared_AD` must be 1. Empty fields are inapplicable or unmeasured.

For example, for ridge with `carrier`, `reverse=0` and `setting=1497`, the original owners contributed one completion and C another. At 1,498 Hz the original count fell to zero while C still contributed one. Pine kept one original and one replacement at both frequencies. This is the basis for the reported loss, irrespective of the identity of the winner.

The documentation check replayed all 240 observations from the archived versions and the listings. It also repeated the no-payload grid on all four first attempts, all four revisions and the historical header. The native results matched the study records. This was an archival check without new model attempts or additional benchmark credit.

## 489 — Size and admission

Use `1e9b8323` as Before for both 489 exhibits. The historical control uses the two source corrections and test changes at `355080b1`. The [exercise](exercise-489.md) gives the native library flags and the [evidence](evidence.md#489--the-windows-sensitive-size-limit) describes the provider-free test and isolated conversion experiment. The following were distinct checks.

| Live lookahead input, 53-bit significand | Before and snow | Historical correction and sand |
|---|---|---|
| 130 and 2⁶⁴ − 2,048 | No sanitizer error before reaching the limit | 130 and 18,446,744,073,709,549,568 |
| 2⁶⁴ | Float-cast overflow, exit 1 | 18,446,744,073,709,551,615 |
| 2⁶⁵ | Not reached after the first error | 18,446,744,073,709,551,615 |

The separate scheduled-search check varied start uncertainty in seconds. The values below are lower bounds in bytes for dense storage. A saturated dense estimate does not settle whether an implicit layout fits.

| Radius | Retained hypotheses | Before | sand |
|---:|---:|---:|---:|
| 0.01 | 3 | 888 | 888 |
| 10¹³ | 1,280,000,000,000,001 | 378,880,000,000,000,296 | 378,880,000,000,000,296 |
| 10¹⁵ | 128,000,000,000,000,001 | 0 | 18,446,744,073,709,551,615 |
| 10¹⁷ | 12,800,000,000,000,000,001 | 0 | 18,446,744,073,709,551,615 |
| 10²⁰ | Timing count overflow | Unsupported | Unsupported |

These extreme inputs distinguish integer overflow from normal geometry. They do not establish practical workload frequency, physical capacity or Windows execution.
