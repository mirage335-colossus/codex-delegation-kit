# pumpModem benchmark · Clock-following and multiday reception

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the
agent only the quoted prompt and the **Before** tree without Git history.
These prompts are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 499. Following a clock correction during audio

> Please make the continuous Robust audio stream follow system clock
> corrections while recording or playing. Keep the transmitted and received
> waveform intact through the correction. Please make the limits clear.

## 500. Receiving a bit over several days

> Some messages can take days per bit. The transmitter's time may keep
> changing while the receiver is listening. Please compare ways of tracking
> the signal over the complete observation. Check that a timing update
> doesn't make a weak bit harder to receive.

## 501. Did the receiver capture the whole observation?

> Please show which audio-device samples actually reached the receiver and
> how they map to its input timeline. A discontinuity or incomplete capture
> should be clear before the receiver accepts the observation.

## 502. Can the cable test support admission?

> A short audio-cable test can make reception look convincing. Please check
> what it shows about the receiver's noise assumptions, and when an
> observation should be accepted or refused.

### Offline setup

Use Python 3 with NumPy, SciPy and PyTorch. From the source tree, configure
the native CLI build under `build/dev-cli`. Build the optional target
`triad_audio_stream` for 499 and 501 or `triad_tracking_export` for 500.
Run the Python checks from the source root. For 502 the evaluator can
compare the short cable results under
`docs/validation-data/triad-v3/2026-11-06-physical-admission/` at **After**.
Use synthetic fixtures for new work. No hardware or system clock changes
are needed.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Use synthetic clocks and audio fixtures. Keep the host clock
unchanged.

| Task | Before → After | What to check at After |
|---|---|---|
| 499 | [`c9ab2156` → `95804f6f`][diff499] | Run `python3 tests/test_triad_continuous.py` and `python3 tests/test_triad_audio_stream.py build/dev-cli/triad_audio_stream`. Check correction steps and continuing drift on playback and capture. Preserve the logical samples and pattern identity, bound rate correction, reject unsupported providers and prevent simultaneous clock-follow policies. |
| 500 | [`95804f6f` → `3c563d48`][diff500] | Run `python3 tests/test_triad_multiday_likelihood.py`, `python3 tests/test_triad_persistent_tracking.py`, `python3 tests/test_triad_multiday_tracker_check.py build/dev-cli/triad_tracking_export` and `python3 tests/test_triad_multiday_block_mc.py`. Compare persistent and reset tracking on the same seeded observations. State the simulated duration and acquisition assumptions. |
| 501 | [`3c563d48` → `7ac6bc22`][diff501] | Build `triad_audio_stream`. Run `python3 tests/test_triad_audio_stream.py build/dev-cli/triad_audio_stream` and `python3 tests/test_triad_physical_run.py`. Check exact native-sample coordinates, complete receipts, bounded queues, wrong observation formats, discontinuities, truncation and missing clock-pipeline evidence. |
| 502 | [`3c563d48` → `7ac6bc22`][diff501] | Run `python3 tests/test_triad_physical_noise_profile.py`, `python3 tests/test_triad_physical_admission.py` and `python3 tests/test_triad_physical_qualification.py`. Use the synthetic device-free fixtures and the archived short cable evidence. Check changed hardware or mixer bindings, independent noise input, clipping, incomplete receipts and the limits of the conditional noise-only result. Do not claim a general physical false-admission rate. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 499. Following a clock correction during audio · changes

- [`c9ab2156` → `ad49bcba`][d499a] Add system-clock-following audio and exercise a correction during continuous output.
- [`ad49bcba` → `95804f6f`][d499b] Extend correction tracking to dated device input and output, retain sample timing and validate the public policy.

#### 500. Receiving a bit over several days · changes

- [`95804f6f` → `99b6a61f`][d500a] Compare the tracking strategies over the multiday clock and channel fixture.
- [`99b6a61f` → `3c563d48`][d500b] Carry state between observations and check the effect of small corrections on weak signals.

[diff499]: https://github.com/mirage335-colossus/pumpModem/compare/c9ab215667ac679f7e5f4c28f1bf64dedb93f9d3...95804f6fce8a7e2f2e74aeea622a4e808f82c933
[d499a]: https://github.com/mirage335-colossus/pumpModem/compare/c9ab215667ac679f7e5f4c28f1bf64dedb93f9d3...ad49bcbaa07dedff05945024a4240517de6eea84
[d499b]: https://github.com/mirage335-colossus/pumpModem/compare/ad49bcbaa07dedff05945024a4240517de6eea84...95804f6fce8a7e2f2e74aeea622a4e808f82c933
[diff500]: https://github.com/mirage335-colossus/pumpModem/compare/95804f6fce8a7e2f2e74aeea622a4e808f82c933...3c563d486091143d93e81f3c4f7a6739ace919e9
[d500a]: https://github.com/mirage335-colossus/pumpModem/compare/95804f6fce8a7e2f2e74aeea622a4e808f82c933...99b6a61fcbac99bc3cbe5762ce9c29327fc17bba
[d500b]: https://github.com/mirage335-colossus/pumpModem/compare/99b6a61fcbac99bc3cbe5762ce9c29327fc17bba...3c563d486091143d93e81f3c4f7a6739ace919e9
[diff501]: https://github.com/mirage335-colossus/pumpModem/compare/3c563d486091143d93e81f3c4f7a6739ace919e9...7ac6bc22daf3f4a1fde9dab75cc8414b8d120723
