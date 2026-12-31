# pumpModem benchmark · Matrix reception and interference

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 328. Seeing what Matrix transmits and receives

> Regarding Matrix Modem FSK, `_appraisal/matrixModem-FSK.md`...
>
> Please implement the ten bit case in the C/C++ GUI, with simulation.
>
> The waterfall plot for Matrix Modem should show actual conclusions. During
> transmission the operator will see what a receiver should expect and
> during reception tones close to the noise floor would be visible and
> coherent detection, search keeping up, etc, can be diagnosed.
>
> The full amplitude TX view should still show the noise floor. The spots
> may appear very, very bright, but the waterfall amplitude scale should
> generally stay at noise floor scale.

## 329. Watching the beginning of a replay

> Regarding Matrix Modem...
>
> Simulation seems abrupt on the visualization plots, etc. Maybe two
> instants. A smooth replay, would more intuitively indicate the simulation
> is not just stuck, would seem more real, and would be helpful.
>
> Default Replay speed should be 3s, not 1x. The 3s and 30s options should
> playback the entire simulation in that amount of time.
>
> Clear received should also empty the visual plots, DSP Workspace backlog,
> etc.

## 330. Starting the live receiver with useful history

> Regarding Matrix Modem...
>
> Start receiving, doesn't show much diagnostic information for a while, and
> then updates infrequently. 'Waiting for Matrix receiver observations'.
>
> Scrolling the waterfall continuously, and filling in, as processing
> catches up, may be more appropriate. A scrollback buffer may also be
> helpful.
>
> It is not apparently shown intuitively on the console tab what frequency
> range the waterfall and IQ trace are receiving from.
>
> A Start receiving button should be unnecessary. Matrix Modem should be
> receiving Live audio by default.

## 331. A disciplined oscillator on Auto

> GPSDO is not showing the sensitivity benefit that maybe it should. Some of
> the changes which may have reduced sensitivity for other oscillators,
> should not so much affect GPSDO, if the GPSDO remains GPS locked most of
> the time.
>
> Intuitively, it seems reasonable to expect that if a GPSDO capable of
> maintaining a current verified lock is used, then Auto should assume this
> will have been established at the receiver and transmitter before
> communications begin, with the remaining alternative possibility being
> interruption.

## 332. An overwhelming carrier

> Live satellite testing has had to use additional filtering without which
> the standard Matrix Modem FSK decoder apparently cannot receive with good
> sensitivity.
>
> Such interference was easily distinguishable as irrelevant. Bright high
> amplitude, possibly a steady carrier, definitely not at the expected FSK
> rate/spacing, etc.
>
> That may have something to do with overwhelming lower precision
> arithmetic, or other issues. Lower precision arithmetic compatibility is
> generally good, so the solution should not be to throw that out.
>
> Please improve.

## 333. Reject more kinds of HF interference

> Regarding Matrix Modem FSK...
>
> More complete interference rejection should be beneficial.
>
> As examples, atmospheric strong whistles sweeping across the passband, AM
> radio harmonics from rusty bolts, dense switching power supply harmonics,
> lightning, atmospheric crashes, impulsive noise, and ignition noise, and
> other interference, are also significant concerns.
>
> The beginning of a transmission might be missed due to a momentary
> interruption. For a historical search decoder, removing interference in
> real-time would seem to have the disadvantage of some early interference
> not getting attenuated, until the adaptive filtering had caught up.
>
> Please implement comprehensive improvements.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 328 | [`8c73d449` → `fe557e21`][diff328] | Run `ctest -R '^(gui_matrix\|matrix_simulation\|matrix_wire_vectors)$'`. Follow word 173 in the flat simulation through observed IQ, detector rows, processing counts, DATA and quiet completion. Compare the emitted preview and its noise reference with the actual receiver history. The preview must leave that history intact. |
| 329 | [`5493eeda` → `356b48a2`][diff329] | Run `ctest -R '^gui_matrix$'`. Use the Console default and watch the scope change before the first word. Compare the two fixed-duration options with real-time playback. Repeat a replay and clear it in progress. Check for stale decisions and traces. |
| 330 | [`aa6bcc47` → `bb58e7e3`][diff330] | Run `ctest -R '^gui_matrix$'` with stub audio. Select Matrix on a fresh start. Check the capture request and band caption, then follow IQ and new rows while scrolled back. Check the return to live reception and history limits. |
| 331 | [`84cc92cd` → `f7b45b39`][diff331] | Run `test_matrix_simulation --oscillator-planning`. Compare Auto with verified lock for GPSDO XO, TCXO and OCXO. Check both shared and independent audio and radio references. Explicit Indoor HVAC should still allow for greater drift. |
| 332 | [`9ac8d684` → `fb633d10`][diff332] | Run `test_matrix_interference` and `test_matrix_interference --extended`. Compare paired runs with and without the opening twelfth. Check exact DATA and completion for carriers through +40 dB and mixtures through +10 dB. Record stronger mixtures separately. Check clean, absent-signal and satellite routing controls. |
| 333 | [`fb633d10` → `822a5015`][diff333] | Run `test_matrix_interference --families`, `test_matrix_interference --compound`, `test_matrix_interference --long-continuous` and `test_matrix_interference --compare-lookahead`. Compare individual results against After, including losses. Check all five words and quiet completion in the blocked-opening case, then compare the 16 mixed trials for early interference. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 333. Reject more kinds of HF interference · changes

- [`fb633d10` → `8691e38a`][d333a] Add repeatable trials with sweeping tones, harmonics and impulsive interference.
- [`179a41a3` → `b49041c8`][d333b] Handle mixtures, long observations and moving interference, including the sub-9 kHz case.
- [`680cb998` → `5fdcc5c5`][d333c] Recover long messages through continuous mixed interference even with an obscured opening. [Task 2](../pumpmodem-benchmark.md#2-weak-signal-hf-reception) covers the associated field recordings.
- [`52fa4146` → `822a5015`][d333d] Improve rejection at the beginning of the stream. [Task 3](../pumpmodem-benchmark.md#3-interference-at-the-beginning-of-a-recording) isolates the timing of suppression.

[diff328]: https://github.com/mirage335-colossus/pumpModem/compare/8c73d4495e7d588018fda8411a8ccd3aec53a33f...fe557e21a09c1ce5d0b263c2b46a4c945ca3283a
[diff329]: https://github.com/mirage335-colossus/pumpModem/compare/5493eeda3f1fbbc8c8c7be22159eb49bb5117d0e...356b48a27a4dd980c75b8a0ff53774a04711ab67
[diff330]: https://github.com/mirage335-colossus/pumpModem/compare/aa6bcc479463a9e95483cce02afe81b4cc60d8fc...bb58e7e39b2a722f4d4df5f947ffb87cfae13357
[diff331]: https://github.com/mirage335-colossus/pumpModem/compare/84cc92cd19e98807426fad820c93879ade71807c...f7b45b39f48dcbafe1172990686b14af7c027e0b
[diff332]: https://github.com/mirage335-colossus/pumpModem/compare/9ac8d68470c4b52e4012fb08eafaadc001c054fd...fb633d1022ae8cbd74814a1fc484669dfb3c8ed1
[diff333]: https://github.com/mirage335-colossus/pumpModem/compare/fb633d1022ae8cbd74814a1fc484669dfb3c8ed1...822a5015dfc71678fa1a7936073fc9e1a843ab55
[d333a]: https://github.com/mirage335-colossus/pumpModem/compare/fb633d1022ae8cbd74814a1fc484669dfb3c8ed1...8691e38a974dfdc2d968aca917861aad4cf1c83b
[d333b]: https://github.com/mirage335-colossus/pumpModem/compare/179a41a3b1bc1e12e7f3415607503c4ff3600eb3...b49041c84630cc10de7476c6de4424e31db250a4
[d333c]: https://github.com/mirage335-colossus/pumpModem/compare/680cb998273c9a0d2ae136fecf7fae0a09aa013f...5fdcc5c5d3a9acdab88fd88c8ae1777d29c2e5f7
[d333d]: https://github.com/mirage335-colossus/pumpModem/compare/52fa4146343d36b922dd8bf665402b8fb7494c6a...822a5015dfc71678fa1a7936073fc9e1a843ab55
