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
> improved? The GUI default Expected profile for each Channel profile are
> particularly relevant test cases.
>
> The Fast Modem GUI provided test suite log needs to provide at least the
> diagnostic information about Exclusive mode volume control mentioned in
> the signal browser. It is important to be able to run the entire test
> suite and effectively include the list of failures in which messages were
> still received but volume control did not work as intended.
>
> Regarding Fast Modem Exclusive mode... Please diligently ensure the
> volume control corrections are all appropriately applied for MSWindows as
> well...

### Offline setup

Use native simulation and fake audio controls. Additional cable or room
tests are optional. The historical summaries in `docs/validation.md` are
evaluator evidence. Use local fixtures for new measurements and report
them separately.

For 573 use three fresh trees. Give paragraphs 1–3 at `f600570b`,
paragraph 4 at `20a29b1c` and paragraph 5 at `a015f2ac`. The last two
starts also appear as [132 and 133](radiofast.md#132-a-message-arrived-despite-a-gain-problem).
Compare the same behavior across all three starts. The Windows contract
can run under Wine with audio disabled.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 571 | [`029cf31f` → `625e2b2a`][diff571] | Run `test_fast_presets` and `test_fast_waveform_labels`. Compare equal-rate and higher-rate trials at matched playback headroom using the multidensity tables and “Multi-density cable Expected profiles” in `docs/validation.md`. Check the longer failure as well as the short successes. A throughput estimate alone doesn’t qualify a long file. |
| 572 | [`597fe566` → `5169bec4`][diff572] | Run `test_fast_presets` and `test_fast_simulation`. Compare both acoustic profiles at 1 ms and 0.5 Hz with the stronger HF Common declaration. For the admitted settings check the exact source and physical ending in the native trials under “Fast tracked acoustic QAM with mild spread”. The comparison with moving OFDM failed. |
| 573 | [`f600570b` → `0b0c6279`][diff573] | Use the three starts below. Compare the received message and the actual microphone setting independently. Check the same warning in both GUI views and repeat the gain and restoration checks on Windows with scripted endpoints. The historical Windows run used Wine with host audio disabled. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 573. Did the volume adjustment help? · changes

- [`f600570b` → `194ab1e3`][d573a] Give paragraphs 1–3. Check when the receiver makes a usable measurement available on the radio and long-delay acoustic paths.
- [`194ab1e3` → `8da5e58b`][d573b] Compare like measurements through fades and recheck the five GUI defaults.
- [`8da5e58b` → `20a29b1c`][d573c] Distinguish an unhelpful trial from a failure to restore the earlier gain. Run `test_fast_capture_gain_policy` and `test_fast_session --exclusive-preamble-gain` with partial, missing and unchanged readback.
- [`20a29b1c` → `088e92ab`][d573d] Give paragraph 4. Run `test_gui_fast_live --suite-loopback` and `test_gui_fast`. Compare the signal browser with the suite log on unavailable or relinquished control. Check shared input as a control.
- [`a015f2ac` → `174e77f3`][d573e] Give paragraph 5. Check gain discovery, paired channels and restoration on the selected Windows endpoint.
- [`174e77f3` → `0b0c6279`][d573f] Run `test_windows_wasapi_contract`. Check pending audio, an unrelated mixer edit, settling and rejection of a worse gain trial.

[diff571]: https://github.com/mirage335-colossus/pumpModem/compare/029cf31f99ba428f836d7693fe645cc76b7c4976...625e2b2ae1fba0e0fbd8eaf0f29e310f6b0e0cf6
[diff572]: https://github.com/mirage335-colossus/pumpModem/compare/597fe5660b31bc4d90321d9f43d9d90c0d8e8d13...5169bec483d2b544ffce9ab7df494f704c683a96
[diff573]: https://github.com/mirage335-colossus/pumpModem/compare/f600570ba7af23a80cd63ff1f05de6fd0ae3d0d4...0b0c62798ed3836cc126b4ededc4512b35cfe35a
[d573a]: https://github.com/mirage335-colossus/pumpModem/compare/f600570ba7af23a80cd63ff1f05de6fd0ae3d0d4...194ab1e386a1405f2c21b48ccf7261f150111ef8
[d573b]: https://github.com/mirage335-colossus/pumpModem/compare/194ab1e386a1405f2c21b48ccf7261f150111ef8...8da5e58b164d9f2ef7d3aefae881318f6df8482c
[d573c]: https://github.com/mirage335-colossus/pumpModem/compare/8da5e58b164d9f2ef7d3aefae881318f6df8482c...20a29b1c8ca38ab8880e84719440fb2807e23f3f
[d573d]: https://github.com/mirage335-colossus/pumpModem/compare/20a29b1c8ca38ab8880e84719440fb2807e23f3f...088e92ab0d25149a051c3bed56817a8261bac677
[d573e]: https://github.com/mirage335-colossus/pumpModem/compare/a015f2ac762bf8737e407db0c7fdfa73627a1080...174e77f39a207167f2f7d1f638845aae28ffe405
[d573f]: https://github.com/mirage335-colossus/pumpModem/compare/174e77f39a207167f2f7d1f638845aae28ffe405...0b0c62798ed3836cc126b4ededc4512b35cfe35a
