# pumpModem benchmark · Long symbols, shaped pulses and replay

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the
agent only the quoted prompt and the **Before** tree without Git history.
These prompts are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 602. Four hours per bit with Burst off

> Issues, regressions, etc, may have been introduced since the
> implementation of Symbol_Burst. With Symbol_Burst off, why should it
> take more memory to transmit three bits at four hours per bit?
> Please correct this.

## 603. A different answer with more memory

> On Windows, giving the Robust Modem receiver more DSP workspace seems
> to change the scores for the very same signal. Please check this with
> pulse shaping and some sample clock error.

## 604. Clipping at ordinary transmit volume

> With DSSS enabled, it seems possible to have excessive clipping even
> at the default transmit volume. Please correct this. Please also check
> that Sched_Hop still works, particularly with very weak signals.

## 605. Getting the first bit of a lunar signal

> Regarding the Earth Moon Earth example... With 128 seconds per bit and
> a very strong signal, it seems to get the first bit. Please try sending
> three bits. The receiver should actually finish receiving the message.

## 606. What happened to Help?

> In simulation, “Help” is received, then a space, and “Help” seems to
> have disappeared. Please check what's shown as the bits come in and
> what's actually available at the end of the replay.

### Offline setup

Use a native Release build with CMake 3.21 or newer, C++20, OpenSSL 3,
`-DBUILD_TESTING=ON` and `-DDATAPUMP_BUILD_GUI=OFF`. For 603 use Windows
with MSVC and compare with Linux. Use Linux for the other tasks. The
playback tests use the supplied ALSA stub. No radio or sound card is needed.

## Reference changes

**Evaluator only.** Run the named tests from the matching build at **After**.
The checks below use synthetic inputs from the historical trees.

| Task | Before → After | What to check at After |
|---|---|---|
| 602 | [`b1396a90` → `10749121`][diff602] | Run `test_pattern_code` and `test_symbol_burst_transmit`. The four-hour transmitter with Burst off must stay below 16 KiB with exact duration. With Burst enabled, check the reported workspace against the construction limit, symbol timing, quiet stops and Tune. |
| 603 | [`04aaa871` → `292d100f`][diff603] | Run `test_pattern_correlator paired_pulse_origin_parities_and_canonical_quarters` and the full `test_pattern_correlator`. Compare the 64 KiB and 4 MiB paths at +200 ppm. Check both scores at the original tolerance, all 48 sampled intervals, bit labels and trial order. |
| 604 | [`292d100f` → `a8109843`][diff604] | Run `test_alsa_audio --dsss-clipping-diagnostic`, `test_alsa_audio --interleave`, `test_sched_hop_transmit` and `test_sched_hop_receiver --weak-chain`. Check fractional playback against the original clipping energy limit, unchanged rectangular chips and correct joint reception of four individually weak symbols. |
| 605 | [`0e9d64f6` → `2bf9ac81`][diff605] | Run `test_frequency_axis_probability --strict-end 128 30 3 3` and `test_pattern_startup_guide`. Both searches must agree on one stream, three exact bits in order and one completion after the required absence. Check that ambiguous or incomplete evidence cannot revise an emitted bit. |
| 606 | [`b5154207` → `499c7e04`][diff606] | Run `test_live --replay-staging` and `test_live --transmit-capture`. Step through replay, then jump straight to the deadline. Check earlier pending bits across revisions, one final result per message with its own content, and cancellation or storage refusal without losing unrelated results. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 604. Clipping at ordinary transmit volume · changes

- [`292d100f` → `0e9d64f6`][d604a] Allow for reconstruction peaks when shaping the source.
- [`2bf9ac81` → `11b2c3b2`][d604b] Distinguish the new headroom from earlier waveform measurements.
- [`91ac3966` → `a8109843`][d604c] Check which scheduled waveforms are limited and recalibrate the weak signal without changing admission thresholds.

#### 605. Getting the first bit of a lunar signal · changes

- [`0e9d64f6` → `dfda0aee`][d605a] Refine reception after an early first bit and require the complete message through physical end.
- [`dfda0aee` → `2bf9ac81`][d605b] Test refusal and preservation of the published bit using the original search geometry.

#### 606. What happened to Help? · changes

- [`b5154207` → `783a9e26`][d606a] Retain independent completions and verify each one's received content.
- [`b0517945` → `499c7e04`][d606b] Preserve earlier replay frames when a later interpretation replaces or merges a result.

[diff602]: https://github.com/mirage335-colossus/pumpModem/compare/b1396a90455e997790df89026f4c57c76b20163b...107491218a120a25652d360bfdfd83058b0ad94a
[diff603]: https://github.com/mirage335-colossus/pumpModem/compare/04aaa87198adb6ff68a938538beb723cf7e9f053...292d100ffb2d3b0ec05e926e1f3644d362e16aff
[diff604]: https://github.com/mirage335-colossus/pumpModem/compare/292d100ffb2d3b0ec05e926e1f3644d362e16aff...a810984363ea9d9e293dc116f186fd36541da61e
[diff605]: https://github.com/mirage335-colossus/pumpModem/compare/0e9d64f63ff7fd31640bdbe911ac13a32c97393e...2bf9ac81d9433cff712241546fffa6a08dd2893f
[diff606]: https://github.com/mirage335-colossus/pumpModem/compare/b5154207eafedf35b339928ddb3366c2c65938f9...499c7e0405c56365b469c878d7ec9736f4764ce3
[d604a]: https://github.com/mirage335-colossus/pumpModem/compare/292d100ffb2d3b0ec05e926e1f3644d362e16aff...0e9d64f63ff7fd31640bdbe911ac13a32c97393e
[d604b]: https://github.com/mirage335-colossus/pumpModem/compare/2bf9ac81d9433cff712241546fffa6a08dd2893f...11b2c3b22f4986875d80d42865e0ebc5cb738122
[d604c]: https://github.com/mirage335-colossus/pumpModem/compare/91ac3966dce08329000a69c45acff592b46c7cc5...a810984363ea9d9e293dc116f186fd36541da61e
[d605a]: https://github.com/mirage335-colossus/pumpModem/compare/0e9d64f63ff7fd31640bdbe911ac13a32c97393e...dfda0aee14f3086ce8d0c55a92ed2fc7e16933a8
[d605b]: https://github.com/mirage335-colossus/pumpModem/compare/dfda0aee14f3086ce8d0c55a92ed2fc7e16933a8...2bf9ac81d9433cff712241546fffa6a08dd2893f
[d606a]: https://github.com/mirage335-colossus/pumpModem/compare/b5154207eafedf35b339928ddb3366c2c65938f9...783a9e26dd88f6bfebb90874651dbfee03ddf0a4
[d606b]: https://github.com/mirage335-colossus/pumpModem/compare/b051794503de48c71f6cf434562d272da03d2b45...499c7e0405c56365b469c878d7ec9736f4764ce3
