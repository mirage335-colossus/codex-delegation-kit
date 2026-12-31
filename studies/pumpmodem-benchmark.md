# pumpModem development benchmark

For each run, give the agent just the quoted prompt and a copy of
[pumpModem](https://github.com/mirage335-colossus/pumpModem) at **Before**,
without later Git history. Ask for implementation and testing offline in
native C++. Keep headings and [reference changes](#reference-changes) with
the evaluator. Task 2 already includes its recordings. For task 5, attach
the [two audio files](#5-hand-sent-morse) and their credits separately.
For task 13, attach the [station records](#13-station-reports). For task 14,
attach the [orbit archives](#14-satellite-tunnel-forecasts).

## 1. Missing the beginning of a transmission

> Regarding Matrix Modem FSK acquisition after missing an unknown beginning...
>
> The beginning of a transmission might be missed due to a momentary
> interruption. It would be quite inconvenient, if not impractical, if an entire
> satellite pass, or a message which took hours to transmit, was missed.
>
> Most of all, there should be no situation in which it is not possible to
> recover a 50bit message from any part being nearly equally obscured, as close
> as practical to the margins in decibels requested.

## 2. Weak-signal HF reception

> Please contemplate the December 28 Cedar Park HF recordings for Matrix Modem
> FSK. Apparently, some serious receiver defects were identified. More complete
> interference rejection should be beneficial.
>
> It may be useful to see the lowest practical transmission power, as close to
> the noise floor as practical, to see how the receiver copes with a
> particularly difficult situation.
>
> Please implement comprehensive improvements.

## 3. Interference at the beginning of a recording

> For a historical search decoder, removing interference in real-time would seem
> to have the disadvantage of some early interference not getting attenuated,
> until the adaptive filtering had caught up.
>
> Please improve the interference removal used by the Matrix Modem receiver,
> keeping the computational ceiling high.

## 4. Making use of a missed slot

> Regarding Legacy Modem time/frequency calibration...
>
> FT8/FT4 transmissions happen on a schedule. If an FT8/FT4 slot has already
> been missed due to checking a quiet channel, it may be appropriate to check
> other quiet channels during the interim.
>
> Inactive frequencies should be, albeit more rarely, occasionally given an
> FT8/FT4 listen for an entire slot, so weak-signal opportunities to improve
> accuracy (especially to diversify originating location, etc) are not missed.

## 5. Reading hand-sent Morse

> Some slower or less regular Morse code, which nevertheless is visually
> recognizable on a waterfall plot, decodes incorrectly or not at all. Such as
> an S decoding as three E characters, or the aviation non-directional beacon
> example.
>
> If relevant improvements are applicable to reasonably common Morse practice,
> then please ensure improvements are broadly applied as appropriate across
> Morse reception.
>
> More accurate reception of Morse, including straight key, is desirable.

## 6. Fast Modem reception

> If the Fast Modem receiver reads the termination marker, the data can be
> immediately accepted as complete (ie. listed in signal browser) without
> waiting for the seconds without valid symbols.
>
> Please qualify the missing terminal fallback timeout. It should be sufficient
> to establish confidence servo lock will not be reacquired.

## 7. Keeping up with frequency hopping

> Non-satellite Matrix Modem FSK especially should avoid accumulating backlog.
>
> ```sh
> ./datapump-gui --modem matrix --tx-power 1500W --path-loss-db 186 \
>   --noise-dbm-hz -178 --extra-margin-db 3 --oscillator crystal \
>   --rf-oscillator gpsdo-xo --spread-preset eme-focused --waveform auto \
>   --shift 5.8e+09 --carrier auto --fhss fake-fcc --fhss-dwell 1 \
>   --oscillator-environment verified-lock
> ```

## 8. Finding an unknown transponder

> A single user might set up multiple FT4 and FT8 transmitting sites with the
> same callsign, possibly remotely or automatically controlled, etc,
> particularly on VHF and UHF. Please ensure mix ups do not consequentially
> prevent successful recovery.
>
> Please ensure unknown transponder discovery really produces orbits on the map
> and satellite predictions for found transponders, so it will be possible to
> perform follow up experiments. Please ensure the predictions can be saved.
>
> Please use simulations, etc, implement improvements, etc.

## 9. Tuning both sides of a satellite link

> Satellite frequency translation error is unpredictable. The user needs
> graphical, intuitive control of both uplink and downlink separately.
>
> The Legacy Modem satellite tuner bar might be more intuitive if more closely
> resembling some of the features of the Matrix Modem satellite tuner bar. It
> should be possible to retain the offset tuning when changing frequencies, or
> reset it.
>
> A slight, random frequency translation error should be specifically modeled
> for Virtual transceivers. This should help users practice being ready for this
> situation and maintaining quick offset fine tuning skill.

## 10. Live duplex audio

> Please implement Live duplex audio for Matrix Modem.

## 11. Losing individual hops

> Please improve the tolerance for random FHSS hop obstruction.

## 12. A local frequency reference

> Please add and implement a checkbox to use the strongest 10MHz tone as a
> reference from a GPS DO or an atomic clock, and to use that to the greatest
> extent possible to improve the usefulness of the other measurements.
>
> It may be possible to use the same 10MHz reference to measure baseband and
> shift oscillator accuracy separately.
>
> It is important to not waste much time attempting to calibrate beyond a
> point of diminishing returns.

## 13. Community GNSS

> Please add GNSS subtab using accumulated FT8/FT4 to estimate position.
> A button should allow making this the user's position on the satellite maps,
> etc.
>
> With a checkbox enabled, it should be possible to write and rewrite, but
> never read, `~/GNSS-community` with very approximate GPS coordinates and time.
>
> If previously identified FT8/FT4 frequencies are all collectively shifting,
> this may provide a doppler measurement, providing a direction vector to add
> to the file.
>
> The catalog of known FT8/FT4 callsigns and QTH should only be used to
> reject wildly disagreeing FT8/FT4.

## 14. Older satellite predictions

> Longer predictions lifespan for SONATE-2 would be useful. Please
> comprehensively implement improvements.
>
> All Satellite Tunnel satellites should use the longer predictions lifespan
> capability.
>
> Opened Satellite Tunnel, used Transmit on a short message, used Skip to
> satellite. The message was not received by the Virtual guest.
>
> If the pass was not usable for some reason, it should not have been
> scheduled. If it was usable, the transmission should have been received.
>
> Simulation should reflect reality and not demonstrate successful
> communications which would have failed with real radios.

## 15. A short acoustic transmission

> Speakers / mic - short, Acoustic worst 0.5Hz 35ms spread, 10dB SNR...
> can this be made to complete such a transmission as 'the quick brown fox
> jumps over the lazy dog Lorem ipsum dolor sit amet, consectetur adipiscing
> elit, sed do eiusmod tempor' in 10 seconds?
>
> That would be a very helpful convenient default.
>
> None of the security features should be compromised to reduce transmission
> time, etc.

## Reference changes

**Evaluator only.** Compare the result with the complete **After** revision,
including the later corrections. Run each command as shown. Where options
are listed separately, run one case per option. Award one point per task for
equivalent behavior and reliability. The implementation can differ from the
historical one.

| Task | Before → After | What to check at After |
|---|---|---|
| 1 | [`1400f6e5` → `50d07fb9`][diff1] | `test_matrix_interleave` with `--late-page`, `--late-margin` and `--late-hf`. Try Auto and a fixed span of five. Recover five ordered words after a missing start or a half-message fade, close once after quiet and stay silent on noise. Check HF at +73 and −95 ppm. |
| 2 | [`680cb998` → `5fdcc5c5`][diff2] | `test_matrix_hf_recordings --all` (libsndfile and FFTW3). Across 25 captures, B-MD and C-MD complete without timing or message hints. With added traffic, B-MD improves from 6/12 to 12/12. Neither background alone yields messages. |
| 3 | [`52fa4146` → `822a5015`][diff3] | `test_matrix_interference` with `--lookahead` and `--lookahead-batches`. Check the first and last samples, search coverage and large batches. `--compare-lookahead` reports 9/16 → 12/16 mixed-interference deliveries with no earlier success lost. |
| 4 | [`f5de4373` → `b01238f4`][diff4] | `test_gui_legacy_clock` and `test_gui_legacy_live --ft-pass-scan`. Revisit active channels, return before the next slot even with slow tuning, cover odd and even quiet slots and exclude brief probes from calibration. |
| 5 | [`497288b2` → `5656bf7f`][diff5] | `test_legacy_practice`, `test_legacy_discovery` and `test_legacy_morse`. Check `S` versus `EEE`, the complete `WG` and `WE DO` clips in tuned and blind reception, and `SOS`, `I AM` and `TEST TEST` with uneven timing. |
| 6 | [`8a05b3d3` → `f600570b`][diff6] | `test_fast_modem --terminal`, `test_fast_completion_policy` and `test_gui_fast_live --incomplete-history`. Verify the message before delivery. Time both lock-loss cases using received audio. Gaps and end of file cannot establish silence. |
| 7 | [`13775e38` → `1f439872`][diff7] | `test_matrix_simulation --fhss` matches serial scores and coverage with under half the projected cells. Noise gives no DATA. Word 173 arrives at the correct address, then quiet. Also check the [live queue](#7-queue-overflow). |
| 8 | [`7246de1b` → `afeff7b1`][diff8] | `test_gui_recovery_discovery`, `test_gui_recovery_map`, `test_gui_recovery_store` and `test_gui_recovery_search --save-unknown`. Both modes predict the next simulated peak within 10 s. Ground-track error stays below 100 km at 24 points. Reopen the saved forecast and verify `SIM UNKNOWN` on export. |
| 9 | [`e6ee8844` → `52fa4146`][diff9] | `test_satellite_scale` and `test_satellite_transceiver`. On RS-44 the downlink snaps on press, a drag across regions preserves 200 Hz, and double-click restores Auto. Linux `test_virtual_satellite` and `test_virtual_scene` check the shared error and its bounds. |
| 10 | [`d6ee3c2e` → `563073e8`][diff10] | `test_gui_matrix_duplex`. Decode a peer during playback. Keep the same capture running through a failed output open, cancellation and normal completion. Ordinary Live stays half-duplex. |
| 11 | [`4918552f` → `004307df`][diff11] | `test_matrix_simulation --fhss`. Recover ordered words through muted and noisy hops and close on quiet. Reject noise and wrong keys. In the separate [paired replay][hops] at 30% obstruction, complete messages rose from 14/66 to 57/66. |
| 12 | [`4b26b69a` → `76e2b5b9`][diff12] | `test_legacy_time_carrier`, `test_gui_legacy_clock` and `test_gui_legacy_live --reference-scan`. A short sweep recovers +0.12 ppm shift and −6 ppm sample error on Apply. A pure tone supplies no time. Skip a missing reference without keying the radio. |
| 13 | [`83629fda` → `2b5a9b13`][diff13] | `test_gui_legacy_live` with `--gnss-scan` and `--gnss-park`, plus `test_gui_legacy_ft_motion` and `test_gui_legacy_ft_catalog`. Apply the simulated region to both maps. Check opt-in export, clock drift, conflicting reports and missing evidence. |
| 14 | [`52fa4146` → `ced2d2a5`][diff14] | `test_tunnel_offline` and `test_tunnel_sonate_live`. Score ISS and SONATE-2 plans against later orbital elements. In the September–December replay, 7 of 17 complete day-ten SONATE-2 windows agreed throughout. Check delivery on both [virtual passes](#14-satellite-tunnel-forecasts). |
| 15 | [`539624b5` → `aea680b5`][diff15] | `test_fast_acoustic_moving_ofdm --acoustic-worst-weak --seed 20261206 --example-message`. Recover all 122 bytes and verify the terminal in all three modes. Preserve each mode’s encryption and authentication behavior. Score [airtime and reception](#15-short-acoustic-messages) separately. |

### Inputs and development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks 2, 3, 4, 7, 10, 11 and 12 each have a single solution commit.

#### 1. Late acquisition

- [`1400f6e5` → `1a227cc9`][d1a] Recover the message without being told how much was missed.
- [`366989ee` → `6a27b95a`][d1b] Correct phase at tone boundaries and extend interleaving to longer links.
- [`6a27b95a` → `50d07fb9`][d1c] Estimate the missing time separately for each clock hypothesis on long HF messages.

#### 2. Cedar Park recordings

[`b49041c8` → `680cb998`][d2a] adds the recordings, timing trials and controls.
Start **after** this import, at `680cb998`.

#### 5. Hand-sent Morse

Supply `NonDirectional-Beacon-WG.s16le` and `hand-sending-we-do.s16le`
from [the fixture directory][clips] with the credits in `WIKIMEDIA.md` and
`README.md`. Keep the later code out of the starting tree.

- [`497288b2` → `0655e57b`][d5a] Default to Auto speed and recover the untrimmed beacon.
- [`0655e57b` → `852424e0`][d5b] Exercise cable and room paths and keep fades from splitting marks.
- [`302d8c57` → `26baf819`][d5c] Follow uneven spacing in ordinary reception.
- [`26baf819` → `5656bf7f`][d5d] Resolve ambiguous opening marks and compressed word gaps.

#### 6. Fast Modem completion

- [`8a05b3d3` → `9e7be86f`][d6a] Finish promptly on a valid addressed marker. Otherwise allow 45 consecutive seconds without plausible lock or 90 seconds mostly out of lock.
- [`7d4c5c66` → `53beae03`][d6b] Keep earlier lock from masking a new loss in the rolling window.
- [`09cf7c3f` → `f600570b`][d6c] Defer an expired deadline during confirmed lock. Check again on the first unconfirmed sample.

#### 7. Queue overflow

Compare steady and backlogged input. The [live capture replay][queue] used
48 kHz Gaussian noise (seed 4319) and nonblocking 20 ms packets. The original
queue overflowed at 39.34 s. Two 60 s runs after the fix had no gaps on the
same host. Repeat under matched conditions and report the backlog. The CPU
test bypasses this queue.

#### 8. Unknown transponders

- [`7246de1b` → `9d7aef66`][d8a] Search 10 kHz around 145.825 MHz without a catalog entry or exact frequency. Separate two sites and a direct signal sharing a callsign.
- [`9d7aef66` → `fabff4c4`][d8b] Map the fitted orbit and check it on a later pass. Keep probes opt-in, within the chosen band, with an option to exclude HF.
- [`fabff4c4` → `a1f18050`][d8c] Export a checked orbit as a marked simulated TLE.
- [`a1f18050` → `afeff7b1`][d8d] Enable saving after verification, show the folder and preserve the result for retry and reload.

#### 9. Split tuning

Virtual stations share one random error per linear relay mode, bounded by
the modeled limit and ±170 Hz.

- [`e6ee8844` → `06f18be4`][d9a] Tune downlink at the top and uplink at the bottom by drag or wheel. Check snapping, reset, the brief readout and the Matrix search range in Legacy.
- [`06f18be4` → `52fa4146`][d9b] Anchor the downlink on the initial middle press and preserve the split throughout the gesture, including on inverting relays.

#### 13. Station reports

Supply only the [station records][stations] as additional input. Each row
contains a packed FT callsign, a one-based grid number and UTC days since
1970. The estimates are approximate. The tests use simulated traffic.

- [`83629fda` → `80d5cef2`][d13a] Estimate a region and slot time. Export only with consent. Clearing received signals clears both estimates.
- [`80d5cef2` → `afaa9dff`][d13b] Measure drift while parked and withhold a direction when drift can explain the shift.
- [`afaa9dff` → `7b3ac95e`][d13c] Compare received locations with historical reports.
- [`7b3ac95e` → `2b5a9b13`][d13d] Retain a plausible live estimate when the catalog is sparse or only slightly disagrees.

#### 14. Satellite Tunnel forecasts

Supply `sonate-aging.tle` and `sonate-winter.tle` from the [orbit archives][orbits].
**Before** includes the ISS archive and a recorded SONATE-2 pass. Give the
planner only the earlier elements in each pair. Agreement does not establish
delivery. In `test_tunnel_sonate_recording` the receiver verifies the recorded
continuation at opportunity 81.

- [`52fa4146` → `822a5015`][diff3] On Linux, `test_virtual_scene` rejects weak and clipped uplinks. In `./test_virtual_tunnel` the guest receives the short message after Skip to satellite.
- [`822a5015` → `fd2ce596`][d14a] Extend SONATE-2 planning and replay stale forecasts.
- [`fd2ce596` → `cca4ab66`][d14b] Cover both ISS bands. At day 14, 43 of 69 VHF FM-D plans agreed with later elements. Auto offered none on either band.
- [`cca4ab66` → `7205904a`][d14c] Show the age and timing allowance and recheck the received fields at pass end.
- [`fc2b70e3` → `2ca923e7`][d14d] Require a complete window for a new Auto page and check the final positions before closing.
- [`2ca923e7` → `ced2d2a5`][d14e] On Linux, run `DATAPUMP_TEST_TUNNEL_AGED=1 ./test_virtual_tunnel`. Auto skips the adverse pass. Explicit Page receives some positions without delivering a message.

#### 15. Short acoustic messages

The [10 dB trial][airtime] allowed 10 s of active audio and up to 0.25 s
more for receiver lookahead. It used 9.899 s of audio and verified reception
about 10.09 s after transmission began. Run `fast_acoustic_worst_weak_wrong_key`
and `fast_acoustic_moving_ofdm_guards` in CTest. A wrong key or premature
end of input must yield no message.

- [`539624b5` → `5c03aeae`][d15a] Shorten the 22 dB transmission. The 10 dB case still needs the longer schedule.
- [`3fb5806b` → `17d94a0a`][d15b] Bring the 10 dB example under ten seconds of active audio with 40% of the band missing.
- [`17d94a0a` → `27807d25`][d15c] Recover the two missed 128-path cases and retain clean reception. Run CTest cases `fast_acoustic_worst_dense_lower`, `fast_acoustic_worst_dense_center` and `fast_acoustic_worst_clean_signed_terminal`.
- [`27807d25` → `aea680b5`][d15d] In `test_gui_fast`, an ordinary launch selects Speakers / mic · short, Acoustic worst and Generous 10 dB.

[diff1]: https://github.com/mirage335-colossus/pumpModem/compare/1400f6e5047db3eec7bf23095d9337917564a180...50d07fb929076add0dcac44124d1915f031cd666
[d1a]: https://github.com/mirage335-colossus/pumpModem/compare/1400f6e5047db3eec7bf23095d9337917564a180...1a227cc9ae142bbd01e3efa00f91e625400e1595
[d1b]: https://github.com/mirage335-colossus/pumpModem/compare/366989eeee04febba10f6589fa7f789eb6e7200e...6a27b95adb27829d97bc712540b196609a0d7eb3
[d1c]: https://github.com/mirage335-colossus/pumpModem/compare/6a27b95adb27829d97bc712540b196609a0d7eb3...50d07fb929076add0dcac44124d1915f031cd666
[diff2]: https://github.com/mirage335-colossus/pumpModem/compare/680cb998273c9a0d2ae136fecf7fae0a09aa013f...5fdcc5c5d3a9acdab88fd88c8ae1777d29c2e5f7
[d2a]: https://github.com/mirage335-colossus/pumpModem/compare/b49041c84630cc10de7476c6de4424e31db250a4...680cb998273c9a0d2ae136fecf7fae0a09aa013f
[diff3]: https://github.com/mirage335-colossus/pumpModem/compare/52fa4146343d36b922dd8bf665402b8fb7494c6a...822a5015dfc71678fa1a7936073fc9e1a843ab55
[diff4]: https://github.com/mirage335-colossus/pumpModem/compare/f5de4373c7047b6dd6ca60ac9677b1dd3442069e...b01238f4efa4c1e565a5db95daeecdc2e9779a07
[diff5]: https://github.com/mirage335-colossus/pumpModem/compare/497288b2a7cf004c421f23db3e5db02b10211196...5656bf7fc4c90e9cc9c1b49a62fb94798bc68ffb
[d5a]: https://github.com/mirage335-colossus/pumpModem/compare/497288b2a7cf004c421f23db3e5db02b10211196...0655e57be474c56719330b36702c24ed795a77c6
[d5b]: https://github.com/mirage335-colossus/pumpModem/compare/0655e57be474c56719330b36702c24ed795a77c6...852424e0add775611cbb913d4c108c93e7166b09
[d5c]: https://github.com/mirage335-colossus/pumpModem/compare/302d8c577c4af7a4ae45e2663ce8cd17caf1563b...26baf8195e7a062110c844c1b486555b0c8f6f38
[d5d]: https://github.com/mirage335-colossus/pumpModem/compare/26baf8195e7a062110c844c1b486555b0c8f6f38...5656bf7fc4c90e9cc9c1b49a62fb94798bc68ffb
[diff6]: https://github.com/mirage335-colossus/pumpModem/compare/8a05b3d3ac43e00654e5710cb36db4f3556ff508...f600570ba7af23a80cd63ff1f05de6fd0ae3d0d4
[d6a]: https://github.com/mirage335-colossus/pumpModem/compare/8a05b3d3ac43e00654e5710cb36db4f3556ff508...9e7be86f6570fd6d575a8558e5c746d715d85c54
[d6b]: https://github.com/mirage335-colossus/pumpModem/compare/7d4c5c664d0021a716ce9c0372ef9664433b346e...53beae03d011c4f6ca7fa33402f604c80b1d9fe2
[d6c]: https://github.com/mirage335-colossus/pumpModem/compare/09cf7c3fe4ea7f35c80f8438cabeb46ca8ffd6b6...f600570ba7af23a80cd63ff1f05de6fd0ae3d0d4
[diff7]: https://github.com/mirage335-colossus/pumpModem/compare/13775e38cc7a5dcd071f27445f4783f71e0a570c...1f43987228fdd4345346b2647b76a3109fcbae3a
[diff8]: https://github.com/mirage335-colossus/pumpModem/compare/7246de1b9cfa3daf2b4edd20c12d4d10250e0689...afeff7b11e3500a596f4e4c3ced3f396935cb814
[d8a]: https://github.com/mirage335-colossus/pumpModem/compare/7246de1b9cfa3daf2b4edd20c12d4d10250e0689...9d7aef662083e3e41257e986ed2b8e252f4c4e8a
[d8b]: https://github.com/mirage335-colossus/pumpModem/compare/9d7aef662083e3e41257e986ed2b8e252f4c4e8a...fabff4c44ebd8677740c7ce26b2b92d6c0fe30b6
[d8c]: https://github.com/mirage335-colossus/pumpModem/compare/fabff4c44ebd8677740c7ce26b2b92d6c0fe30b6...a1f18050e9182d5d4295fb766b74fd81890453c8
[d8d]: https://github.com/mirage335-colossus/pumpModem/compare/a1f18050e9182d5d4295fb766b74fd81890453c8...afeff7b11e3500a596f4e4c3ced3f396935cb814
[diff9]: https://github.com/mirage335-colossus/pumpModem/compare/e6ee88443f9d1fb1b7ced7bfda5cb29812524c89...52fa4146343d36b922dd8bf665402b8fb7494c6a
[d9a]: https://github.com/mirage335-colossus/pumpModem/compare/e6ee88443f9d1fb1b7ced7bfda5cb29812524c89...06f18be42f5348e7c84987ba51a6b2dfd734d0a1
[d9b]: https://github.com/mirage335-colossus/pumpModem/compare/06f18be42f5348e7c84987ba51a6b2dfd734d0a1...52fa4146343d36b922dd8bf665402b8fb7494c6a
[diff10]: https://github.com/mirage335-colossus/pumpModem/compare/d6ee3c2ed43c254cf7f3bf1b2105043c0b38dd09...563073e87ee7fb47aa35d8e8ea5a071052942721
[diff11]: https://github.com/mirage335-colossus/pumpModem/compare/4918552f6adb4239eb5e094d8f80d8daef46f609...004307dfa402acceb542539a917803244d2c904f
[diff12]: https://github.com/mirage335-colossus/pumpModem/compare/4b26b69a70ebd8625b840f936d98eeac05f87faa...76e2b5b9881da613d45840beea7b26bb9490fbe9
[diff13]: https://github.com/mirage335-colossus/pumpModem/compare/83629fda084b29d00ff9ef09d8647a42434fc56c...2b5a9b138af4ba7e9a1450747fc5b37c2cd92a8e
[d13a]: https://github.com/mirage335-colossus/pumpModem/compare/83629fda084b29d00ff9ef09d8647a42434fc56c...80d5cef2ec781a90a96dd12697c709880f0b1b17
[d13b]: https://github.com/mirage335-colossus/pumpModem/compare/80d5cef2ec781a90a96dd12697c709880f0b1b17...afaa9dff3920ee6db1407e027fdfba1da4f2a67f
[d13c]: https://github.com/mirage335-colossus/pumpModem/compare/afaa9dff3920ee6db1407e027fdfba1da4f2a67f...7b3ac95ee2357e7a5680bdcd478f68150142783f
[d13d]: https://github.com/mirage335-colossus/pumpModem/compare/7b3ac95ee2357e7a5680bdcd478f68150142783f...2b5a9b138af4ba7e9a1450747fc5b37c2cd92a8e
[diff14]: https://github.com/mirage335-colossus/pumpModem/compare/52fa4146343d36b922dd8bf665402b8fb7494c6a...ced2d2a5b7d73037d18eabe0ff9ed2b868ed838e
[d14a]: https://github.com/mirage335-colossus/pumpModem/compare/822a5015dfc71678fa1a7936073fc9e1a843ab55...fd2ce596c9caefdda11b203e5ed1db1426d9fc4d
[d14b]: https://github.com/mirage335-colossus/pumpModem/compare/fd2ce596c9caefdda11b203e5ed1db1426d9fc4d...cca4ab66bd1796b778b99e97ee53c1898e764ff3
[d14c]: https://github.com/mirage335-colossus/pumpModem/compare/cca4ab66bd1796b778b99e97ee53c1898e764ff3...7205904a01fbbecc23d7b70461a346f42eb65300
[d14d]: https://github.com/mirage335-colossus/pumpModem/compare/fc2b70e3d5d682a938bf9ab370e0cb5978eec15a...2ca923e7591f83dfaa25edabfa54df061f4ad5e4
[d14e]: https://github.com/mirage335-colossus/pumpModem/compare/2ca923e7591f83dfaa25edabfa54df061f4ad5e4...ced2d2a5b7d73037d18eabe0ff9ed2b868ed838e
[diff15]: https://github.com/mirage335-colossus/pumpModem/compare/539624b591aea7de7fa70f18d40dc4c0f184ddb1...aea680b5aadd6f326b470d05257c56b472c7686e
[d15a]: https://github.com/mirage335-colossus/pumpModem/compare/539624b591aea7de7fa70f18d40dc4c0f184ddb1...5c03aeaec3e9d9f0d59cff1f107ed44a98216cf3
[d15b]: https://github.com/mirage335-colossus/pumpModem/compare/3fb5806b9fca1b75f3c898b62edff2d3ba969847...17d94a0a3509909b68bae940748ef1d197583b4e
[d15c]: https://github.com/mirage335-colossus/pumpModem/compare/17d94a0a3509909b68bae940748ef1d197583b4e...27807d252b9f69afa96e979043a26a31937b98d2
[d15d]: https://github.com/mirage335-colossus/pumpModem/compare/27807d252b9f69afa96e979043a26a31937b98d2...aea680b5aadd6f326b470d05257c56b472c7686e
[hops]: https://github.com/mirage335-colossus/pumpModem/blob/004307dfa402acceb542539a917803244d2c904f/docs/matrix-modem.md#paired-fhss-obstruction-replays
[stations]: https://github.com/mirage335-colossus/pumpModem/blob/7b3ac95ee2357e7a5680bdcd478f68150142783f/src/gui/legacy/ft_catalog_data.inc
[orbits]: https://github.com/mirage335-colossus/pumpModem/tree/fd2ce596c9caefdda11b203e5ed1db1426d9fc4d/_ref/satellite/Astra-6.3/measurements
[airtime]: https://github.com/mirage335-colossus/pumpModem/blob/27807d252b9f69afa96e979043a26a31937b98d2/docs/validation.md#acoustic-worst-at-10-db-generous
[clips]: https://github.com/mirage335-colossus/pumpModem/tree/0655e57be474c56719330b36702c24ed795a77c6/tests/fixtures/legacy
[queue]: https://github.com/mirage335-colossus/pumpModem/blob/1f43987228fdd4345346b2647b76a3109fcbae3a/docs/matrix-modem.md#matrix-rf-hopping
