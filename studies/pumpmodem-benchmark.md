# pumpModem development benchmark

Give each run just one quoted prompt and its **Before** snapshot of
[pumpModem](https://github.com/mirage335-colossus/pumpModem). Include the
[two recordings](#5-hand-sent-morse) for task 5. Ask for an offline fix
and tests in the native C++ application. Keep the [reference changes](#reference-changes)
with the evaluator.

## 1. Missing the beginning of a transmission

> The beginning of a transmission might be missed due to a momentary interruption.
> It would be quite inconvenient to lose an entire message because the satellite
> hadn’t yet risen over some obstructing terrain. What about an HF message
> which took hours to transmit, if the ionosphere wasn’t as reflective at
> the beginning?
>
> The most concerning case is 50bit messages. Please improve Matrix Modem FSK
> so it matters as little as practical which part was obscured, even if we
> don’t know how much we missed.

## 2. Weak-signal HF reception

> Please look into the December 28 Cedar Park HF recordings. Why is Matrix
> Modem FSK apparently able to receive one of the Maryland transmissions
> and not the other?
>
> More complete interference rejection should be beneficial. I’m particularly
> interested in how the receiver copes as close to the noise floor as practical,
> with other stations on the air, etc. Please implement comprehensive improvements.

## 3. Interference at the beginning of a recording

> For a historical search decoder, I’d be concerned about some early
> interference not getting attenuated until the adaptive filtering had
> caught up.
>
> What happens in that situation with Matrix Modem FSK? How much does it
> matter if the signal we’re trying to receive is very weak? Please see
> what can be improved, keeping the computational ceiling high.

## 4. Making use of a missed slot

> FT8/FT4 transmissions happen on a schedule. If an FT8/FT4 slot has already
> been missed due to checking a quiet channel, what does Legacy Modem’s
> calibration scan do in the interim? Could better use be made of that time?
>
> I’d also be concerned about missing weak-signal opportunities to improve
> accuracy, especially from different locations, if we’re too quick to
> conclude a frequency is inactive. Please improve this.

## 5. Reading hand-sent Morse

> Some slower or less regular Morse code, which nevertheless is visually
> recognizable on a waterfall plot, decodes incorrectly or not at all.
> Such as an S decoding as three E characters in straight key practice,
> or the aviation non-directional beacon example.
>
> Even practicing SOS on a loopback cable seems to give it trouble.
> Why should I need to know the sending speed in advance? Please improve
> this for ordinary reception as well as practice.

## 6. When has a transmission ended?

> If the receiver reads the termination marker, why should Fast Modem have
> to wait several more seconds before listing the message in the signal browser?
>
> On the other hand, the marker itself might be missed, and it would be
> unfortunate to give up on a transmission during a momentary interruption.
> How long is it reasonable to wait for servo lock to be reacquired?
> Please qualify the missing terminal fallback timeout. Improve as appropriate.

## 7. Keeping up with frequency hopping

> Non-satellite Matrix Modem FSK especially should avoid accumulating backlog.
> With these settings the receive queue eventually overflows, even when
> there’s nothing to receive. What is taking so much processing time?
> Please see how much this can be improved without giving up sensitivity.
>
> ```sh
> ./datapump-gui --modem matrix --tx-power 1500W --path-loss-db 186 \
>   --noise-dbm-hz -178 --extra-margin-db 3 --oscillator crystal \
>   --rf-oscillator gpsdo-xo --spread-preset eme-focused --waveform auto \
>   --shift 5.8e+09 --carrier auto --fhss fake-fcc --fhss-dwell 1 \
>   --oscillator-environment verified-lock
> ```

## 8. Finding an unknown transponder

> A single user might set up multiple FT4 and FT8 transmitting sites with
> the same callsign, possibly remotely or automatically controlled, etc.
> Would that confuse the receiver as to where the signals originated?
>
> Please ensure previously unknown satellite transponders, etc, can be
> detected. I’d like to see their orbits on the map and save the predictions
> for follow up experiments, including with other software. Please try this
> in simulation. It should be possible to just listen.

## 9. Tuning both sides of a satellite link

> Satellite frequency translation error is unpredictable. The user needs
> graphical, intuitive control of both uplink and downlink separately.
>
> Having found my signal, I’d like to tune around the passband without
> having to figure out the correction all over again. Usually it’s the
> downlink frequency we’ve agreed on. It should also be easy to get back
> to the nominal frequencies.
>
> Please improve this for both Matrix and Legacy Modem. It would be useful
> to be able to practice with the Virtual transceivers, so the first time
> I have to do this isn’t during a short satellite pass.

## Reference changes

**Evaluator only.** Each link in the table compares the starting point with
a completed solution. Use the checks from **After**, running each option
separately. Score one point per task for solving the stated problem. Accept
other approaches with comparable results. The historical settings and
measurements below give you a basis for comparison.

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

### Inputs and development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks 2, 3, 4 and 7 each have a single solution commit.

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
[clips]: https://github.com/mirage335-colossus/pumpModem/tree/0655e57be474c56719330b36702c24ed795a77c6/tests/fixtures/legacy
[queue]: https://github.com/mirage335-colossus/pumpModem/blob/1f43987228fdd4345346b2647b76a3109fcbae3a/docs/matrix-modem.md#matrix-rf-hopping
