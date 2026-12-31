# pumpModem benchmark · Helper Carrier and very weak signals

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
These prompts are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 431. A Helper Carrier alongside Robust

> Please add an experimental Helper Carrier for Robust Modem. It should be
> possible to transmit it by itself or along with a message and to see what
> the receiver is picking up. Please leave it off by default.

## 432. What do the two pilots tell us?

> Could the two Helper Carrier tones be used to tell how far off frequency
> the transmission is, and how much of that is the clock? Please try this
> with FHSS too. The phase may change from one hop to the next.

## 433. When the pilot phase is unreliable

> Regarding the triple Robust Modem experiments, with the different paths
> changing independently, is the Helper Carrier really of no use unless the
> phase relationship can be relied upon? Please improve.

## 434. How long is one bit?

> Please try the automatic duration estimate for signals weak enough to need
> several days per bit, or even longer. Can that pattern actually be made
> with the selected settings? It shouldn’t be necessary to wait several days
> to find out.

## 435. Three carriers and receiver gain

> The patterns used to send a 0 and a 1 seem rather closely related. What
> does the combination of all three carriers look like to a receiver with
> automatic gain control? Please improve, and check the slower rates too.

### Offline setup for tasks 433–435

Use the historical study tools with Python, NumPy, SciPy and CPU PyTorch.
Build
`triad_helper_export` for 434–435 and the `triad_pattern_probe` and
`test_triad_v3_source` targets for 435 explicitly. These experiments were
separate from the ordinary receiver. Use small fixtures for the signal tests.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 431 | [`a858f6f3` → `b47c7a0e`][diff431] | Run `ctest -R '^(helper_carrier\|helper_live\|gui_controller\|cli)$'`. Compare ordinary, Helper-only and combined output in the hardware-rate fixtures. Change the callsign during reception. Check level and frequency indications, exact pending bits and completion. Score transmission and monitoring only. |
| 432 | [`c23f28ce` → `ec8a573d`][diff432] | Run `test_helper_measurement --feasibility-only` and `ctest -R '^helper_measurement$'`. Vary noise, clock drift, hop shifts and phase resets. Check which quantities can be inferred from the dated observations against `docs/helper-measurement.md`. Use supplied dwell times and complex baseband. No radio correction is required. |
| 433 | [`fefa8ce0` → `879fb8a2`][diff433] | Run `python3 tests/test_triad_helper_assistance.py`, `python3 tests/test_triad_dynamic_frequency.py` and `python3 tests/test_triad_dynamic_acquire.py`. Check independent phases, one usable pilot, conflicting peaks, erasures and boundary cases. Compare the retained search with exhaustive small cases. Score the experimental receiver only. |
| 434 | [`045458f4` → `2f37dad1`][diff434] | Run `python3 tests/test_triad_duration_model.py`, `python3 tests/test_triad_weak_plan.py` and `ctest -R '^triad_helper_plan_long$'`. Cross-check the selected duration against native sample and tile counts beyond an hour, through days and years. Check invalid sizes and absence of waveform output. Score planning only. |
| 435 | [`2f37dad1` → `5bf37e27`][diff435] | Run `test_triad_v3_source`, `python3 tests/test_triad_incremental_receiver.py` and `ctest -R '^(triad_stream_source\|triad_pattern_probe)$'`. Compare both alternatives and short-window power with the previous format. Check exact chunked access late in a multi-day bit and bounded memory. Use `docs/triad-patterns.md` for the measured limits. |

[diff431]: https://github.com/mirage335-colossus/pumpModem/compare/a858f6f31d19431d3d15b077752f67a30cd1866f...b47c7a0ebd6a29d21ffa8748d5bc7ffbbeb7e942
[diff432]: https://github.com/mirage335-colossus/pumpModem/compare/c23f28ce61fc8948445ac97e1d2cb95a7a3152e1...ec8a573dd104f854475094cfbae87825855dbd47
[diff433]: https://github.com/mirage335-colossus/pumpModem/compare/fefa8ce0c081b66d4075624f72326fad1373966d...879fb8a2cea2a70a8947cadb09cd2dd864ba4b24
[diff434]: https://github.com/mirage335-colossus/pumpModem/compare/045458f44a8381fc7ec4a9041071d79476888b3e...2f37dad18ed4cf74c06c8ac159487bc8646d545b
[diff435]: https://github.com/mirage335-colossus/pumpModem/compare/2f37dad18ed4cf74c06c8ac159487bc8646d545b...5bf37e27cc9853a951d5e4583c0bff51ae107114
