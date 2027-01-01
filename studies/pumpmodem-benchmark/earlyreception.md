# pumpModem benchmark · Very slow signals and large files

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the
agent only the quoted prompt and the **Before** tree without Git history.
These prompts are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 607. Can the individual chips be heard?

> For Very Slow Status Messages, how well does this work if the individual
> phase/amplitude shifts are buried in noise? With 3dBm, -170dB, even
> just sending an 'a' at 1Hz or 100Hz, can this actually be received?
>
> Please improve. Please also allow Rate down to 0.01Hz.

## 608. How long to send an 'a'?

> Suppose 3dBm transmit power, 170dB attenuation, Rate 1200Hz, Target
> SNR -10. How long will it take to send an 'a'? How likely is this to
> actually work? What about 200dB, 230dB?
>
> Please make it practical to try these without waiting years to find
> out. What difference would a hobbyist GPS disciplined oscillator make,
> with or without an oven? Please include these choices in Simulation.

## 609. One bit and the simulation seems stuck

> Simulation, binary 0, Rate 3600Hz, carrier 1500Hz, Target SNR -8,
> 3dBm -170dB, no key. Apparently nothing is received.
>
> Sometimes the simulation seems to stop at some percentage towards
> the end, not always the same percentage. What is it doing? Please
> investigate and correct.

## 610. The phase changes during a bit

> Regarding very narrowband dwelling on long symbols... What if during
> transmission of just one bit the phase changes substantially? The
> amplitude may also change. Does the whole bit have to be lost?
>
> Please improve reception. Please check that the receiver doesn't
> start finding bits where there aren't any.

## 611. A hundred hours per bit

> If a long single symbol is used, this must not exceed the clock drift
> (aka. phase noise) such that the shifted phase is buried in this
> randomness.
>
> Suppose the phase is useful for maybe 100 seconds, yet it takes 100
> hours to send one bit. Could we still make use of the entire signal?
> Please improve. How well does the Link Planner RX success probability
> agree with what the receiver can actually do?

## 612. How much error correction for a large file?

> Regarding Fast Modem, please improve the defaults for transferring
> files, eg. 100KB, 5MB. Occasionally having to send a file again is
> acceptable. Taking much longer every time is undesirable.
>
> How much closer to maximum throughput could we get with better error
> correction? More computation at the receiver is acceptable. Please
> investigate for audio cable, radio, and speakers / microphone.

### Offline setup

Use the historical Release build with tests and GUI enabled, Python 3,
generated audio and the simulated devices. Run named test executables
from the build directory. For 608 and 612 use the matching source tree
for the Python checks. The coding study includes recorded decoder trials
for offline analysis. No external decoder download is needed.

## Reference changes

**Evaluator only.** The long-duration estimates and the sampled receiver
checks answer different questions. Compare measured reception on the
shorter fixtures separately from projections for days or years.

| Task | Before → After | What to check at After |
|---|---|---|
| 607 | [`248079a2` → `97169c70`][diff607] | Run `test_weak_signal`, `test_pattern_search`, `test_tuning` and `test_gui_controller`. Check exact incremental `011` and one completion at 1 and 100 Hz, silence on noise alone, and 12,800-second symbols at 0.01 Hz. Check the limits of clock coverage separately. |
| 608 | [`97169c70` → `1dd4c1ba`][diff608] | Run `test_correlation_experiment`, `test_simulation_estimate`, `test_gui_controller` and the `cli` CTest. Repeat the first `analyze-link` command in `docs/1200hz-weak-link-planning.md`. Compare 31.55 minutes of payload with 42.13 minutes of simulated audio. Check power sign, oscillator effects and when the receiver estimate is unavailable. |
| 609 | [`1dd4c1ba` → `1584cecb`][diff609] | Run `test_live_profiles long_fft`, `test_live_profiles long_seeds`, `test_pattern_fft_batch` and `test_live_resources`. Check pending reception, one completion after observed absence and elapsed time while audio progress stalls. The full-size seed 1 run in `docs/validation.md` is historical evidence. Its temporary probe is outside the tree. |
| 610 | [`3c332ca3` → `2471c943`][diff610] | Run `test_pattern_drift`, `test_pattern_fft_batch` and `test_pattern_receiver`. Recover `001` through phase reversals and wander on both receiver paths. Try gain steps, a strong fragment, a filter tail and noise alone. Change chunk size and workspace. |
| 611 | [`ebf7f12c` → `2373fba5`][diff611] | Run `test_pattern_differential`, `test_receiver_differential`, `test_differential_probability` and `test_differential_receiver_probability`. Check weak windows, noise rejection, bounded storage and predictions against independently sampled captures. Check the reported uncertainty and limits of extrapolation. |
| 612 | [`bd74640e` → `2af1136b`][diff612] | Run `test_fast_transfer`, `test_fast_codec`, `test_gui_fast` and the `fast_cli` CTest. Compare airtime from 100,000 bytes through 16 MiB, including final fill and interruptions. Repeat both Python calculations in `docs/fast-coding-study.md` with its archived CSV. Distinguish measured transfers from modeled coding gains. |

### Development stages

These ranges trace the relevant steps in order. Tasks without a list
below have a single solution commit.

#### 608. How long to send an 'a'? · changes

- [`97169c70` → `48f87000`][d608a] Estimate extreme durations without rendering the audio.
- [`48f87000` → `472a86a1`][d608b] Apply the selected oscillator to planning and sampled simulation.
- [`472a86a1` → `1dd4c1ba`][d608c] Correct the remaining work estimate and compare the 1,200 Hz cases.

#### 609. One bit and the simulation seems stuck · changes

- [`1dd4c1ba` → `ec104d05`][d609a] Acquire the pending bit. The full-size probe still timed out before completion.
- [`ec104d05` → `1584cecb`][d609b] Show where the wait occurs and finish the same case with all 1,914 search alternatives.

#### 611. A hundred hours per bit · changes

- [`ebf7f12c` → `0e899178`][d611a] Recover bits using shorter periods of coherence. The previous probability estimate is withheld.
- [`0e899178` → `2373fba5`][d611b] Estimate reception across the available detectors and check against independent captures.

#### 612. How much error correction for a large file? · changes

- [`bd74640e` → `1f16be44`][d612a] Revise bulk defaults across the channels and check actual framing overhead.
- [`1f16be44` → `e7cb4c88`][d612b] Compare candidate codes, sampled channel limits and file repair costs.
- [`e7cb4c88` → `2af1136b`][d612c] Reconcile the study with the shipping format and document the assumptions and reproduction steps.

[diff607]: https://github.com/mirage335-colossus/pumpModem/compare/248079a20133bb25e32a18a789a321df96c01278...97169c708d374cbdfecf6a25a2e6677748e35f0c
[diff608]: https://github.com/mirage335-colossus/pumpModem/compare/97169c708d374cbdfecf6a25a2e6677748e35f0c...1dd4c1ba5035605d90c2e3b515c6cb73fd492a55
[diff609]: https://github.com/mirage335-colossus/pumpModem/compare/1dd4c1ba5035605d90c2e3b515c6cb73fd492a55...1584cecb74da3bcbdaceee1b5a476ae5f841883a
[diff610]: https://github.com/mirage335-colossus/pumpModem/compare/3c332ca3077697eff6c22bc1b16445ec8c1738dc...2471c94390df9def9599fb5a6d6d557bb02fae30
[diff611]: https://github.com/mirage335-colossus/pumpModem/compare/ebf7f12c45efc18d24b085d73274cdf280390279...2373fba5f6fc6a1d23d93037f21f914f5d3830f7
[diff612]: https://github.com/mirage335-colossus/pumpModem/compare/bd74640e5cc9dcf5e696a71d3ad1ba5713b21fbe...2af1136befdd8004e75198ad2f9b38149e51246b
[d608a]: https://github.com/mirage335-colossus/pumpModem/compare/97169c708d374cbdfecf6a25a2e6677748e35f0c...48f87000bf697f2c09b4fe18e4cbef29edc1a8cc
[d608b]: https://github.com/mirage335-colossus/pumpModem/compare/48f87000bf697f2c09b4fe18e4cbef29edc1a8cc...472a86a1a9571670998559c815ab6cebfb49cf26
[d608c]: https://github.com/mirage335-colossus/pumpModem/compare/472a86a1a9571670998559c815ab6cebfb49cf26...1dd4c1ba5035605d90c2e3b515c6cb73fd492a55
[d609a]: https://github.com/mirage335-colossus/pumpModem/compare/1dd4c1ba5035605d90c2e3b515c6cb73fd492a55...ec104d052257bca9b83aed14b31a86a53aa51105
[d609b]: https://github.com/mirage335-colossus/pumpModem/compare/ec104d052257bca9b83aed14b31a86a53aa51105...1584cecb74da3bcbdaceee1b5a476ae5f841883a
[d611a]: https://github.com/mirage335-colossus/pumpModem/compare/ebf7f12c45efc18d24b085d73274cdf280390279...0e8991780e6bb2c88ce94a823b36dadf894cd7ea
[d611b]: https://github.com/mirage335-colossus/pumpModem/compare/0e8991780e6bb2c88ce94a823b36dadf894cd7ea...2373fba5f6fc6a1d23d93037f21f914f5d3830f7
[d612a]: https://github.com/mirage335-colossus/pumpModem/compare/bd74640e5cc9dcf5e696a71d3ad1ba5713b21fbe...1f16be44ea3b4b4ee80d0c8060e6590fa14b91d9
[d612b]: https://github.com/mirage335-colossus/pumpModem/compare/1f16be44ea3b4b4ee80d0c8060e6590fa14b91d9...e7cb4c88e4876e736e072551dce4a901134436c6
[d612c]: https://github.com/mirage335-colossus/pumpModem/compare/e7cb4c88e4876e736e072551dce4a901134436c6...2af1136befdd8004e75198ad2f9b38149e51246b
