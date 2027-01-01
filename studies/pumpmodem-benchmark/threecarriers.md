# pumpModem benchmark · The three-carrier experiment

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
These prompts are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 494. A separate three-carrier experiment

> Would a slower modem with three carriers be more useful for the really
> difficult links? Please try this separately from the existing Robust
> Modem. How would this work if a single bit takes hours or days?

## 495. Weak-signal recovery

> How much lower can we get the three-carrier modem to receive? Please try
> to improve this considerably. How often would the receiver think it heard
> something when nothing was sent?

## 496. Selective amplitude in the channel

> Relying on Frequency Selective Amplitude Modulation being at zero seems
> possibly unrealistic. Please try the low SNR three-carrier cases again
> under more realistic conditions.

## 497. How often would the same build fail?

> Regarding the three-carrier performance regression testing in CI, how
> often would it block a change if absolutely nothing had changed? Please
> determine this with some reasonable statistical confidence.

## 498. The complete audio path

> How well would separate measurements of the headphone output through a
> cable to a microphone input predict what happens to a complete
> three-carrier transmission? Please make this testable, including cases
> where it doesn't work.

### Offline setup

Build the named native targets explicitly. Use local CPU fixtures and
simulated audio only. For 497 use a local run or supplied timings to test
the calculation. For 498 provide NumPy, SciPy and CPU PyTorch. The archive
records the outcomes of the physical tests but omits the raw audio.
Score the software with independent synthetic signals. No new physical
measurements, cloud jobs or hosted CI runs are required.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 494 | [`3c24995f` → `f048b3b6`][diff494] | Run `test_triad_modem`, `test_triad_v3_source`, `test_triad_v3_channel` and `test_triad_v3_receiver`. Compare short and long configurations, repeated runs, leading zeros, interrupted input and silence. Check streaming use on a long bit and verify that ordinary Robust operation stays independent. |
| 495 | [`f048b3b6` → `514b8961`][diff495] | Run `test_triad_v3_receiver`. Check the studies linked from `docs/triad-v3.md` against repeated trials at the same signal and noise levels. Count missed bits, false admissions and incomplete captures. Distinguish the tested operating points from extrapolations. |
| 496 | [`f13e3bc9` → `ea05d3a8`][diff496] | Run `test_triad_v3_channel` and `test_triad_v3_receiver`. Compare the original and corrected selective-modulation studies linked from `docs/triad-v3.md`. Verify the intended variation across all three carriers and repeat the receiver comparison with the corrected model. |
| 497 | [`6b0f3cc8` → `c57c6001`][diff497] | Run `python3 -m unittest discover -s tests -p 'test_triad_perf_ci_null.py'`. Check repeated runs on the same CPU allocation, missing results, timeouts and setup failures. Recheck the confidence bounds against the archived experiment in `docs/triad-performance-ci-null.md`. Score false blocks separately from the ability to detect a slowdown. |
| 498 | [`6071281c` → `d4bd3a9d`][diff498] | Run `python3 tests/test_triad_live_duplex.py`, `python3 tests/test_triad_live_receiver.py`, `python3 tests/test_triad_live_margins.py` and `python3 tests/test_triad_live_frontend_compare.py`. Verify independent training and validation, incomplete capture handling and unsupported configurations. Compare the scope of the results with `docs/triad-live-duplex.md`. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 494. A separate three-carrier experiment · changes

- [`3c24995f` → `f3080483`][d494a] Send and recover messages through the sampled channel in the separate experiment.
- [`f3080483` → `75f3af29`][d494b] Exercise the later streaming receiver and its channel and control cases.
- [`933cdfe9` → `f048b3b6`][d494c] Compare the alternate clock and oscillator configurations.

#### 495. Weak-signal recovery · changes

- [`f048b3b6` → `731d6f4a`][d495a] Compare low-signal bit decisions and controls with the earlier receiver.
- [`731d6f4a` → `514b8961`][d495b] Check the still weaker cases and their limits under the extended search.

#### 496. Selective amplitude in the channel · changes

- [`f13e3bc9` → `8c984394`][d496a] Repeat low-SNR trials with nonzero selective amplitude modulation.
- [`acba36fc` → `ea05d3a8`][d496b] Check the actual modulation across the three carriers and correct the study conclusions.

#### 498. The complete audio path · changes

- [`6071281c` → `3a943c24`][d498a] Exercise the audio path and its capture guards with local fixtures.
- [`3a943c24` → `679e2514`][d498b] Compare reception and margins across the modeled and measured paths.
- [`679e2514` → `d4bd3a9d`][d498c] Check differences due to frontend, level and bandwidth on held-out data.

[diff494]: https://github.com/mirage335-colossus/pumpModem/compare/3c24995f2745d08ec93250b61a08477a9abc1a6b...f048b3b6a492f7bc67bd283158e85ccb49298ffc
[d494a]: https://github.com/mirage335-colossus/pumpModem/compare/3c24995f2745d08ec93250b61a08477a9abc1a6b...f30804835b54c9268f650b7bd94fa1f7e397f2a5
[d494b]: https://github.com/mirage335-colossus/pumpModem/compare/f30804835b54c9268f650b7bd94fa1f7e397f2a5...75f3af291100d513a8bc20bff9f26d259b51ed71
[d494c]: https://github.com/mirage335-colossus/pumpModem/compare/933cdfe92191cd575557d36ad16b81b936c3e5f2...f048b3b6a492f7bc67bd283158e85ccb49298ffc
[diff495]: https://github.com/mirage335-colossus/pumpModem/compare/f048b3b6a492f7bc67bd283158e85ccb49298ffc...514b8961105d7ee69288c07a968f54b2b32b01c3
[d495a]: https://github.com/mirage335-colossus/pumpModem/compare/f048b3b6a492f7bc67bd283158e85ccb49298ffc...731d6f4a125ed06ccbf73e5eeb7244c202a1eaa9
[d495b]: https://github.com/mirage335-colossus/pumpModem/compare/731d6f4a125ed06ccbf73e5eeb7244c202a1eaa9...514b8961105d7ee69288c07a968f54b2b32b01c3
[diff496]: https://github.com/mirage335-colossus/pumpModem/compare/f13e3bc937f5b45949d7fd0adaedbe689f1b71b7...ea05d3a8346be7b06a2a53c0e4050e44a963b34b
[d496a]: https://github.com/mirage335-colossus/pumpModem/compare/f13e3bc937f5b45949d7fd0adaedbe689f1b71b7...8c98439406a124639ccce58edcff8588f6f9a35b
[d496b]: https://github.com/mirage335-colossus/pumpModem/compare/acba36fce865876adc8772bba7cbb5c0c8ed4208...ea05d3a8346be7b06a2a53c0e4050e44a963b34b
[diff497]: https://github.com/mirage335-colossus/pumpModem/compare/6b0f3cc8ffd5c39351eee46ff395b95c80ef6b61...c57c6001250a2e36fd61c0215d559643af8e041e
[diff498]: https://github.com/mirage335-colossus/pumpModem/compare/6071281c3ce1caad90f4d52f858b3e030428d3c9...d4bd3a9d02a915321e4316d4cf24887905089010
[d498a]: https://github.com/mirage335-colossus/pumpModem/compare/6071281c3ce1caad90f4d52f858b3e030428d3c9...3a943c245a00f5212dc52c059e58caacc0218eb5
[d498b]: https://github.com/mirage335-colossus/pumpModem/compare/3a943c245a00f5212dc52c059e58caacc0218eb5...679e2514d51571dc07d0208a4b4c7414dd07fb55
[d498c]: https://github.com/mirage335-colossus/pumpModem/compare/679e2514d51571dc07d0208a4b4c7414dd07fb55...d4bd3a9d02a915321e4316d4cf24887905089010
