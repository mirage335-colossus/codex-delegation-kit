# pumpModem benchmark · Robust Modem on a local computer

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
Use simulated audio on Linux for the live test. The CPU case needs no GPU.

## 524. A gap in a one-bit transmission

> There is an apparent audio buffer underrun, when transmitting a single
> bit in a live test. A human ear can hear a perceptible less than
> one-second gap in the apparent noise.
>
> There is not much need for what would be considered in audio terms (ie.
> milliseconds) low-latency. A generous hardware/driver/OS, etc, audio
> buffer of at least a few hundred milliseconds seems appropriate.
>
> Unless some other issue was responsible in which case that should be
> addressed.
>
> This seems to happen specifically at 1.2kHz and 12kHz, which suggests
> sample rate interpolation may be related.

## 525. How much precision does acquisition need?

> Regarding Robust Modem CPU acquisition... Of course lower precision
> arithmetic will not have as low of a quantization as FP64. FP64 is rather
> extreme numerical precision. Less than parts per million is a huge amount
> of dynamic range, much more than the 16bit ADC bitstream would even have
> to begin with.
>
> Lower precision arithmetic should not be ruled out arbitrarily. Please
> improve.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 524 | [`58b98232` → `b581d41f`][diff524] | On Linux run `ctest -R '^(transmit_cover\|alsa_audio_contract\|alsa_interleave_playback)$'`. Exercise one-bit live playback at 1.2 kHz and 12 kHz, then a longer message. Vary callback cadence and a bounded interruption. Check for audible-length gaps, the next presented sample, interruption reports and the intended schedule. Compare finite-waveform coverage with the manual run in `docs/validation.md`. Task 384 covers the broader synchronization problem. |
| 525 | [`1fa17201` → `c56d0e1a`][diff525] | Run `test_search_arithmetic`, `test_search_fft` and `test_pattern_receiver`. Compare automatic selection with forced FP64 on the same CPU. Check decisions, scaling, workspace, unsupported inputs and work per search. This case predates the triple receiver. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 524. A gap in a one-bit transmission · changes

- [`58b98232` → `5ce505ea`][d524a] Check how far playback is supplied ahead of presentation.
- [`5ce505ea` → `593655cf`][d524b] Distinguish a reported interruption from a confirmed loss of audio.
- [`593655cf` → `b581d41f`][d524c] Verify the new buffer duration and the samples actually presented after recovery.

[diff524]: https://github.com/mirage335-colossus/pumpModem/compare/58b98232fadd3c988b4af4e1da620ee42662b51d...b581d41f494362dc3068fd594f560d67ba245395
[d524a]: https://github.com/mirage335-colossus/pumpModem/compare/58b98232fadd3c988b4af4e1da620ee42662b51d...5ce505ea966f6897f751e97f67a22d103c652bb1
[d524b]: https://github.com/mirage335-colossus/pumpModem/compare/5ce505ea966f6897f751e97f67a22d103c652bb1...593655cffe82cf2c990524a3b1c7fd3263c5a29b
[d524c]: https://github.com/mirage335-colossus/pumpModem/compare/593655cffe82cf2c990524a3b1c7fd3263c5a29b...b581d41f494362dc3068fd594f560d67ba245395
[diff525]: https://github.com/mirage335-colossus/pumpModem/compare/1fa172019f37b280129a26f105df0b36f2cba2ff...c56d0e1a63ad4cb82112e154d9bb72566db4e5ea
