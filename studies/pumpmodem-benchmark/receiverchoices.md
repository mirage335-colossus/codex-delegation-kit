# pumpModem benchmark · Receiver limits and Link planner regressions

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 453. Two patterns that look alike

> Regarding the public Robust Modem patterns... Please give public bit 0
> and bit 1 distinct, useful amplitude AND phase profiles. Make the
> improved alphabet the default, without another user-facing waveform
> option.
>
> Compare the frozen public alphabet and proposed alphabet under equal
> average received power. Preserve encrypted construction exactly.

## 454. When the receiver cannot keep up

> The Earth-Moon-Earth case is particularly interesting and challenging.
> At 5.8GHz, high quality GPS DO still misses the correct frequency.
>
> At very low target SNR, if the receiver has difficulty receiving the
> phase shifts, or cannot computationally support searching for the phase
> shifts across the necessary range of possible frequencies, can the
> receiver just use the amplitude shifts on the frequency more like on/off
> keying to detect the signal? Is this already implemented in practice?
>
> Please very carefully contemplate an implementation. The transmitter
> side should assume the waveform with phase shifting may still be useful,
> and use the existing waveform.

## 455. Where did the RX estimate go?

> RX Estimate unavailable for Earth Moon Earth example?
>
> Please consider the current parameters of the built-in Earth-Moon-Earth
> model, and what prevents lowering the target SNR at the provided and
> similar rates.

## 456. An experimental dropdown in everyday use

> The dropdown for Dilution should be next to, to the right of, Sched_Hop.
> The dropdown for Sched_Hop should dim and red color the text for any
> option in the dropdown greater than 1x.
>
> Both Sched_Hop and Dilution should be hidden by the Developer mode
> toggle. These are not generally useful.

## 457. Did the planner get more pessimistic?

> Since the effort to implement Sched_Hop, bugs may have been introduced.
> In particular, configurations that were rated as feasible, under the CPU
> ceiling, by Link planner, may not be rated as possible now.
>
> Please determine whether these examples or proximate configurations on
> the Link planner 'CPU estimate' line graph were more feasible before
> Sched_Hop implementation attempts began. If so, please correct the
> underlying issues.
>
> Default 32dB, 55dB Target SNR. Spread-Spectrum DSSS FHSS, Weak-Signal,
> Sub-9kHz, Earth-Moon-Earth.

## 458. An observer time without encryption

> Link planner may estimate observer / receiver time information, etc, in
> inappropriate situations, such as without encryption. Please review and
> correct.

## 459. All I see is noise

> The fullscreen waterfall does not seem to usefully show the difference
> between obvious signal from phase/amplitude lines, versus very quiet
> background noise. It just all looks like background noise.
>
> Preferably, a slight amount of the surrounding amplitude/phase spectrum
> should be shown, so if the noise is at a significantly or substantially
> different amplitude/phase this will be obvious. This is a change to the
> visualization.

## 460. Clock settings and FHSS

> Switching clock sync dropdown to 10ms puts audio error dropdown at 0ms
> instead of the default 50ms. The audio error default must be 70ms in all
> cases now, especially to ensure best margins to prevent FHSS hop/audio
> timing mismatch.
>
> Does FHSS respect the possible Clock sync, etc, dropdown
> configurations, including internal defaults? Does FHSS respect either the
> new 70ms internal audio error lag, etc, default, or a manually configured
> Clock sync, audio error, region, offset, etc?

### Setup for tasks 456 and 457

For 456, use the matching Rev and FLTK dependencies and a local display
or virtual display. Check the web renderer with Node as well.

For 457, also give the agent the pre-Sched_Hop tree at
[`52ace0a0`](https://github.com/mirage335-colossus/pumpModem/tree/52ace0a0e8e0f14baebcc113cdfb79d9a309fd1f)
for comparison. Use the same compiler, disposable test key and fixed DSP
allowance on both. The recorded comparison used 5,683,755,008 bytes.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 453 | [`b581d41f` → `c9f02d89`][diff453] | Run `test_pattern_code`, `test_pattern_drift`, `test_pattern_receiver` and `test_transfer`. Compare short and long patterns after shaping and limiting at equal average power. Check partial chips, repeated starts, level variation and bit recovery. Existing keyed transmissions must remain byte-identical. |
| 454 | [`52ace0a0` → `c9b5ae9b`][diff454] | Run `test_receiver_strategy`, `test_pattern_envelope`, `test_live_planning_link` and `test_live_profiles public_amplitude`. Vary the CPU budget, RAM and oscillator uncertainty. Compare Auto with each forced strategy. Preserve the transmitted waveform, supported search range and ordinary coherent reception. Check late starts, dated audio and physical message end. |
| 455 | [`10125ac1` → `c9b5ae9b`][d454d] | Run `test_amplitude_probability`, `test_gui_link_planner` and `test_live_planning_link`. Check 100 W, 220 dB loss and −164 dBm/Hz. Compare explicit short and long targets with both set to the weak target. Check memory, clock, airtime and CPU limits in Console and planner. Keep modeled probabilities distinct from measured success. |
| 456 | [`a0143115` → `ba5be58f`][diff456] | Run `test_gui_layout`, `test_gui_application`, `test_gui_launch_settings` and `test_gui_link_planner`. Repeat `ctest -R '^gui_adapter_conformance$'` in Rev and FLTK builds. Check ordinary, warning and disabled choices separately, including monochrome and the web menu. Hide and restore the controls after a selection. |
| 457 | [`2a0f3dd1` → `ba5be58f`][d454c] | Run `test_live_planning_link`, `test_receiver_strategy` and `test_simulation_estimate`. Compare with the earlier baseline above. Hold targets and workspace bytes fixed. Check the cost of covering clock uncertainty and cases the receiver cannot fit. Explain changes in feasibility without treating lower estimates as a pass. |
| 458 | [`2a0f3dd1` → `ba5be58f`][d454c] | Run `test_gui_link_planner`, `test_gui_controller` and `test_inspection`. Load a private configuration, populate the graph, then return to the public one. Recheck the preview, axes, values and cached results. Keep the separate hypothetical CLI calculation available. |
| 459 | [`10125ac1` → `c9b5ae9b`][d454d] | Run `test_gui_bitmaps`. Compare strong and weak neighboring bins inside and outside the searched region on the same scale. Check the first row, wrapped phase, narrow widths, frozen history and unchanged receiver decisions. |
| 460 | [`42221b0a` → `a0143115`][diff460] | Run `ctest -R '^(clock_sync\|gui_controller)$'`. Check that Default means 70 ms, changing clock accuracy preserves the allowance, explicit audio-error edits still round-trip, and FHSS respects the configured timing settings. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 454. When the receiver cannot keep up · changes

- [`52ace0a0` → `ae89e943`][d454a] Offer the receiver strategies and charge them against the selected processing budget.
- [`ae89e943` → `fe3e2c28`][d454b] Account for clock coverage and distinguish scheduled from continuous reception.
- [`2a0f3dd1` → `ba5be58f`][d454c] Recover weak short prefixes and reconcile the receiver’s workspace decisions with planning.
- [`10125ac1` → `c9b5ae9b`][d454d] Follow arrivals through long captures, including a clock step, a late join and loss of timing precision.

#### 456. An experimental dropdown in everyday use · changes

- [`a0143115` → `2a0f3dd1`][d456a] Group the experimental settings and indicate which choices lack a demonstrated speed benefit.
- [`2a0f3dd1` → `ba5be58f`][d454c] Restore the window dimensions, developer layout and consistent option colors across backends.

[diff453]: https://github.com/mirage335-colossus/pumpModem/compare/b581d41f494362dc3068fd594f560d67ba245395...c9f02d89d7c82796ccf96b2e8b39e2d37b7cfff8
[diff454]: https://github.com/mirage335-colossus/pumpModem/compare/52ace0a0e8e0f14baebcc113cdfb79d9a309fd1f...c9b5ae9bacad657fa9a3cf65ad988edc1173883b
[d454a]: https://github.com/mirage335-colossus/pumpModem/compare/52ace0a0e8e0f14baebcc113cdfb79d9a309fd1f...ae89e943757e1b8d7cc546434d31d37bf9cbb3e1
[d454b]: https://github.com/mirage335-colossus/pumpModem/compare/ae89e943757e1b8d7cc546434d31d37bf9cbb3e1...fe3e2c28aa946e518c5ef35c70fc029ecd9cd898
[d454c]: https://github.com/mirage335-colossus/pumpModem/compare/2a0f3dd142c97909f206145cd4f4eecb1cc72dcf...ba5be58f5e88eca57efac4034f0ae1f6f73b0d55
[d454d]: https://github.com/mirage335-colossus/pumpModem/compare/10125ac1db869a99f93f565a67c9e00fd03063ae...c9b5ae9bacad657fa9a3cf65ad988edc1173883b
[diff456]: https://github.com/mirage335-colossus/pumpModem/compare/a0143115e26b1fcaf4c50a44621f6c4071d223fb...ba5be58f5e88eca57efac4034f0ae1f6f73b0d55
[d456a]: https://github.com/mirage335-colossus/pumpModem/compare/a0143115e26b1fcaf4c50a44621f6c4071d223fb...2a0f3dd142c97909f206145cd4f4eecb1cc72dcf
[diff460]: https://github.com/mirage335-colossus/pumpModem/compare/42221b0ade92c5744f846208d0cc7d21155740d4...a0143115e26b1fcaf4c50a44621f6c4071d223fb
