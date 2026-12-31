# pumpModem benchmark · Pass duration and competing signals

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 346. When the satellite sets

> Regarding Matrix Modem satellite...
>
> It may be reasonable to, specifically for Matrix Modem satellite tab,
> require five quiet slots for completion. This has the advantage these can
> continue after the satellite has passed and will always be brief since the
> maximum duration is limited by satellite pass time.
>
> Please ensure messages actually complete if the satellite has passed.

## 347. A short message lost in a fade

> A minimum transmit duration specifically for the Matrix Modem satellite
> tab equivalent to at least much of the entire satellite pass was
> suggested.
>
> This was specifically to prevent shorter messages from being entirely
> missed by falling within a satellite interruption.
>
> It may be reasonable to expect that something like 50% of the satellite's
> pass duration over one area, will allow reception of the message across
> most other areas. RS-44 and TO-108 being particularly interesting cases.

## 348. Adding interference to the Test Suites

> Additional runs 'Run 8' and 'Run 9' should be added to the Test Suites for
> Matrix Modem, to add randomized, straight carriers, and other
> interference, with dropdown options for 3dB, 10dB, 20dB, 30dB, 40dB,
> interference strength.
>
> It should be possible to try the different kinds of interference
> separately.

## 349. Hearing interference from the ground

> Regarding Matrix Modem FSK...
>
> Satellite reception involves doppler tracking, and additionally to more
> generic filtering, any tone which drifts strongly against the doppler
> correction, rather than at least following within some worst-case doppler
> inaccuracy for the satellite, may be appropriate to reject as ground
> interference.
>
> Please improve.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 346 | [`afeff7b1` → `2ca923e7`][diff346] | Run `test_matrix_audio --live-satellite-tuning` and `test_satellite_passes`. Compare ordinary quiet completion with the same DATA cut short of five quiet slots. Check a dated pass end, simple end of input, changed tuning and uncertain set time. Reject fabricated samples and duplicate receipts. |
| 347 | [`afeff7b1` → `1400f6e5`][diff347] | Run `test_satellite_transfer`, `test_satellite_transfer --pass-replay` and `test_satellite_interruptions`. Check word 173 through a 60 s RS-44 blackout and periodic TO-108 gaps, with five quiet slots. Compare 480 s and 270 s nominal targets, late-pass fallback and a conflicting layout at equal airtime. |
| 348 | [`9ac8d684` → `8691e38a`][diff348] | Run `test_gui_matrix --suite-fhss`. Check the default skips, both runs at each level, Mixed and each individual family. Inspect the generated cases for unrelated changes to hopping, helper carriers and overlap. Try an unknown level and an unknown family. |
| 349 | [`9ac8d684` → `8691e38a`][diff348] | Run `test_matrix_interference`. Compare the moving line’s residual power with its input. With 175 Hz uncertainty, compare 140 and 750 Hz excursions with tracking on and off. Check a strong wanted word and the separate satellite background estimator. These are synthetic cases. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 346. When the satellite sets · changes

- [`afeff7b1` → `ed12cd33`][d346a] Wait for five scored quiet slots on satellite reception and check consecutive messages.
- [`fc2b70e3` → `2ca923e7`][d346b] Close a pending reception at the dated end of visibility when there is too little audio left to score all five.

#### 347. A short message lost in a fade · changes

- [`afeff7b1` → `ed12cd33`][d346a] Choose an airtime target for each relay and fit a whole message to shared visibility.
- [`12095c4c` → `1400f6e5`][d347b] Check the receiver can follow the selected interleaving even when another layout fits the same duration.

#### 348. Adding interference to the Test Suites · changes

- [`9ac8d684` → `fb633d10`][d348a] Add optional carriers and mixed interference to the suite planner.
- [`fb633d10` → `8691e38a`][d348b] Offer separate interference families for Run 9 and check the expanded cases.

#### 349. Hearing interference from the ground · changes

- [`9ac8d684` → `fb633d10`][d348a] Follow a ground carrier as it moves through the compensated signal.
- [`fb633d10` → `8691e38a`][d348b] Distinguish a wide traversal from motion within the receiver’s configured frequency uncertainty.

[diff346]: https://github.com/mirage335-colossus/pumpModem/compare/afeff7b11e3500a596f4e4c3ced3f396935cb814...2ca923e7591f83dfaa25edabfa54df061f4ad5e4
[d346a]: https://github.com/mirage335-colossus/pumpModem/compare/afeff7b11e3500a596f4e4c3ced3f396935cb814...ed12cd335481f5162c40b1a1e0318909ab407dfb
[d346b]: https://github.com/mirage335-colossus/pumpModem/compare/fc2b70e3d5d682a938bf9ab370e0cb5978eec15a...2ca923e7591f83dfaa25edabfa54df061f4ad5e4
[diff347]: https://github.com/mirage335-colossus/pumpModem/compare/afeff7b11e3500a596f4e4c3ced3f396935cb814...1400f6e5047db3eec7bf23095d9337917564a180
[d347b]: https://github.com/mirage335-colossus/pumpModem/compare/12095c4cc37dc5e311332fc8c812a7b2ea6df706...1400f6e5047db3eec7bf23095d9337917564a180
[diff348]: https://github.com/mirage335-colossus/pumpModem/compare/9ac8d68470c4b52e4012fb08eafaadc001c054fd...8691e38a974dfdc2d968aca917861aad4cf1c83b
[d348a]: https://github.com/mirage335-colossus/pumpModem/compare/9ac8d68470c4b52e4012fb08eafaadc001c054fd...fb633d1022ae8cbd74814a1fc484669dfb3c8ed1
[d348b]: https://github.com/mirage335-colossus/pumpModem/compare/fb633d1022ae8cbd74814a1fc484669dfb3c8ed1...8691e38a974dfdc2d968aca917861aad4cf1c83b
