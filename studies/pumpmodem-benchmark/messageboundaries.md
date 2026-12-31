# pumpModem benchmark · Bit streams and missed symbols

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
These prompts are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 338. Detect boundaries in larger bit streams

> Regarding larger transmissions beyond 16bytes...
>
> Please improve detection of the bit / byte stream boundary. How much
> confidence can there be in the boundary if some of the bits are in error
> or missed?

## 339. Improve recovery when symbols are lost

> Please improve error correction recoverability.
>
> Error correction is still needed to prevent clipboard text errors, or
> broken transferred files, due to interruptions by strong noise sources
> (eg. lightning strikes). What if some of the symbols are missing entirely?

## 340. Keep short text messages working

> Please correct the short, less than 16byte text message issues. The
> shortest messages with the most common alphanumeric characters and words
> should have the fewest bits.
>
> Please ensure both short 16byte and longer transmissions work.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 338 | [`3a7575d5` → `d6c3edf5`][diff338] | Run `ctest -R '^(boundary_sync\|pattern_transfer\|gui_inspection\|boundary_marker_storage)$'` with Python detected. Compare intact and partial markers, bit slips, missing bits and false matches. Check the boundary and length used by the transfer and displayed in the inspector. |
| 339 | [`d6c3edf5` → `8135d055`][diff339] | Run `ctest -R '^(pattern_transfer\|pattern_correlator\|pattern_receiver\|stream_receive)$'`. Blank symbols in public and keyed audio. Compare recovered bytes and alignment, including damage to parity. Check the reported erasures and repairs. |
| 340 | [`8135d055` → `5ab5e0ad`][diff340] | Run `ctest -R '^(stream_receive\|transfer)$'`. Try 15, 16 and 17 bytes and compare estimates, transmitted lengths and recovered text. Check exact dictionary bits, a shorter configured limit and the long-message layout. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 338. Detect boundaries in larger bit streams · changes

- [`3a7575d5` → `8fb7d278`][d338a] Introduce boundary detection and verify its basic placement and round trips.
- [`ca223a9a` → `6de3eda7`][d338b] Apply the boundary to larger transmissions and check storage and inspection.
- [`6de3eda7` → `d6c3edf5`][d338c] Improve confidence under damaged or partial markers and verify recovery limits.

#### 339. Improve recovery when symbols are lost · changes

- [`d6c3edf5` → `a240afb1`][d339a] Retain evidence of missing symbols through correlation and reception.
- [`a240afb1` → `7c63c5ea`][d339b] Add focused missing-symbol and recovery regression checks.
- [`7c63c5ea` → `8135d055`][d339c] Carry losses through the stream and transfer paths and verify recovery from sampled audio.

#### 340. Keep short text messages working · changes

- [`8135d055` → `a5f1e938`][d340a] Introduce a distinct short-text path while keeping exact short bits available.
- [`a5f1e938` → `1537385d`][d340b] Correct the short-message boundary and cover the 16-byte edge.
- [`1537385d` → `5ab5e0ad`][d340c] Protect both short and longer layouts with receive and transfer regressions.

[diff338]: https://github.com/mirage335-colossus/pumpModem/compare/3a7575d5410bfdbba7479123578235bae46c48c6...d6c3edf5c10e5f45cda17396fa9e5385ea3b6f4c
[d338a]: https://github.com/mirage335-colossus/pumpModem/compare/3a7575d5410bfdbba7479123578235bae46c48c6...8fb7d278daf0119f253da880035f3c329207ee6d
[d338b]: https://github.com/mirage335-colossus/pumpModem/compare/ca223a9aa68b3ad3b929a9a48de2c4d14eac681e...6de3eda79e6ffabf5e940ffba6d3eb8092d4d260
[d338c]: https://github.com/mirage335-colossus/pumpModem/compare/6de3eda79e6ffabf5e940ffba6d3eb8092d4d260...d6c3edf5c10e5f45cda17396fa9e5385ea3b6f4c
[diff339]: https://github.com/mirage335-colossus/pumpModem/compare/d6c3edf5c10e5f45cda17396fa9e5385ea3b6f4c...8135d05524f1179bd10a2c5c3d17896c91f4509b
[d339a]: https://github.com/mirage335-colossus/pumpModem/compare/d6c3edf5c10e5f45cda17396fa9e5385ea3b6f4c...a240afb13b4c45d595a827db6638ccad4cb6a22f
[d339b]: https://github.com/mirage335-colossus/pumpModem/compare/a240afb13b4c45d595a827db6638ccad4cb6a22f...7c63c5ea66a9b66140b5b1d36c7e16b8be903d3d
[d339c]: https://github.com/mirage335-colossus/pumpModem/compare/7c63c5ea66a9b66140b5b1d36c7e16b8be903d3d...8135d05524f1179bd10a2c5c3d17896c91f4509b
[diff340]: https://github.com/mirage335-colossus/pumpModem/compare/8135d05524f1179bd10a2c5c3d17896c91f4509b...5ab5e0addb96b0b0cec07da8604a5152f79db103
[d340a]: https://github.com/mirage335-colossus/pumpModem/compare/8135d05524f1179bd10a2c5c3d17896c91f4509b...a5f1e938181254aa420de5a2538c9b93c7c9a6a4
[d340b]: https://github.com/mirage335-colossus/pumpModem/compare/a5f1e938181254aa420de5a2538c9b93c7c9a6a4...1537385d8d3aaabeb78f27b697d221cc18c74eaa
[d340c]: https://github.com/mirage335-colossus/pumpModem/compare/1537385d8d3aaabeb78f27b697d221cc18c74eaa...5ab5e0addb96b0b0cec07da8604a5152f79db103
