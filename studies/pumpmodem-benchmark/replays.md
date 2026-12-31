# pumpModem benchmark · Matrix simulation

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 146. Comparing CPU only and GPU only

> GPU utilization for the simulation on zLab apparently remains low. Setting
> Compute GPU only in the GUI still shows mostly CPU assignments.
>
> Despite vastly more resources, a 2x RTX PRO 6000 and 64 CPU system is
> taking about the same 20-30seconds to run this simulation as the local
> computer. All three compute options, CPU only, GPU only, and default
> (rebalancer), take about the same amount of time.
>
> Matrix, 1mW, 180dB path loss, -174dBm/Hz, 3dB extra margin, crystal,
> IC-7100, HF midlatitude moderate, Auto, 30MHz shift. Transmitting just 't'.
>
> Please improve.

## 147. Testing ordinary VHF and UHF radios

> Please add a boxed test suite area for both VHF and UHF, with buttons for
> CB-class, IC-class and GPSDO All-Spreads, and VHF and UHF All Test Suites.
> Sensitivity ceiling for the test suite simulations is 250dB path loss.
>
> Except for the EME case, it should not be assumed that more than 44.1kHz of
> audio baseband sample rate will be available.
>
> If UHF CB-class is not practical, and thus will remain skipped, then the
> corresponding button should be removed from the test suite. FSK rates and
> spacing suitable for Aurora Worst do exist.

## 148. How much processing is left?

> The test suites, if this is not already the case, should log an estimated
> processing ceiling, based on both assignment processing completion time,
> and also assignment processing contention.
>
> Although it would be nice to have absolute accuracy in the estimated
> processing ceiling, it is more crucial to have accurate relative processing
> ceiling, to identify trends and pitfalls, etc.

## 149. What did the suite actually use?

> The test suites, if this is not already the case, should log if Wide-IF,
> preamble, shift tuning, were used.
>
> The test suites, if this is not already the case, should log an estimated
> LPI observer/receiver ratio.

## 150. Running the first test twice

> Matrix Modem Test Suite simulated oscillator frequency error, oscillator
> slew, etc, if this is not already the case, should use randomization,
> preferably temporary keyed AES-256 for randomness, to ensure retesting
> stress tests the Matrix Modem receiver differently every run, including
> every first run.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 146 | [`eb54cc2c` → `5be1a804`][diff146] | Run `test_matrix_assignment` and `test_gui_matrix`. With Vulkan, explicitly build and run `test_matrix_simulation_vulkan --device-index N` for each available device index N. Compare all three modes on the same hardware, including assignment counts, scoring time and total time. Preserve search coverage, the payload `t` and physical quiet. See `docs/matrix-modem.md` for hardware-specific timings. |
| 147 | [`a02790b4` → `5c1e13cb`][diff147] | Run `test_gui_matrix`, `test_matrix_simulation --vhf-aurora` and `test_matrix_audio --vhf-aurora-audio`. Check five usable suites and the aggregate, the ceiling, every VHF CB spread and full receive coverage on 44.1 kHz hardware. Preserve the declared Aurora Worst spread. |
| 148 | [`476ce62d` → `d9be60ff`][diff148] | Run `test_gui_matrix`. Check estimates against measured receiver service time, simultaneous replays and scoring contention. Verify cancelled work contributes no completed estimate. Compare the reported margins as contention changes. |
| 149 | [`d9be60ff` → `52ba6746`][diff149] | Run `test_gui_matrix`. Compare completed cases with the selected receive band, preamble and tuning. Verify ratios reflect the replay energy limit and agree with the Console model. Skipped or rejected cases must not claim measured results. |
| 150 | [`52ba6746` → `753e2795`][diff150] | Run `test_gui_matrix`. Repeat a suite, including from a fresh start. Check each run gets a new propagation seed, reports the simulated clock and RF oscillator ranges and preserves the proper relationship between shared references. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 146. Comparing CPU only and GPU only · changes

- [`eb54cc2c` → `07ae6b64`][d146a] Accelerate capture generation and long power measurements. Compare device results with CPU samples.
- [`f28df5cf` → `72e0a3a1`][d146b] Apply the forced processor choice consistently to assignments and the GUI.
- [`72e0a3a1` → `5be1a804`][d146c] Reduce carrier scoring work and compare all three modes with the same search coverage.

#### 147. Testing ordinary VHF and UHF radios · changes

- [`a02790b4` → `5f9d83b2`][d147a] Add individual and combined VHF and UHF sensitivity tests.
- [`5f9d83b2` → `5c1e13cb`][d147b] Resolve capture limits, exercise VHF CB on Aurora Worst and remove the unusable UHF option.

#### 149. What did the suite actually use? · changes

- [`d9be60ff` → `d834bc48`][d149a] Report the actual receive bandwidth, opening and tuning choices.
- [`d834bc48` → `52ba6746`][d149b] Calculate and display the observer estimate for each eligible replay.

[diff146]: https://github.com/mirage335-colossus/pumpModem/compare/eb54cc2c86d6e7b495dd74b51ee2448a96b75d45...5be1a8049123d431c22680759a82994a4506e07b
[diff147]: https://github.com/mirage335-colossus/pumpModem/compare/a02790b4537c13eef904c3a8dde5c0d22d1f2c1f...5c1e13cbd3683f75d91d317a0878221b81c6140e
[diff148]: https://github.com/mirage335-colossus/pumpModem/compare/476ce62deb9a053c343a4feb5208c111492b18c9...d9be60ff905f6a7a574a78cadd1913a8edadcd1c
[diff149]: https://github.com/mirage335-colossus/pumpModem/compare/d9be60ff905f6a7a574a78cadd1913a8edadcd1c...52ba67460207dab3205f91d8297b11656bbdbde1
[diff150]: https://github.com/mirage335-colossus/pumpModem/compare/52ba67460207dab3205f91d8297b11656bbdbde1...753e27956fabf5270246129fea4d42db77a5acdd
[d146a]: https://github.com/mirage335-colossus/pumpModem/compare/eb54cc2c86d6e7b495dd74b51ee2448a96b75d45...07ae6b64a1d86cd9b552397307392293f986fe66
[d146b]: https://github.com/mirage335-colossus/pumpModem/compare/f28df5cf6cbb4426c8c27e29b3cf56d2efb7224c...72e0a3a14bfac641213941b3d269ef39b53a7e82
[d146c]: https://github.com/mirage335-colossus/pumpModem/compare/72e0a3a14bfac641213941b3d269ef39b53a7e82...5be1a8049123d431c22680759a82994a4506e07b
[d147a]: https://github.com/mirage335-colossus/pumpModem/compare/a02790b4537c13eef904c3a8dde5c0d22d1f2c1f...5f9d83b236a14fa93ad9806ca10f4020ff07946f
[d147b]: https://github.com/mirage335-colossus/pumpModem/compare/5f9d83b236a14fa93ad9806ca10f4020ff07946f...5c1e13cbd3683f75d91d317a0878221b81c6140e
[d149a]: https://github.com/mirage335-colossus/pumpModem/compare/d9be60ff905f6a7a574a78cadd1913a8edadcd1c...d834bc4801fa884778c4e67338f6f44792f21169
[d149b]: https://github.com/mirage335-colossus/pumpModem/compare/d834bc4801fa884778c4e67338f6f44792f21169...52ba67460207dab3205f91d8297b11656bbdbde1
