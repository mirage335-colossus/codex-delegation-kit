# pumpModem benchmark · Robust Modem under changing conditions

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 251. Receiving through changing HF conditions

> Does the triple Robust Modem receiver keep up with such perturbations as
> doppler/delay spread, frequency selective amplitude modulation, by
> historical search?
>
> If doppler/delay spread is set to something like HF Worst, and frequency
> selective amplitude modulation something like Each 65%, but then
> conditions vary from the ideal of no atmospheric effects, all the way to
> nearly these full conditions, if the atmospheric frequency modulation
> applied by the real atmosphere actually randomly changes frequency, the
> triple Robust Modem should appropriately receive the message/data bits.
>
> Please improve.

## 252. Reconsidering a weak reception

> Please add a dropdown for wrong-key statistical confidence.
>
> Robust Modem is low bitrate throughput. Seems it would be reasonable to
> preserve possible, rare anyway, wrong-key admissions in the received
> message/data history, and filter what is shown in the signal browser, etc,
> by what the user selected in the dropdown.
>
> The user could try that after the fact to see if they might be receiving
> mere interference more than actual single-bit messages, etc.
>
> Please change the dropdown options to include estimated sensitivity loss
> in decibels. Also, the default can simply be unfiltered, no need to
> mention 'current'.

## 253. When the simulation takes minutes

> For triple Robust Modem, 3.6Hz, 265Hz minimum carrier spacing, HF Worst,
> Each 65%, 30MHz shift, GPS DO XO for both oscillators, 3x search margin,
> 3dBm, 90dB path loss, -164dBm/Hz, Target SNR 32, Helper off, FEC off, GPU
> enabled...
>
> Running a simulation of this seems to take a very long time, at least
> multiple minutes, apparently much longer than previously. CPU utilization
> has dropped from near 100% in previous runs, to a rather unsteady number
> never much above 30%. GPU utilization occasionally spikes, but seems
> rather low overall.
>
> Has simulation processing throughput become much worse? Does this remain
> seriously unoptimized?

## 254. Recovering a bright HF transmission

> Regarding triple Robust Modem simulation, 3.6Hz, 265Hz minimum carrier
> spacing, HF Worst, Each 65%, Target SNR 32, received +77dB-Hz, Helper off,
> FEC off...
>
> Even sending just `e` seems to result in the wrong bits.
>
> For such a bright transmission, I would expect such bit patterns would not
> be inverted, received as the wrong opposite bits, nor filtered out by
> enabling wrong-key admission filtering.
>
> Is this inability to communicate through deleterious conditions, without
> relying on bits which could be regarded as wrong-key admissions or other
> false admissions, a bug?
>
> Please improve.

## 255. Remove the unkeyed Robust option

> Robust Modem no longer needs an unencrypted capability. This is provided
> by the built-in amateur key.
>
> Please revise the GUI workflow to not offer nor provide the unencrypted
> capability for Robust Modem.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 251 | [`a0801dfa` → `2b170a6a`][diff251] | Run `test_triad_native_receiver fading`, `test_triad_native_receiver broad-drift` and `test_triad_stream_native`. Compare the two-ray signal with its matched noise control and replay the bounded HF cases from `docs/validation.md`. Record which signals still fail. |
| 252 | [`f674f9ae` → `f048f9fb`][diff252] | Run `test_gui_native`, `test_gui_launch_command` and `test_triad_message_native`. Tighten the filter on a populated history and while receiving. Check the bit counts, hidden files and selection. Restore Unfiltered and compare the original contents. Distinguish measured estimates from extrapolations. |
| 253 | [`f07eddd1` → `ad09fe13`][diff253] | Run `test_triad_receiver_basis`. Compare one and many workers at 265 Hz minimum carrier spacing. Time the short `e` replay in `docs/validation.md`, recording CPU utilization, decisions and completed slots separately. The longer `fox` timing did not establish successful decoding. |
| 254 | [`cc5ef9ba` → `de103895`][diff254] | Run `test_triad_native_receiver` and `test_triad_stream_native`. Replay the 6 kHz seed 74021 case in `docs/validation.md` at +77 dB-Hz received. Check the original `101` error, exact `e` recovery, two scored quiet slots and rejection of incomplete input. This is one synthetic episode. |
| 255 | [`2c4e6446` → `ed434013`][diff255] | Run CTest `gui_native_policy` and `gui_launch_command`. Check a fresh session, the key selector, a launch command and an attempted unkeyed launch. Robust should always retain an active key and reject `--tx-key none` and `--keyset none`. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 251. Receiving through changing HF conditions · changes

- [`a0801dfa` → `edafea00`][d251a] Exercise weak reception through changing paths and compare the result with noise alone.
- [`b00f9371` → `54c9c3da`][d251b] Revisit coarse and fine reception under weak, dispersed signals.
- [`54c9c3da` → `6ac502a2`][d251c] Check severe HF fading against matched negative controls.
- [`6ac502a2` → `2b170a6a`][d251d] Extend weak-signal reception and recheck wide drift and diffuse fading.

#### 252. Reconsidering a weak reception · changes

- [`f674f9ae` → `4b42411b`][d252a] Add the admission choices and exercise their effect on received bits.
- [`4b42411b` → `3d29090a`][d252b] Measure wrong-key rejection and its sensitivity cost.
- [`6cd46d4c` → `8d4d747b`][d252c] Keep the original reception and apply the selected filter retrospectively to signals and files.
- [`8d4d747b` → `f048f9fb`][d252d] Show the unfiltered default and the approximate sensitivity cost of each choice.

#### 253. When the simulation takes minutes · changes

- [`f07eddd1` → `339d8135`][d253a] Allow concurrent work at the wider spacing and compare the generated samples with serial results.
- [`339d8135` → `ad09fe13`][d253b] Check higher worker counts and measure the complete short simulation, including receiver processing.

#### 254. Recovering a bright HF transmission · changes

- [`cc5ef9ba` → `9199554e`][d254a] Add the receiver-side nominated-evidence path and its native regression coverage.
- [`9199554e` → `ba33fb29`][d254b] Correct the new path and strengthen its wanted-signal and admission checks.
- [`ba33fb29` → `de103895`][d254c] Integrate the correction through a complete stream and record its operating limits.

[diff251]: https://github.com/mirage335-colossus/pumpModem/compare/a0801dfabff3e03d67be34203af7c8ec0f621ce0...2b170a6af1e6afc00a95f1689674a97dadeb9802
[d251a]: https://github.com/mirage335-colossus/pumpModem/compare/a0801dfabff3e03d67be34203af7c8ec0f621ce0...edafea00dcc73163cde2e06cc4b7df09b4eb3b53
[d251b]: https://github.com/mirage335-colossus/pumpModem/compare/b00f9371105220a87f742922928866e97a9ba276...54c9c3daaed0caa53ec9a998bb0be9bbb4c030df
[d251c]: https://github.com/mirage335-colossus/pumpModem/compare/54c9c3daaed0caa53ec9a998bb0be9bbb4c030df...6ac502a2281ce23923a43915e26ee44ec408c431
[d251d]: https://github.com/mirage335-colossus/pumpModem/compare/6ac502a2281ce23923a43915e26ee44ec408c431...2b170a6af1e6afc00a95f1689674a97dadeb9802
[diff252]: https://github.com/mirage335-colossus/pumpModem/compare/f674f9aeac3136917996a08b07f57496dfbe195d...f048f9fbf75b46a7a7754fb88e95ba305117e101
[d252a]: https://github.com/mirage335-colossus/pumpModem/compare/f674f9aeac3136917996a08b07f57496dfbe195d...4b42411b0de5cb14732145cdf05da5f614dca4aa
[d252b]: https://github.com/mirage335-colossus/pumpModem/compare/4b42411b0de5cb14732145cdf05da5f614dca4aa...3d29090a11b44efc63422ec763972b1ca4c92b04
[d252c]: https://github.com/mirage335-colossus/pumpModem/compare/6cd46d4c1b0c574730dab3ad2079837f014b7969...8d4d747bf03b812be9b14c43178d290a6b24349d
[d252d]: https://github.com/mirage335-colossus/pumpModem/compare/8d4d747bf03b812be9b14c43178d290a6b24349d...f048f9fbf75b46a7a7754fb88e95ba305117e101
[diff253]: https://github.com/mirage335-colossus/pumpModem/compare/f07eddd1394dfce9d4bd2adc5de7d456b06d32e5...ad09fe134dc0b47637a93cb847d01abfdac2d47c
[d253a]: https://github.com/mirage335-colossus/pumpModem/compare/f07eddd1394dfce9d4bd2adc5de7d456b06d32e5...339d813535579a881b5a795ade16d995a5ff983e
[d253b]: https://github.com/mirage335-colossus/pumpModem/compare/339d813535579a881b5a795ade16d995a5ff983e...ad09fe134dc0b47637a93cb847d01abfdac2d47c
[diff254]: https://github.com/mirage335-colossus/pumpModem/compare/cc5ef9ba6fcb7ecc3206948d157e5acf45abf306...de1038957b8350b14766248d5dfdaa3523ca02bc
[d254a]: https://github.com/mirage335-colossus/pumpModem/compare/cc5ef9ba6fcb7ecc3206948d157e5acf45abf306...9199554e641284e553785b51929be5255c6291b0
[d254b]: https://github.com/mirage335-colossus/pumpModem/compare/9199554e641284e553785b51929be5255c6291b0...ba33fb29b1e2074f013acb99c0aa6c2ff6c1bd42
[d254c]: https://github.com/mirage335-colossus/pumpModem/compare/ba33fb29b1e2074f013acb99c0aa6c2ff6c1bd42...de1038957b8350b14766248d5dfdaa3523ca02bc
[diff255]: https://github.com/mirage335-colossus/pumpModem/compare/2c4e6446afecbc1775b25546aaa2a532433fd451...ed434013c594cfa7d0f8f31c481fd3120f843575
