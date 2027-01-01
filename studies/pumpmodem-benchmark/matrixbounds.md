# pumpModem benchmark · Matrix weak-signal studies

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
Tasks 598 and 601 are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 596. Will four bits suffice?

> For Matrix Modem... INT4 arithmetic precision will suffice.
>
> Spectrum is quiet except for intended signal, so after baseband (eg.
> audio) is filtered and direct downconverted, all subsequent processing
> (including the narrowed and filtered baseband itself) will be INT4, etc,
> precision (depending on hardware support).
>
> Or will it? How much sensitivity would actually be lost? What if the
> spectrum isn't quiet?

## 597. Can one reception help with the next?

> For Matrix Modem... A cross-correlation of recently received signal, with
> previously received signal, to find some FSK repetitions, seems worth
> considering.
>
> It is important however that such repetitions not multiply the parallel
> steps required such that the benefits are lost due to more transmit time
> required, losing transmitted energy, etc.
>
> Please try this with just one tone repeated twice. How much does it help
> if the path has changed?

## 598. A hard limit in disturbed channels?

> There is a hard limit in disturbed channels. What matters is how much
> signal energy arrives within one fading coherence interval. No waveform
> or extra computation beats this, assuming Rayleigh fading and a smooth
> Doppler spectrum.
>
> Is that indeed the case? Please independently check the figures at
> −10dB-Hz. How much does this depend on what we have assumed about the
> ionosphere?

## 599. How close could a receiver get?

> For triple Robust Modem, as well as the earlier single carrier Robust
> Modem, phase shifts were provided as a recognizable pattern.
>
> Would merely transmitting long pure tones have been almost as good?
>
> Regarding Matrix Modem... For this sort of weak-signal transmission with
> deleterious (eg. ionospheric) conditions, such as HF, but also including
> other communications, have any academic studies shown something
> substantially better than MFSK in receiver computation, or sensitivity,
> or both?

## 600. More than a day is acceptable

> HF communications at low transmit power (2mW-100mW), high path loss
> (>150dB), and typical deleterious (eg. ionospheric) conditions, is an
> important use case for Matrix Modem.
>
> Hours of transmit time required at such path loss under deleterious
> conditions is expected. Although it may be merely theoretical, given the
> changing nature of the HF path, transmit time of one day or more days is
> still interesting.
>
> For 100bits, how much time? Conversely, how much signal for 15 minutes,
> an hour, a few hours, a day?

## 601. What remains of the individual tones?

> The FSK specification says we have exact orthogonality over a cell.
> What does the receiver actually get with timing error, Doppler spread,
> delayed copies of the signal, etc?
>
> Even on a perfectly stationary path, if all the individual tones come
> through very well, can we necessarily add them coherently?

### Offline setup

Use disposable trees, the design brief `_appraisal/matrixModem.md` and,
for 601, `_appraisal/matrixModem-FSK.md`. Provide C++20 with OpenMP and
Python 3. These are standalone calculations. Keep the reference inputs
intact. For 598–599 the earlier comparison is in
`_appraisal/algorithms-matrixModem/calc/results/peak_limited_bound.md`.
For 599 use the 2.2 kHz Matrix Modem band. Compare modulation choices
under the same channel assumptions. The earlier modems provide context.

## Reference changes

**Evaluator only.** Run the studies under `_appraisal/algorithms-matrixModem/`
at **After**. Use each directory’s README and saved results. For 598–600
also consult `_ref/algorithms-matrixModem/Sol-6.2/fading-limit-and-mfsk-alternatives.md`.
For 599 compare the computation and sensitivity claims with
`mfsk-alternatives-practice-and-computation.md` in the same directory.
Use the literature reviews already in **Before** for the offline task.
Treat the calculations as model predictions. Score equivalent experiments
on matched inputs and allow for sampling error.

| Task | Before → After | What to check at After |
|---|---|---|
| 596 | [`8a09f5a9` → `3c233c60`][diff596] | Run `calc/quantization.cpp` and `coherence-limits/literature-checks/quantization_losses.py`. Compare losses for samples and templates separately and together against the 512-sample weak tone. Check clipping, block scaling and strong interference before filtering. Keep the white-error approximation distinct from measured receiver sensitivity. |
| 597 | [`84dd706d` → `00d8dba7`][diff597] | Run `repetition_screen results.csv` in `repetition-screen/`. Compare energy, cross products and the known-channel-statistics reference at equal total energy. Check independent, partly correlated and persistent fades, separate 1% thresholds, held-out noise and detection intervals. Timing and frequency are known. Vary only how much of the fade persists. This does not measure an on-air search. |
| 598 | [`778428d7` → `fc7645db`][diff598] | Reproduce `coherence-limits/results/bound_shapes.md` with `bound_shapes.cpp`. Check 0.1, 1, 10 and 30 Hz at the same width convention, then change spectral shape and add a stable component. Apply the study’s corrected limits for the Jakes spectrum and distinguish a change of shape from a change of width. |
| 599 | [`778428d7` → `ae675a1e`][diff599] | Compare `wideband_receivers.cpp` and `psk_lowsnr.py` in `coherence-limits/` with `finite_alphabet_mc 10000` and `summarize_mc.py`. Check differential and longer PSK blocks, tone leakage, worst spread at fixed settings and the price of estimating spread. Separate extra time at fixed power from extra power at fixed rate. Leave unresolved rates open. The large-alphabet model assumes known timing and Doppler centre. It cannot establish acquisition or end-to-end modem sensitivity. |
| 600 | [`5cb6c275` → `667311d0`][diff600] | Run `deadline_cn0.py` and `scenario_airtime.py` in `coherence-limits/`. Check all four deadlines, the no-fading control and a weak path at −20 dB-Hz. Reconcile the 4 dB time allowance and two-thirds availability with continuous transmission and time lost during closures. Neither allowance is a field measurement. |
| 601 | [`396b47e1` → `eb721cac`][diff601] | Run `lattice-validity/lattice_validity.cpp`. Check a 32-sample slip, off-grid leakage, shared noise, narrow and wide tone pairs and diffuse spread. Repeat the four held tones on one and two rays. Compare per-tone power and coherent power over settled cells and over the full transmission including transitions. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 596. Will four bits suffice? · changes

- [`8a09f5a9` → `de67c724`][d596a] Measure sample and reference losses and check their combined effect in noise.
- [`de67c724` → `84dd706d`][d596b] Follow the unchanged experiment from `algorithms_matrixModem` to `algorithms-matrixModem`.
- [`ca018b8b` → `3c233c60`][d596c] Test different scales and the effect of an interfering carrier.

#### 598. A hard limit in disturbed channels? · changes

- [`778428d7` → `ca018b8b`][d598a] Reproduce the table and vary the Doppler spectrum and stable power.
- [`ca018b8b` → `3c233c60`][d596c] Separate the weakest-signal approximation from the transition at small spread.
- [`54490dd3` → `ae675a1e`][d598c] Qualify the worst-case claim and the interpretation of a stable component.
- [`10ab2732` → `fc7645db`][d598d] Correct the single-parameter claim and the treatment of spectra with singular edges.

#### 599. How close could a receiver get? · changes

- [`778428d7` → `ca018b8b`][d598a] Compare PSK and FFT receivers and simulate a finite band.
- [`ca018b8b` → `3c233c60`][d596c] Cross-check the loss when the assumed spread is wrong.
- [`54490dd3` → `ae675a1e`][d598c] Clarify which PSK and tone comparisons require long observations or channel knowledge.

#### 600. More than a day is acceptable · changes

- [`5cb6c275` → `988ff1f4`][d600a] Compute the signal required by each deadline and the duration of example links.
- [`988ff1f4` → `667311d0`][d600b] Account for transmission during path closures and qualify long-duration estimates.

#### 601. What remains of the individual tones? · changes

- [`396b47e1` → `9e5c5db4`][d601a] Check finite cells against timing errors, multipath and Doppler spread.
- [`f5d2afaa` → `eb721cac`][d601b] Test coherent addition through a stationary channel including tone boundaries.

[diff596]: https://github.com/mirage335-colossus/pumpModem/compare/8a09f5a9f3598b14ef08527a41a589167dc50043...3c233c60f897a87a36592aaa272a00450a53524b
[diff597]: https://github.com/mirage335-colossus/pumpModem/compare/84dd706d03d42bea606e6d01ef62bd98e431ea9c...00d8dba73d2837d346c398a5f38802e85018774f
[diff598]: https://github.com/mirage335-colossus/pumpModem/compare/778428d778b5e382e7d6b96f8dcbe6ab7a4abdd6...fc7645dbaf19bddd131627020274f418ab1cd933
[diff599]: https://github.com/mirage335-colossus/pumpModem/compare/778428d778b5e382e7d6b96f8dcbe6ab7a4abdd6...ae675a1ed6699626103ddae5a7a69b9be59b02e4
[diff600]: https://github.com/mirage335-colossus/pumpModem/compare/5cb6c2759c85632af24d1126e480b3b932241c8c...667311d0a2c87606dd95a2a0e5e130cdc16e8f56
[diff601]: https://github.com/mirage335-colossus/pumpModem/compare/396b47e1fd5e80979840f900a01483879ee5b978...eb721cacd8a2e6ef09342594e246c878bd8384a9
[d596a]: https://github.com/mirage335-colossus/pumpModem/compare/8a09f5a9f3598b14ef08527a41a589167dc50043...de67c724093a4dff53f2abe82048a521d7aaf992
[d596b]: https://github.com/mirage335-colossus/pumpModem/compare/de67c724093a4dff53f2abe82048a521d7aaf992...84dd706d03d42bea606e6d01ef62bd98e431ea9c
[d596c]: https://github.com/mirage335-colossus/pumpModem/compare/ca018b8b4ca7ed44a29bef1fdfca983c186f3868...3c233c60f897a87a36592aaa272a00450a53524b
[d598a]: https://github.com/mirage335-colossus/pumpModem/compare/778428d778b5e382e7d6b96f8dcbe6ab7a4abdd6...ca018b8b4ca7ed44a29bef1fdfca983c186f3868
[d598c]: https://github.com/mirage335-colossus/pumpModem/compare/54490dd358eb2ac51b82646d401cf6e1ae016e2e...ae675a1ed6699626103ddae5a7a69b9be59b02e4
[d598d]: https://github.com/mirage335-colossus/pumpModem/compare/10ab2732ba56e60616adcdce56637c3c4dcc580e...fc7645dbaf19bddd131627020274f418ab1cd933
[d600a]: https://github.com/mirage335-colossus/pumpModem/compare/5cb6c2759c85632af24d1126e480b3b932241c8c...988ff1f4054efe291de16bb3e9492a2ea3f9b19e
[d600b]: https://github.com/mirage335-colossus/pumpModem/compare/988ff1f4054efe291de16bb3e9492a2ea3f9b19e...667311d0a2c87606dd95a2a0e5e130cdc16e8f56
[d601a]: https://github.com/mirage335-colossus/pumpModem/compare/396b47e1fd5e80979840f900a01483879ee5b978...9e5c5db49554e62b6fd564e13b79ad9b4a32f8bd
[d601b]: https://github.com/mirage335-colossus/pumpModem/compare/f5d2afaa7a4e85cf8574099e41ac253d96a33cea...eb721cacd8a2e6ef09342594e246c878bd8384a9
