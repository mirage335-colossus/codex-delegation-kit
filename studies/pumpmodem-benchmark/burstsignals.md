# pumpModem benchmark · Bursts, Helper Carrier and noise

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
These prompts are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 397. Give the receiver time to catch up

> For some transmissions it may be quite reasonable to wait between symbols
> to give the receiving computer time to keep up.
>
> Please allow transmitting whole symbols in bursts, with some variation in
> the wait if desired. It is important to actually receive the entire
> message, even if there are very long gaps.

## 398. Expanding the Helper Carrier plot

> Please make it possible to right click the Helper Carrier waterfall plot
> for a full screen Helper Carrier view, as with the usual waterfall.

## 399. A strong pilot but poor audio

> Regarding Helper Carrier... The pilot tone could be quite strong, but is
> there substantial distortion? It would be useful to see if the audio level
> is excessive.
>
> Please improve the measurements shown with the received signal.

## 400. A noise floor on the transmitted audio

> Please make it possible to add a cryptographically random background noise
> floor to the audio being transmitted, including with Helper Carrier. This
> should be optional.
>
> Please also try transmitting and receiving with triple Robust Modem with a
> realistic approximation of this noise floor.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 397 | [`de8699b4` → `904dcfe4`][diff397] | Run `ctest -R '^(symbol_burst\|symbol_burst_transmit\|symbol_burst_receiver\|symbol_burst_live)$'` and `test_symbol_burst_live` with `--paced-plain-on`, `--paced-keyed-on` and `--paced-held-keyed-on` separately. Compare the corresponding Off controls. Require exact bits through the last symbol, correct end time, drained queues and clean stop. A completed eight-bit prefix of a 16-bit message fails. |
| 398 | [`d4b76ec4` → `458c2d24`][diff398] | Run `test_gui_application --expanded-spectrum`, `test_gui_interactions` and `test_gui_bitmaps --waterfall-only`. With Helper Carrier off and on, right-click both plots in turn. Check the displayed frequency range, return gesture and unchanged main tuning. Repeat in the available desktop backends. |
| 399 | [`458c2d24` → `79ab1c03`][diff399] | Run `ctest -R '^(live_helper_presence\|signal_view)$'`. Vary gain, local noise, nearby tones and known harmonics. Compare the current and retained readings, input peaks and behavior across a gap. Check unresolved and out-of-band harmonics. Energy from another signal must not be presented as proven clipping. |
| 400 | [`862997c3` → `e17d2c02`][diff400] | Build the historical triad test targets, including those excluded from the default build. Run `ctest -R '^(background_noise\|background_noise_cli\|audio_output\|background_noise_live\|triad_v3_channel)$'`. Check disabled output, fresh transmissions, measured level across the output band and replay of captured samples. Compare the offline receiver result in `docs/triad-background-noise.md`. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 397. Give the receiver time to catch up · changes

- [`de8699b4` → `45846aad`][d397a] Schedule whole symbols on the shared clock.
- [`45846aad` → `ead3626b`][d397b] Keep listening after a message without extending its completion deadline.
- [`ead3626b` → `659e7001`][d397c] Test reception against an independently paced source.
- [`659e7001` → `049e84ed`][d397d] Recover the complete row in sparse, competing receiver profiles.
- [`049e84ed` → `72189bce`][d397e] Exercise backlog recovery and correct the test stimuli.
- [`72189bce` → `482b4bb2`][d397f] Reduce capture stalls during live display updates.
- [`482b4bb2` → `5e36891b`][d397g] Preserve room for received bits under memory pressure.
- [`5e36891b` → `5e38b6f6`][d397h] Check the paced runs and ordinary live path together.
- [`5e38b6f6` → `6ac28bca`][d397i] Correct storage reservations and keep separate symbol clocks independent.
- [`6ac28bca` → `83975bd8`][d397j] Reduce publication work during the final drain.
- [`83975bd8` → `904dcfe4`][d397k] Check the corrected source against the final paced, stop and compatibility results in `docs/validation.md`.

#### 399. A strong pilot but poor audio · changes

- [`458c2d24` → `dae58eac`][d399a] Measure the pilot against a local noise band and track input level.
- [`dae58eac` → `79ab1c03`][d399b] Distinguish summed harmonic power, the strongest resolved harmonic and unavailable measurements.

#### 400. A noise floor on the transmitted audio · changes

- [`862997c3` → `b4e960de`][d400a] Introduce the optional transmit floor and compare equivalent level settings.
- [`b4e960de` → `74711490`][d400b] Check final output across audio backends, including resampling and unsupported configurations.
- [`74711490` → `e17d2c02`][d400c] Record the triple Robust Modem transmit and receive experiment and its limits.

[diff397]: https://github.com/mirage335-colossus/pumpModem/compare/de8699b47b6b0a4c58b816a1894c974858eb35a3...904dcfe4089edfcfba706bb5e5c73c6d47217626
[d397a]: https://github.com/mirage335-colossus/pumpModem/compare/de8699b47b6b0a4c58b816a1894c974858eb35a3...45846aadba4c09c00229c7d05ea6b3cbbcd5d714
[d397b]: https://github.com/mirage335-colossus/pumpModem/compare/45846aadba4c09c00229c7d05ea6b3cbbcd5d714...ead3626b99512e934285b1e67c6453cb507b27a6
[d397c]: https://github.com/mirage335-colossus/pumpModem/compare/ead3626b99512e934285b1e67c6453cb507b27a6...659e7001d6405ed682bfd0bb9050ba7031cc1aba
[d397d]: https://github.com/mirage335-colossus/pumpModem/compare/659e7001d6405ed682bfd0bb9050ba7031cc1aba...049e84edc1f8d3b6b69fef661680ff0e0100bc04
[d397e]: https://github.com/mirage335-colossus/pumpModem/compare/049e84edc1f8d3b6b69fef661680ff0e0100bc04...72189bce6db6f2c7476039ef8d2852fd6236aa6d
[d397f]: https://github.com/mirage335-colossus/pumpModem/compare/72189bce6db6f2c7476039ef8d2852fd6236aa6d...482b4bb220b9d4527085bab8a9b804f5d6e96d18
[d397g]: https://github.com/mirage335-colossus/pumpModem/compare/482b4bb220b9d4527085bab8a9b804f5d6e96d18...5e36891bba8677dc4687488f36961d4ed2b77b03
[d397h]: https://github.com/mirage335-colossus/pumpModem/compare/5e36891bba8677dc4687488f36961d4ed2b77b03...5e38b6f6212151053b1b83483bbd58577788e531
[d397i]: https://github.com/mirage335-colossus/pumpModem/compare/5e38b6f6212151053b1b83483bbd58577788e531...6ac28bca6187b6baec799abb9fb9d71cc112431c
[d397j]: https://github.com/mirage335-colossus/pumpModem/compare/6ac28bca6187b6baec799abb9fb9d71cc112431c...83975bd8054f336a5aaa01205b8f54db6d5b13f9
[d397k]: https://github.com/mirage335-colossus/pumpModem/compare/83975bd8054f336a5aaa01205b8f54db6d5b13f9...904dcfe4089edfcfba706bb5e5c73c6d47217626
[diff398]: https://github.com/mirage335-colossus/pumpModem/compare/d4b76ec47431ad63f2965ef808c62ab851d5205a...458c2d247c295d15d2d9db2212b688c3121e8c4b
[diff399]: https://github.com/mirage335-colossus/pumpModem/compare/458c2d247c295d15d2d9db2212b688c3121e8c4b...79ab1c0360f248dcf9a2b4d93a6eaf80caa64dba
[d399a]: https://github.com/mirage335-colossus/pumpModem/compare/458c2d247c295d15d2d9db2212b688c3121e8c4b...dae58eaccfd68cbf2366b85fd746b56fde089cd3
[d399b]: https://github.com/mirage335-colossus/pumpModem/compare/dae58eaccfd68cbf2366b85fd746b56fde089cd3...79ab1c0360f248dcf9a2b4d93a6eaf80caa64dba
[diff400]: https://github.com/mirage335-colossus/pumpModem/compare/862997c36415163c34df5456f602e6e05bd94345...e17d2c02b7a7cf17f4b2881a214749a93b35d2f5
[d400a]: https://github.com/mirage335-colossus/pumpModem/compare/862997c36415163c34df5456f602e6e05bd94345...b4e960de1ceeb485ff66d5713694bde5a4de8d6c
[d400b]: https://github.com/mirage335-colossus/pumpModem/compare/b4e960de1ceeb485ff66d5713694bde5a4de8d6c...74711490dace5fb8db964e50ed882d3d2ece5671
[d400c]: https://github.com/mirage335-colossus/pumpModem/compare/74711490dace5fb8db964e50ed882d3d2ece5671...e17d2c02b7a7cf17f4b2881a214749a93b35d2f5
