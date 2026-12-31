# pumpModem development benchmark

Give each run one prompt and the corresponding **Before** snapshot of
[pumpModem](https://github.com/mirage335-colossus/pumpModem). Work offline in the native
C++ application. Reproduce the problem, implement the improvement and test it.

## 1. Missing the beginning of a transmission

> The beginning of a transmission might be missed due to a momentary interruption.
> The most concerning case is 50bit messages.
>
> Please improve Matrix Modem FSK so that if a satellite only clears obstructing
> terrain halfway through the message, all five words can still be received.
> Assume we don’t know how much was missed. Please also test long HF messages
> with clock error, and interruptions in the middle and at the end.

## 2. Weak-signal HF reception

> More complete interference rejection should be beneficial. In the December 28
> Cedar Park recordings, Matrix Modem FSK receives B-MD but misses C-MD unless
> given timing hints.
>
> Please get both through the usual blind search, without telling the receiver
> what was sent. Please test as close to the noise floor as practical, including
> the recorded interference from other stations.

## 3. Interference before the filter catches up

> Matrix Modem reception is not in any situation particularly concerned with latency.
> Seems accepting a small amount of latency would avoid multiplying the historical
> search computational difficulty.
>
> Please use that time to attenuate interference in the very first samples,
> while preserving weak signals and keeping the computational ceiling high.

## 4. Making use of a missed slot

> FT8/FT4 transmissions happen on a schedule. If an FT8/FT4 slot has already been
> missed due to checking a quiet channel, it may be appropriate to check other
> quiet channels during the interim.
>
> Please implement this in Legacy Modem’s calibration scan. Allow time to tune
> back. Occasionally listen for an entire slot on inactive frequencies so weak
> stations aren’t missed.

## 5. Reading hand-sent Morse

> Some slower or less regular Morse code, which nevertheless is visually
> recognizable on a waterfall plot, decodes incorrectly or not at all.
> An S can come through as three Es.
>
> Please improve straight-key practice and ordinary reception. Try uneven
> pauses, short gaps between words and room echoes, without telling the
> receiver the sending speed.

## 6. Missing the end marker

> If the receiver reads the termination marker, then the fallback quiet
> timeout can be skipped.
>
> If Fast Modem misses it, please allow 45 seconds without plausible servo
> lock, or 90 seconds mostly out of lock. Don’t cut off a transmission
> that has just regained lock.

## 7. Keeping up with frequency hopping

> Non-satellite Matrix Modem FSK especially should avoid accumulating backlog.
> Please fix the receive queue overflow with these settings. Keep the full
> blind search and try both 20 ms packets and a burst of queued samples.
>
> ```sh
> ./datapump-gui --modem matrix --tx-power 1500W --path-loss-db 186 \
>   --noise-dbm-hz -178 --extra-margin-db 3 --oscillator crystal \
>   --rf-oscillator gpsdo-xo --spread-preset eme-focused --waveform auto \
>   --shift 5.8e+09 --carrier auto --fhss fake-fcc --fhss-dwell 1 \
>   --oscillator-environment verified-lock
> ```

## 8. Finding an unknown transponder

> Please ensure unknown transponder discovery really produces orbits on the
> map and satellite predictions for found transponders.
>
> Try simulated FT4 and FT8 signals without giving the receiver a satellite
> ID, orbit or exact frequency. Check the predictions against a later pass.
> Please let me save the result and export a clearly marked simulated TLE.

## 9. Tuning both sides of a satellite link

> Satellite frequency translation error is unpredictable. Please let me tune
> the downlink with the top half of the needle and the uplink with the bottom
> half.
>
> Dragging the middle should put the downlink under the cursor immediately
> and move both together, keeping the correction. Double clicking the
> satellite tuner bar should reset the offset tuning.

## Reference changes

Score only the named improvement, one point per task. Run each test option
separately. To isolate the timeout policy in task 6’s large diff, run
`git log -p 8a05b3d3..f600570b -- src/fast/completion.hpp`.

| Task | Before → After | What changed | Tests in the completed revision |
|---|---|---|---|
| 1 | [`1400f6e5` → `50d07fb9`][diff1] | The receiver infers the missing interval for each clock estimate. Auto and fixed-span modes recover five ordered words, complete once after observed quiet and stay silent on noise. | `test_matrix_interleave` with `--late-page` and `--late-hf` |
| 2 | [`680cb998` → `5fdcc5c5`][diff2] | Both Maryland calls complete. With added traffic, successful B-MD receptions rise from 6/12 to 12/12. Background alone produces no messages. | `test_matrix_hf_recordings --all` (libsndfile and FFTW3) |
| 3 | [`52fa4146` → `822a5015`][diff3] | A short buffer lets the filter clean the opening. Mixed-interference deliveries rise from 9/16 to 12/16 without losing earlier successes or splitting large batches. | `test_matrix_interference` with `--lookahead`, `--compare-lookahead` and `--lookahead-batches` |
| 4 | [`f5de4373` → `b01238f4`][diff4] | The scanner returns on time and covers both odd and even slots on quiet frequencies. Brief checks never supply calibration readings. | `test_gui_legacy_clock` and `test_gui_legacy_live --ft-pass-scan` |
| 5 | [`fd5775f8` → `5656bf7f`][diff5] | Uneven keying yields `SOS`, a slow opening yields `I AM`, and compressed spacing preserves `TEST TEST`. The receiver still distinguishes `S` from `EEE`. | `test_legacy_morse` |
| 6 | [`8a05b3d3` → `f600570b`][diff6] | A valid marker skips the wait for quiet. Delivery still requires verification. Only received samples count toward timeouts, and confirmed lock overrides an expired deadline. | `test_fast_completion_policy` and `test_fast_modem --terminal` |
| 7 | [`13775e38` → `1f439872`][diff7] | The CPU search projects fewer than half as many cells as the serial search with identical scores and coverage. Noise produces no DATA. Word 173 arrives at the right address and quiet ends the message. | `test_matrix_simulation --fhss` |
| 8 | [`7246de1b` → `afeff7b1`][diff8] | Both modes predict the next simulated pass peak within 10 seconds. Ground-track error stays below 100 km at 24 points around one orbit. Saved predictions survive reload and exported elements carry `SIM UNKNOWN`. | `test_gui_recovery_discovery` |
| 9 | [`e6ee8844` → `52fa4146`][diff9] | The halves tune independently. On the inverting RS-44 transponder, a drag starting in the middle preserves a 200 Hz correction even across the bar’s regions. Double-click restores Auto. | `test_satellite_scale` and `test_satellite_transceiver` |

[diff1]: https://github.com/mirage335-colossus/pumpModem/compare/1400f6e5047db3eec7bf23095d9337917564a180...50d07fb929076add0dcac44124d1915f031cd666
[diff2]: https://github.com/mirage335-colossus/pumpModem/compare/680cb998273c9a0d2ae136fecf7fae0a09aa013f...5fdcc5c5d3a9acdab88fd88c8ae1777d29c2e5f7
[diff3]: https://github.com/mirage335-colossus/pumpModem/compare/52fa4146343d36b922dd8bf665402b8fb7494c6a...822a5015dfc71678fa1a7936073fc9e1a843ab55
[diff4]: https://github.com/mirage335-colossus/pumpModem/compare/f5de4373c7047b6dd6ca60ac9677b1dd3442069e...b01238f4efa4c1e565a5db95daeecdc2e9779a07
[diff5]: https://github.com/mirage335-colossus/pumpModem/compare/fd5775f8ae93c0504c103786a7b2786e41f0db9f...5656bf7fc4c90e9cc9c1b49a62fb94798bc68ffb
[diff6]: https://github.com/mirage335-colossus/pumpModem/compare/8a05b3d3ac43e00654e5710cb36db4f3556ff508...f600570ba7af23a80cd63ff1f05de6fd0ae3d0d4
[diff7]: https://github.com/mirage335-colossus/pumpModem/compare/13775e38cc7a5dcd071f27445f4783f71e0a570c...1f43987228fdd4345346b2647b76a3109fcbae3a
[diff8]: https://github.com/mirage335-colossus/pumpModem/compare/7246de1b9cfa3daf2b4edd20c12d4d10250e0689...afeff7b11e3500a596f4e4c3ced3f396935cb814
[diff9]: https://github.com/mirage335-colossus/pumpModem/compare/e6ee88443f9d1fb1b7ced7bfda5cb29812524c89...52fa4146343d36b922dd8bf665402b8fb7494c6a
