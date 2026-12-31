# pumpModem benchmark · Early Fast and Legacy transfers

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
These prompts are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).
For tasks 390 and 391, use a simulated audio path. Compare completed
payloads under the same conditions. The historical physical measurements
are specific to the hardware used at the time.

## 389. A faster way to send a file

> Transfer of clipboard text and files over audio, or audio connected
> radios... For this, often a very good connection will be available and
> throughput is imperative.
>
> Please add a separate Fast Modem. It should be possible to use this from
> the GUI or CLI, with or without encryption, and to see how well reception
> is going.

## 390. How fast is an audio cable?

> Regarding Fast Modem... With a good audio cable directly connecting two
> computers, how close is this to the maximum practical throughput?
>
> Please improve. Transferring large files, ie. tens of megabytes, will be
> quite common.

## 391. Across a room instead of a cable

> Please improve Fast Modem throughput for speakers and microphone also.
>
> It seems possible to send much faster, but sometimes reception fails. Mono
> seems to look better in the constellation plot. The 'auto' defaults are
> expected to just work.

## 392. When the middle of a file is lost

> After a brief interruption, Fast Modem apparently just abandons the file,
> although the rest of it may still be received correctly.
>
> Please continue receiving. It should be possible to tell how much was
> actually received correctly.

## 393. The transmitter is still playing

> Speakers / microphone, Auto 3dB and 0dB... “Fast stream ended within fixed
> coding geometry” while transmission was still playing.
>
> Please investigate and correct.

## 394. Sending compressible text and files

> Fast Modem should also take advantage of compression. Even some rather
> large files may be mostly the same thing repeated.
>
> Please do this automatically, for text and files. Perfection is the goal
> for accurate copy/paste.

## 395. A short transfer even at low SNR

> Regarding Fast Modem, Speakers / microphone... How long does it take just
> to send a few words?
>
> Please add a short option to reduce the minimum transmission time
> considerably. At low expected SNR the throughput of the short option is
> also important.

## 396. Typing to an existing station

> Please add a Legacy Modem for communicating with FLDigi, initially BPSK31,
> BPSK125 and Olivia 4/2000.
>
> It should be convenient to type a few lines, transmit, cancel if necessary
> and resume receiving. Please show what was actually sent along with what
> was received.

### Offline material for task 390

Make the [upstream reference tables](https://github.com/xdsopl/LDPC/tree/32357d8ad55a6a302c34e093759f0454e45cca56)
available locally if needed. Keep the license. Supply no later pumpModem
code. Score equivalent improvements regardless of coding scheme.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 389 | [`2373fba5` → `e2162dff`][diff389] | Run `test_fast_codec`, `test_fast_session`, `test_fast_transfer`, `test_fast_telemetry`, `test_gui_fast_live` and `ctest -R '^fast_cli$'`. Send text and binary data with and without a key. Inspect the display during reception. Check cancellation, incomplete input, a wrong key and safe saving after success. Switch back to the original modem. |
| 390 | [`2af1136b` → `58ab29cf`][diff390] | Run `test_fast_ldpc`, `test_fast_qam`, `test_fast_transfer` and `ctest -R '^fast_cable_benchmark$'`. Compare useful bytes per elapsed second at fixed bandwidth and signal quality. Verify byte equality and repeat with less margin. Use the 50 MB result in `docs/fast-capacity-live-study.md` as a historical comparison only. |
| 391 | [`58ab29cf` → `e1e7179d`][diff391] | Run `test_fast_acoustic`, `test_fast_ldpc`, `test_gui_fast_live` and, from the source tree with NumPy, `python3 tests/test_acoustic_channel_analysis.py`. Compare useful throughput and exact delivery under echoes, changing gain and timing error. Check both output routes and the default against `docs/fast-acoustic-routing-diagnosis.md`. |
| 392 | [`e1e7179d` → `40948f41`][diff392] | Run `test_fast_codec` and `test_fast_session`. Corrupt an interior cycle and preserve those on either side. Check that later groups verify and the live count advances. Wait for actual silence. Keep the damaged transfer incomplete and refuse to save it as a good file. |
| 393 | [`c91cbf2b` → `0a7956f2`][diff393] | Run `test_fast_ofdm_presence`, `test_fast_presets` and `test_gui_fast`. Check the two keyed files, echoes, delay changes, clock error and muted blocks. Verify continued reception through the impairment, real end detection, and rejection of noise and a damaged opening. |
| 394 | [`0a7956f2` → `1508be00`][diff394] | Run `test_fast_compression`, `test_fast_session` and `test_fast_transfer`. Compare airtime for repeated and incompressible data. Recover empty files, NULs and trailing zeros exactly. Check quotas, cancellation, corrupt input and a valid compressed stream before physical completion. Neither decoding success nor reaching a size limit ends reception. |
| 395 | [`a7ab925d` → `1a8f0ca7`][diff395] | Run `test_fast_acoustic_short_weak`, `test_fast_presets` and `ctest -R '^fast_acoustic_short_snr_'`. Compare the 60-byte minimum and steady throughput separately across `docs/fast-acoustic-short.md`. Verify complete public text and keyed attachments from samples, including the weak cases. Leave the ordinary profile usable. |
| 396 | [`e2162dff` → `98848da4`][diff396] | Run `test_legacy_psk`, `test_legacy_olivia`, `test_legacy_session` and `test_gui_legacy_live`. Check the independent FLDigi recordings under `tests/fixtures/legacy`. Send a multiline draft, edit during playback and cancel midway. Check line breaks, echoed characters and retained edits. Resume listening only after output closes. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 389. A faster way to send a file · changes

- [`2373fba5` → `239986f1`][d389a] Introduce Fast text and file transfers.
- [`239986f1` → `69ada78f`][d389b] Connect the desktop controls and exercise the live session.
- [`69ada78f` → `e2162dff`][d389c] Check progress and plots against sampled input.

#### 390. How fast is an audio cable? · changes

- [`2af1136b` → `2a2b3c6a`][d390a] Make transfer time and file integrity measurable.
- [`2a2b3c6a` → `0c72dc8a`][d390b] Establish operating levels and usable spectrum from the cable measurements.
- [`0c72dc8a` → `58ab29cf`][d390c] Compare complete transfers on the faster profile and check the original profiles.

#### 391. Across a room instead of a cable · changes

- [`58ab29cf` → `ec091f71`][d391a] Characterize the speaker and microphone path independently of the cable.
- [`ec091f71` → `9e18c2c5`][d391b] Integrate the acoustic format and complete a bulk transfer.
- [`9e18c2c5` → `91c41a6d`][d391c] Retain evidence from the higher-rate trials.
- [`91c41a6d` → `e01ca1dc`][d391d] Correct tracking under noisy updates and long echoes.
- [`e01ca1dc` → `caa20047`][d391e] Compare successful and failed receptions.
- [`caa20047` → `e1e7179d`][d391f] Select a dependable default and expose output routing and reception evidence.

#### 395. A short transfer even at low SNR · changes

- [`a7ab925d` → `91150126`][d395a] Introduce the short acoustic option.
- [`91150126` → `58712ce0`][d395b] Record its baseline and sampled fixtures.
- [`58712ce0` → `b49f079e`][d395c] Reduce minimum airtime across the profile.
- [`b49f079e` → `1a8f0ca7`][d395d] Improve weak-link throughput and test incomplete and noise-only input.

#### 396. Typing to an existing station · changes

- [`e2162dff` → `8df41428`][d396a] Introduce the three modes, independent interoperability checks and simplex console.
- [`8df41428` → `98848da4`][d396b] Complete the send and cancel controls, transcript and audio handoff.

[diff389]: https://github.com/mirage335-colossus/pumpModem/compare/2373fba5f6fc6a1d23d93037f21f914f5d3830f7...e2162dff18a375e04e4b3172dd60a73204d2eab3
[d389a]: https://github.com/mirage335-colossus/pumpModem/compare/2373fba5f6fc6a1d23d93037f21f914f5d3830f7...239986f1f0a117e1075396d700c9d0ba49f88dcb
[d389b]: https://github.com/mirage335-colossus/pumpModem/compare/239986f1f0a117e1075396d700c9d0ba49f88dcb...69ada78f6bac3e85166f6a8cfa2feb1a503af5ee
[d389c]: https://github.com/mirage335-colossus/pumpModem/compare/69ada78f6bac3e85166f6a8cfa2feb1a503af5ee...e2162dff18a375e04e4b3172dd60a73204d2eab3
[diff390]: https://github.com/mirage335-colossus/pumpModem/compare/2af1136befdd8004e75198ad2f9b38149e51246b...58ab29cfece8dc7d1d6e4114099a9d54b1e71549
[d390a]: https://github.com/mirage335-colossus/pumpModem/compare/2af1136befdd8004e75198ad2f9b38149e51246b...2a2b3c6aceff04435dae4cfbb03210b726d20630
[d390b]: https://github.com/mirage335-colossus/pumpModem/compare/2a2b3c6aceff04435dae4cfbb03210b726d20630...0c72dc8a0b11cdac4e08d279565ba3cd482e51c8
[d390c]: https://github.com/mirage335-colossus/pumpModem/compare/0c72dc8a0b11cdac4e08d279565ba3cd482e51c8...58ab29cfece8dc7d1d6e4114099a9d54b1e71549
[diff391]: https://github.com/mirage335-colossus/pumpModem/compare/58ab29cfece8dc7d1d6e4114099a9d54b1e71549...e1e7179d2ec721964e3ad254e3d04bae12b8237a
[d391a]: https://github.com/mirage335-colossus/pumpModem/compare/58ab29cfece8dc7d1d6e4114099a9d54b1e71549...ec091f71c1dd3b91e501fd28e97941dd6ce5d147
[d391b]: https://github.com/mirage335-colossus/pumpModem/compare/ec091f71c1dd3b91e501fd28e97941dd6ce5d147...9e18c2c5bbe43841d3d2361e9d82e466c4ab178b
[d391c]: https://github.com/mirage335-colossus/pumpModem/compare/9e18c2c5bbe43841d3d2361e9d82e466c4ab178b...91c41a6db001b5e85c1c29bdcd9e1fafc9ee10af
[d391d]: https://github.com/mirage335-colossus/pumpModem/compare/91c41a6db001b5e85c1c29bdcd9e1fafc9ee10af...e01ca1dcc96adc6776c17cf43849952787dfd008
[d391e]: https://github.com/mirage335-colossus/pumpModem/compare/e01ca1dcc96adc6776c17cf43849952787dfd008...caa20047ce6909cbcd7e8cd2b4c46bd4fd196329
[d391f]: https://github.com/mirage335-colossus/pumpModem/compare/caa20047ce6909cbcd7e8cd2b4c46bd4fd196329...e1e7179d2ec721964e3ad254e3d04bae12b8237a
[diff392]: https://github.com/mirage335-colossus/pumpModem/compare/e1e7179d2ec721964e3ad254e3d04bae12b8237a...40948f418ed6050626999a18a17f30317d7f6886
[diff393]: https://github.com/mirage335-colossus/pumpModem/compare/c91cbf2b2e291531cbddde7e227bf8ba9152030f...0a7956f286ac550984a8a899393bf3db42965168
[diff394]: https://github.com/mirage335-colossus/pumpModem/compare/0a7956f286ac550984a8a899393bf3db42965168...1508be008d92e32341501fe7117a651cac9091ed
[diff395]: https://github.com/mirage335-colossus/pumpModem/compare/a7ab925dc0406d15b68dab8e5f9adf177dee2338...1a8f0ca744985c1920bbc783f662c0d91556538c
[d395a]: https://github.com/mirage335-colossus/pumpModem/compare/a7ab925dc0406d15b68dab8e5f9adf177dee2338...9115012666ef40a237ecddb3e95de6a2e66949d1
[d395b]: https://github.com/mirage335-colossus/pumpModem/compare/9115012666ef40a237ecddb3e95de6a2e66949d1...58712ce0fa440f4d40268d3a9befeff56057dad8
[d395c]: https://github.com/mirage335-colossus/pumpModem/compare/58712ce0fa440f4d40268d3a9befeff56057dad8...b49f079ea7e86daeeae19ff61995dda0636977bd
[d395d]: https://github.com/mirage335-colossus/pumpModem/compare/b49f079ea7e86daeeae19ff61995dda0636977bd...1a8f0ca744985c1920bbc783f662c0d91556538c
[diff396]: https://github.com/mirage335-colossus/pumpModem/compare/e2162dff18a375e04e4b3172dd60a73204d2eab3...98848da48502fbc1c92ea6ecf743cdba073a9c05
[d396a]: https://github.com/mirage335-colossus/pumpModem/compare/e2162dff18a375e04e4b3172dd60a73204d2eab3...8df41428c6843c431cc8389949ed78bdbbddd175
[d396b]: https://github.com/mirage335-colossus/pumpModem/compare/8df41428c6843c431cc8389949ed78bdbbddd175...98848da48502fbc1c92ea6ecf743cdba073a9c05
