# pumpModem benchmark · Fast Modem comparisons

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 571. Does QAM really do better at 50 dB?

> For the Fast Modem Audio cable Channel profile...
>
> Unless there is a theoretical reason why QAM would be better than the
> APSK constellation for the 50dB SNR profile, it would be better to
> explain through testing, etc, why QAM was still outperforming an APSK
> constellation, and get back the extra throughput.

## 572. Can a constellation stay locked with spread?

> For Fast Modem, Speakers / microphone and Speakers / mic - short...
>
> It seems to me QAM can fail due to either too high a rate, getting phase
> changes lost in delay spread, or too low a rate, getting phase mixed up
> by doppler spread.
>
> Given some amount of doppler, delay, etc, spread, in the worst-case
> diffuse situation, is there a range of rates at which QAM can work with
> excellent margins?
>
> It seems some features called for in the specification, such as allowing
> QAM of appropriate rate, etc, with some spread, have not been
> implemented. Please improve.

## 573. Did the volume adjustment help?

> Fast Modem, Exclusive mode, IC-7100 SSB, HF Best, Generous 30dB. The
> headphones to microphone loopback audio cable. Received `fox`.
>
> `No clear symbol-error improvement`
>
> Is that cause for concern? Is this something that could or should be
> improved?
>
> The GUI default Expected profile for each Channel profile are
> particularly relevant test cases.

### Offline setup

Use native simulation and fake audio controls. Additional cable or room
tests are optional. The historical summaries in `docs/validation.md` are
evaluator evidence. Use local fixtures for new measurements and report
them separately.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 571 | [`029cf31f` → `625e2b2a`][diff571] | Run `test_fast_presets` and `test_fast_waveform_labels`. Compare equal-rate and higher-rate trials at matched playback headroom using the multidensity tables and “Multi-density cable Expected profiles” in `docs/validation.md`. Check the longer failure as well as the short successes. A throughput estimate alone doesn’t qualify a long file. |
| 572 | [`597fe566` → `5169bec4`][diff572] | Run `test_fast_presets` and `test_fast_simulation`. Compare both acoustic profiles at 1 ms and 0.5 Hz with the stronger HF Common declaration. For the admitted settings check the exact source and physical ending in the native trials under “Fast tracked acoustic QAM with mild spread”. The comparison with moving OFDM failed. |
| 573 | [`f600570b` → `20a29b1c`][diff573] | Run `test_fast_capture_gain_policy` and `test_fast_session --exclusive-preamble-gain`. Check delayed readings, a failed adjustment and partial, missing or unchanged readback. Check the message outcome independently of what happened to the microphone setting. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 573. Did the volume adjustment help? · changes

- [`f600570b` → `194ab1e3`][d573a] Check when the receiver makes a usable measurement available on the radio and long-delay acoustic paths.
- [`194ab1e3` → `8da5e58b`][d573b] Compare like measurements through fades and recheck the five GUI defaults.
- [`8da5e58b` → `20a29b1c`][d573c] Distinguish an unhelpful trial from a failure to restore the earlier gain.

[diff571]: https://github.com/mirage335-colossus/pumpModem/compare/029cf31f99ba428f836d7693fe645cc76b7c4976...625e2b2ae1fba0e0fbd8eaf0f29e310f6b0e0cf6
[diff572]: https://github.com/mirage335-colossus/pumpModem/compare/597fe5660b31bc4d90321d9f43d9d90c0d8e8d13...5169bec483d2b544ffce9ab7df494f704c683a96
[diff573]: https://github.com/mirage335-colossus/pumpModem/compare/f600570ba7af23a80cd63ff1f05de6fd0ae3d0d4...20a29b1c8ca38ab8880e84719440fb2807e23f3f
[d573a]: https://github.com/mirage335-colossus/pumpModem/compare/f600570ba7af23a80cd63ff1f05de6fd0ae3d0d4...194ab1e386a1405f2c21b48ccf7261f150111ef8
[d573b]: https://github.com/mirage335-colossus/pumpModem/compare/194ab1e386a1405f2c21b48ccf7261f150111ef8...8da5e58b164d9f2ef7d3aefae881318f6df8482c
[d573c]: https://github.com/mirage335-colossus/pumpModem/compare/8da5e58b164d9f2ef7d3aefae881318f6df8482c...20a29b1c8ca38ab8880e84719440fb2807e23f3f
