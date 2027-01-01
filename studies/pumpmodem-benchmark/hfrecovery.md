# pumpModem benchmark · Weak messages and missing bits

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt, the applicable trial settings below and the **Before**
tree without Git history. Tasks 587 and 589 use
[reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 586. A whole message below 9 kHz

> Regarding triple Robust Modem, Sub-9kHz 200ft Antenna...
>
> Reception under the common case of high path loss, low transmission
> power, with long transmit times (eg. worse than minutes per bit), is less
> of an edge case, and should be to the extent practical, particularly
> ensured.
>
> Does the entire message `e` get through?
>
> Please use the high fidelity test results and tests, etc, to implement
> appropriate improvements, to prevent failures, pitfalls, etc, for triple
> Robust Modem.

## 587. Two hops with room for delay spread

> Please try to get `E` through the two hop HF skywave case.
>
> How much difference does it make if delay spread is allowed for at the
> receiver, even though the transmission is exactly the same? Please
> improve reception either way.

## 588. When the frequency changes after the Helper Carrier

> Regarding triple Robust Modem with Helper Carrier...
>
> Doppler/delay spread, etc, may be modeled for simulation purposes as
> vaguely constant, despite in practice being essentially random space
> weather phenomena.
>
> If the atmospheric frequency modulation applied by the real atmosphere
> actually randomly changes frequency, triple Robust Modem should
> appropriately receive the message/data bits.
>
> What if that happens between Helper and DATA? Please improve.

## 589. A zero that takes nearly twelve minutes

> Regarding triple Robust Modem, HF Worst, Each 65%, 3x search margin,
> Helper off, FEC off...
>
> Allowing several minutes per bit, even increasing the received SNR
> another 3dB, it seems a zero can still come through as a one.
>
> Please improve. Please also check how much time per bit is actually
> needed to receive either bit.

### Offline setup

Use the local CPU and the native receiver. The high fidelity suite is in
`_appraisal/highFidelity-triple_Robust_Modem/`. Allow extensions to the
trial tools where **Before** lacks the comparison.

- **586** Use the two weak slots in `campaigns/vlf-reference.json`, seed
  9489, tapered RRC. For full messages keep the timing and use `receive`
  mode with 70 million samples and 240 seconds per message.
- **587** Use `hf-vector-two-hop`, reference RRC, Helper and FEC off,
  128 s requested per bit, seeds 73613/93613. Try +3 and +4 dB-Hz.
  At +4 compare 0 and 7 ms declared delay spread on the same capture.
- **588** Start with `helper_composite_observation` in
  `tests/test_triad_native_receiver.cpp`. Use 3 Hz atmospheric allowance,
  7 ms delay and seed 37. Reduce DATA alone by 6 dB from a 12 dB-Hz
  reference. Keep Helper and noise unchanged. Compare
  +1.10 Hz throughout with a change from −0.95 to +1.10 Hz over source
  seconds 58.6–59.7. Match the DATA and noise samples after the change.
- **589** Use the suite’s `repeated_bit_episode` in `tests/test_runner.py`
  with separate attempts. Keep full path strength, seeds
  62014/62034/72014 for oscillator, path and noise, and public slot 12
  with its next two slots. Try Target +4, −3 and −9 at +10 dB-Hz actual,
  then Target −9 at +13. Omit `bit_seconds` so Target sets the duration.
  Allow 26 million samples, 450 seconds and over 10.3 GB of application
  memory for the longest run.

## Reference changes

**Evaluator only.** Use the matching native tests and the records in
`docs/validation.md` at **After**. For 586, 587 and 589 use the suite's
`./build.sh test`, then its native probe for the comparisons. Keep a
resource limit separate from a reception failure. The recorded episodes
do not establish field reliability.

For 586 also run `vlf-slow-gain-wide-bound-preservation` at **After**.
The baseline recorded in `docs/validation.md` already received `e` with the
wider 0.002 Hz allowance. Count this as a regression check. The simulated
path does not establish what transmitter power would work in the field.

| Task | Before → After | What to check at After |
|---|---|---|
| 586 | [`f739158e` → `b00f9371`][diff586] | Run `test_triad_fine_session` and the `vlf-slow-gain-repair` and `vlf-slow-gain-preservation` campaigns. At **Before** both first slots pass, but the two-hour phase wander loses bit three. At **After** require exact `e` and two scored quiet slots on both paths. Repeat with fresh noise and a different wander rate. Noise alone stays quiet. The strong wrong key still yields three false DATA decisions without accepted content. |
| 587 | [`2f9b8c79` → `c1f1f0fd`][diff587] | Run `test_triad_fine_session` and the probe's `--two-hop-spread-comparison` with the +4 settings. Verify identical input, all 13 correct DATA decisions, both quiet windows and exact `E` for each receiver. The wider allowance formerly lost the last bit. The +3 trial still falls short at this revision. |
| 588 | [`6571cada` → `2c27d18b`][diff588] | Run `test_triad_native_helper` and `test_triad_native_receiver calendar-admission`. Recreate the weak pair from “Weak Helper follow-through” and “Public-calendar admission investigation”. Check both bit values after the change and quiet with Helper plus noise alone. Preserve the false DATA bound for one fixed calendar and rejection of interfering tones. The original comparison harness is untracked. |
| 589 | [`c1f1f0fd` → `24929430`][diff589] | Run `test_triad_native_receiver signed-gain-timing` and the suite’s selected-attempt comparison. Check both bits at 176.8 and 696.8 s, including the long zero at both signal levels, with two genuine quiet successors. Hold samples fixed across receiver changes. At 41.6 s bit one remains ambiguous. Distinguish the tested durations from a minimum or a complete-message result. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Task 586 has a single solution commit.

#### 587. Two hops with room for delay spread · changes

- [`2f9b8c79` → `54c9c3da`][d587a] Recover the complete +4 message at zero declared spread. Check the last active slot separately at +3.
- [`f825306e` → `c1f1f0fd`][d587b] Replay one capture under both declarations and recover the missing last bit with the wider setting.

#### 588. When the frequency changes after the Helper Carrier · changes

- [`6571cada` → `a27ead7c`][d588a] Recover bit one when Helper and DATA arrive at different frequencies. The opposite bit still scores quiet.
- [`a27ead7c` → `2c27d18b`][d588b] Recover zero on the fixed transmission schedule and recheck absence, bit separation and interference.

#### 589. A zero that takes nearly twelve minutes · changes

- [`c1f1f0fd` → `6571cada`][d589a] Reproduce the late weak miss in the continuously simulated channel and compare stronger receptions.
- [`a27ead7c` → `2c27d18b`][d589b] Check whether the revised admission rule suffices. The short weak signal still fails to separate the bits.
- [`4a50df52` → `24929430`][d589c] Complete the longer searches and correct the inverted zero. Verify single attempts without combining successive transmissions.

[diff586]: https://github.com/mirage335-colossus/pumpModem/compare/f739158ec591f748b18dead768061cbd23f09163...b00f9371105220a87f742922928866e97a9ba276
[diff587]: https://github.com/mirage335-colossus/pumpModem/compare/2f9b8c797f095370a230de6f09eebeb7f18cb6b2...c1f1f0fddffbd3b852b7347bf81fc7c9d2841a1c
[d587a]: https://github.com/mirage335-colossus/pumpModem/compare/2f9b8c797f095370a230de6f09eebeb7f18cb6b2...54c9c3daaed0caa53ec9a998bb0be9bbb4c030df
[d587b]: https://github.com/mirage335-colossus/pumpModem/compare/f825306eda26ea14297dd6a5a693bc06f89c21f0...c1f1f0fddffbd3b852b7347bf81fc7c9d2841a1c
[diff588]: https://github.com/mirage335-colossus/pumpModem/compare/6571cadadf504974a55f6d58cb44c16fcd674f3f...2c27d18bf402f0e9156a2722c3c85bb10a756489
[d588a]: https://github.com/mirage335-colossus/pumpModem/compare/6571cadadf504974a55f6d58cb44c16fcd674f3f...a27ead7cc275d30e187b49491040d8a568f47c20
[d588b]: https://github.com/mirage335-colossus/pumpModem/compare/a27ead7cc275d30e187b49491040d8a568f47c20...2c27d18bf402f0e9156a2722c3c85bb10a756489
[diff589]: https://github.com/mirage335-colossus/pumpModem/compare/c1f1f0fddffbd3b852b7347bf81fc7c9d2841a1c...249294301647728c78f7d375e37889b24ffd911d
[d589a]: https://github.com/mirage335-colossus/pumpModem/compare/c1f1f0fddffbd3b852b7347bf81fc7c9d2841a1c...6571cadadf504974a55f6d58cb44c16fcd674f3f
[d589b]: https://github.com/mirage335-colossus/pumpModem/compare/a27ead7cc275d30e187b49491040d8a568f47c20...2c27d18bf402f0e9156a2722c3c85bb10a756489
[d589c]: https://github.com/mirage335-colossus/pumpModem/compare/4a50df52e23d2eeb8dd9d66b1a5bb7b46a95e1d7...249294301647728c78f7d375e37889b24ffd911d
