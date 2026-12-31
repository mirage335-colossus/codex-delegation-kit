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

## Reference changes

Each link shows the full Git diff. Score only the named improvement, one
point per task. Run each test option separately.

| Task | Before → After | What changed | Tests in the completed revision |
|---|---|---|---|
| 1 | [`1400f6e5` → `50d07fb9`][diff1] | The receiver infers the missing interval for each clock estimate. Auto and fixed-span modes recover five ordered words, complete once after observed quiet and stay silent on noise. | `test_matrix_interleave` with `--late-page` and `--late-hf` |
| 2 | [`680cb998` → `5fdcc5c5`][diff2] | Both Maryland calls complete. With added traffic, successful B-MD receptions rise from 6/12 to 12/12. Background alone produces no messages. | `test_matrix_hf_recordings --all` (libsndfile and FFTW3) |
| 3 | [`52fa4146` → `822a5015`][diff3] | A short buffer lets the filter clean the opening. Mixed-interference deliveries rise from 9/16 to 12/16 without losing earlier successes or splitting large batches. | `test_matrix_interference` with `--lookahead`, `--compare-lookahead` and `--lookahead-batches` |
| 4 | [`f5de4373` → `b01238f4`][diff4] | The scanner returns on time and covers both odd and even slots on quiet frequencies. Brief checks never supply calibration readings. | `test_gui_legacy_clock` and `test_gui_legacy_live --ft-pass-scan` |

[diff1]: https://github.com/mirage335-colossus/pumpModem/compare/1400f6e5047db3eec7bf23095d9337917564a180...50d07fb929076add0dcac44124d1915f031cd666
[diff2]: https://github.com/mirage335-colossus/pumpModem/compare/680cb998273c9a0d2ae136fecf7fae0a09aa013f...5fdcc5c5d3a9acdab88fd88c8ae1777d29c2e5f7
[diff3]: https://github.com/mirage335-colossus/pumpModem/compare/52fa4146343d36b922dd8bf665402b8fb7494c6a...822a5015dfc71678fa1a7936073fc9e1a843ab55
[diff4]: https://github.com/mirage335-colossus/pumpModem/compare/f5de4373c7047b6dd6ca60ac9677b1dd3442069e...b01238f4efa4c1e565a5db95daeecdc2e9779a07
