# Scientific findings retained from tasks 597 and 598

This supplement makes the numerical findings in [the scientific-inquiry comparison](evidence.md#597-and-598--scientific-inquiry) portable without requiring the local scratch trees. It documents the calculations performed on 1 January 2027. The [benchmark](../pumpmodem-benchmark/matrixbounds.md#reference-changes) defines the historical evaluator criteria. The [597 brief](exercise-597.md) and [598 brief](exercise-598.md) define what these authors actually received.

The retained masked submissions are `M = blue = Sol-6.1` and `N = red = Astra-6.3` for 597, and `L = tide = Sol-6.1` and `K = dune = Astra-6.3` for 598. Artifact locators below are relative to the local ignored directory `.research-artifacts/match-20270101/masked/`. These paths identify the original evidence and are absent from a clone. The [output fingerprints](science-outputs.csv) identify all 19 compared files. No raw transcript, downloaded literature or generated executable is needed to read this account.

## 597 — Two occurrences of one tone

### Experiment and decision rules

Both authors interpreted the main experiment as two occurrences total. A pair occupies two 160 ms slots and conveys one of 16 equally likely labels. Timing, carrier grid, repeat location and noise power are known. The ideal bank has orthogonal tone coordinates, independent unit-variance circular complex Gaussian noise, and unit mean-square Rayleigh gains. Total nominal transmitted energy divided by noise density is denoted by `gamma`. Each occurrence receives half that energy before fading. A successful trial must identify the true label and exceed its detector's threshold. Thresholds control the probability of any noise-only detection across all 16 labels at approximately 1%. The historical reference instead tests a single known candidate. Agreement on this useful 16-label extension does not reproduce that exact reference experiment or establish its benchmark credit.

For unit-noise projections `z1` and `z2`, the compared scores are energy addition `P = |z1|² + |z2|²`, coherent addition `|z1+z2|²/2`, magnitude product `|z1||z2|`, and signed product `X = Re(z2 conj(z1))`. The original first-slot score uses half the pair's energy and airtime. Noise calibration is separate for each score. A full pair and a single short tone can have equal total energy only if the short tone uses twice the power.

M used 60,000 trials at each integer dB from −2 through 24, eight channel cases and common observations for the five scores. The 12,960,000 signal-present trials are curve samples, not independent author attempts. M set thresholds on 200,000 noise pairs and checked them on a disjoint holdout of 200,000 more. Linear interpolation between 1 dB points produced the following 90% crossings from `M/summary.csv`.

| Channel over the pair | Energy addition | Magnitude product | Coherent addition | First slot at half energy |
|---|---:|---:|---:|---:|
| Constant unit gain and phase | 11.68 | 11.64 | 10.98 | 14.01 |
| Unit gain, 90° phase jump | 11.70 | 11.66 | 13.99 | 14.01 |
| Unit gain, 180° phase jump | 11.70 | 11.65 | Not reached | 14.01 |
| Same Rayleigh draw, rho = 1 | 19.14 | 19.12 | 18.44 | 21.40 |
| Correlated Rayleigh draws, rho = 0.9 | 17.73 | 18.60 | 18.58 | 21.49 |
| Correlated Rayleigh draws, rho = 0.5 | 15.91 | 17.35 | 19.67 | 21.44 |
| Independent Rayleigh draws | 15.45 | 16.98 | 21.43 | 21.45 |
| Second occurrence completely lost | 14.70 | Not reached | 17.01 | 13.99 |

All entries are total `E/N0` in dB. “Not reached” means below 90% throughout this sampled range. The last row has constant first-slot gain and zero second-slot gain, with no reallocation of its transmitted energy. The small 0.04 dB apparent product advantage in the unit-gain case is not an established practical gain. The signed product did not reach 90% after 90° or 180° jumps, at rho = 0.5, or with independent fades. These failures differ from a magnitude product's phase invariance.

Subtracting 3.0103 dB from the half-energy column provides an equal-total-energy short-tone comparison. For independent fades this gives about 18.44 dB versus 15.45 dB for energy addition, a 2.99 dB diversity advantage at 90% success. A constant unit-gain short tone instead needs about 11.00 dB, essentially the coherent pair's 10.98 dB. Energy addition then loses about 0.7 dB. Repetition is therefore not an energy improvement merely because it outperforms the original half-energy observation.

N independently integrated the ideal distributions in `N/pair.py`. Its `N/exact.csv` gives the following 50% / 90% crossings, again in total `E/N0` dB.

| Channel | Equal-energy short tone | Full coherent pair | Signed product | Energy addition | Known-covariance score |
|---|---:|---:|---:|---:|---:|
| Same Rayleigh draw | 9.85 / 18.39 | 9.85 / 18.39 | 10.01 / 18.57 | 10.63 / 19.14 | 9.85 / 18.39 |
| Independent draws | 9.85 / 18.39 | 12.86 / 21.40 | Unreachable / unreachable | 9.83 / 15.40 | 9.83 / 15.40 |
| Correlation 0.5 | 9.85 / 18.39 | 11.09 / 19.64 | 13.48 / unreachable | 10.04 / 15.88 | 9.97 / 15.87 |
| Gaussian Doppler width 1.5 Hz | 10.04 / 18.59 | 10.57 / 19.12 | 11.52 / unreachable | 10.53 / 17.01 | 10.26 / 16.97 |
| Gaussian Doppler width 10 Hz | 13.62 / 22.17 | 16.24 / 24.78 | 25.10 / unreachable | 13.61 / 19.19 | 13.61 / 19.19 |

The independent-fade advantage is 2.99 dB at 90% but only 0.01 dB at 50%. The two authors' approximately 0.05 dB differences do not rank them. M's finite trials, interpolation and sampled thresholds differ from N's numerical integration.

For real projected gain correlation rho and per-occurrence projected SNR `s`, the sum and difference projections have independent exponential energies with means `v± = 1+s(1±rho)`. A known-covariance likelihood weights them by `w± = 1−1/v±`. In terms of the original scores this is `(w+ + w−)P/2 + (w+ − w−)X`. It reduces to energy addition for independent gains and coherent addition for a preserved phase relation. A complex known correlation first requires phase compensation. M described this intermediate comparison without executing it. N executed it. A positive-threshold signed-product detector has high-SNR success bounded by `(1+rho)/2` for nonnegative rho, explaining its unreachable targets. An observed pair does not itself provide the assumed covariance.

M's null holdout counted 2,063, 2,047, 2,085, 2,061 and 1,919 false alarms out of 200,000 for energy, coherent, magnitude, signed and first-slot scores. The corresponding rates are 1.0315%, 1.0235%, 1.0425%, 1.0305% and 0.9595%. Calibration plus holdout gives approximately 0.0315 percentage point standard deviation near a 1% null. At a fixed threshold a 60,000-trial probability near 90% has approximately 0.24 percentage point 95% binomial half-width. Neither that approximation nor the interpolation supplies a confidence interval for an energy crossing. Exact noise thresholds in `M/exact_controls.json` are 7.37305200557 for an exponential score and 9.74774827546 for a two-energy score, under the respective normalizations. N's 80-versus-640-panel integration comparison changed 10 dB probabilities by at most 1.36 × 10⁻⁸. This is a numerical check, not channel-model uncertainty.

### Continuous fading, quantization and raw correlation

The independent-block model holds each gain constant within 160 ms. Strong physical decorrelation may also destroy that within-slot coherence. For a Gaussian Doppler PSD of full width `D = 2 sigma`, `R(u) = exp(−pi² D² u²/2)`. Let `eta(T)` be the average of `R(t−u)` over a square aperture of side T. The adjacent projection correlation is `2 eta(2T)/eta(T)−1`. The point-gain correlation `R(T)` describes a different measurement. M integrated these apertures in `M/coherence.csv`.

| D, Hz | Captured coherent power, T = 160 ms | Adjacent projection correlation |
|---:|---:|---:|
| 0.1 | 0.999790 | 0.998738 |
| 0.5 | 0.994769 | 0.969231 |
| 1 | 0.979465 | 0.885886 |
| 1.5 | 0.955188 | 0.771760 |
| 10 | 0.419522 | 0.094341 |
| 30 | 0.157432 | 0.027930 |

At 10 and 30 Hz this costs about 3.77 and 8.03 dB of coherent collection. The favorable independent-block diversity curve is not a 10 Hz HF sensitivity prediction.

N also simulated continuous sampled fading in `N/samples.cpp` and retained counts in `N/samples.csv`. It used 1,000 complex samples/s, 16 frequencies `(2m−15)/0.16 Hz`, m = 0…15, and total nominal pair `E/N0 = 10 dB`. Each real sample component was rounded after scaling by 3, each template component after scaling by 7, with symmetric clipping to ±7. Integer dot products and wider scores were used. These conventions do not constitute a qualified INT4 modem. Noise calibration used 100,000 pairs, followed by 30,000 fresh trials per scenario. All columns below are percent correct label and detection. “First” uses half the energy and time. “Four looks” combines four 80 ms energy observations.

| Path | First | Coherent pair | Signed product | Magnitude product | Two energies | Four looks |
|---|---:|---:|---:|---:|---:|---:|
| Same Rayleigh draw | 28.9 | 50.5 | 49.2 | 44.9 | 44.4 | 37.6 |
| Independent second draw | 28.5 | 28.6 | 16.1 | 42.4 | 50.9 | 41.8 |
| Same draw, +90° | 28.1 | 28.7 | 6.5 | 44.6 | 44.2 | 37.3 |
| Same draw, +180° | 28.6 | 0.04 | 0.007 | 44.8 | 44.5 | 37.4 |
| Second occurrence 10 dB weaker | 28.8 | 24.5 | 17.5 | 15.8 | 25.5 | 19.6 |
| D = 0.5 Hz, delay = 1 ms | 28.1 | 49.2 | 47.3 | 43.8 | 43.9 | 37.4 |
| D = 1.5 Hz, delay = 2 ms | 26.8 | 44.9 | 39.7 | 41.0 | 44.2 | 37.9 |
| D = 10 Hz, delay = 3 ms | 9.3 | 10.3 | 6.8 | 13.5 | 17.2 | 24.6 |
| D = 30 Hz, delay = 7 ms | 1.5 | 1.6 | 1.2 | 2.0 | 2.5 | 4.3 |

**Correction to the submitted summary.** N's original report gave 36.9% for four looks with a +90° phase jump. The `quadrature,split` row of the reproduced `N/samples.csv` ([file fingerprint](science-outputs.csv)) records 11,195 correct labels in 30,000 trials, or 37.3167%. The table uses 37.3%. The detector ordering in that row and the model recommendation are unchanged.

The last four rows use two equal-power independent Gaussian taps. Pivoted Cholesky represents their covariance over the complete 320-sample pair, stopping below residual diagonal 10⁻¹⁰. The delayed tap starts after silence, the end tail is discarded and adjacent data are absent. The weaker-second-slot row reduces actual expected received energy to 5.5 linear from the nominal 10 at unchanged transmit power. This control measures the effect of a loss at fixed transmitted energy.

Held-out noise acceptance ranged from 0.917% to 1.057%. Conditional 95% binomial half-width is at most 0.57 percentage point per 30,000-trial probability. Saved paired standard errors exclude threshold uncertainty. The calibration contributes roughly 0.03 percentage point standard error near a 1% null. At 30 Hz, two-energy scoring accepted 1,867 of 30,000 trials but correctly labeled only 752. The wrong-bin leakage is absent from the ideal independent-coordinate model.

For raw lag correlation over K noisy samples per occurrence, M derived conditional variance `K + (gamma/2)(|h1|²+|h2|²)`. The K term is a noise-times-noise penalty. Its separate `M/raw.cpp` control uses one known tone, K = 32, 100,000 noise calibration trials and 100,000 signal trials per 2 dB point. It therefore lacks the 16-label decision penalty. At 90% detection, magnitude correlation before projection needs approximately 15.83 dB total `E/N0`, versus 10.23 dB after tone projection or energy addition. The approximately 5.6 dB difference persists through constant 0°, 90° and 180° phase jumps. These thresholds must not be merged with the 16-label tables. N's sampled raw signed and magnitude correlations likewise report activity only, without a label, and remained weak in these tests.

### Detecting a repeat requires a different null

Noise-only calibration asks whether a signal exists. N's separate `N/joint.cpp` asks whether two signal-bearing slots use the same label rather than two distinct uniformly chosen labels. Its matched score compares the sum of likelihoods over the 16 diagonal hypotheses with the sum over the 240 off-diagonal hypotheses. For independent gains the likelihood factors into two label arrays, so a dot product of their normalized posteriors suffices. The energy score lacks this competing-label denominator.

At 10 dB total pair energy and independent gains, 50,000 trials were used for each calibration or test population. Entries from `N/joint.csv` are percentages.

| Score | Distinct pairs accepted at noise cut | Distinct pairs accepted after recalibration | Correct repeats after recalibration |
|---|---:|---:|---:|
| Signed product | 7.25 | 1.18 | 7.75 |
| Magnitude product | 14.81 | 1.05 | 16.22 |
| Energy addition | 42.53 | 1.13 | 3.07 |
| Mixture likelihood ratio | 2.47 | 1.04 | 25.17 |

The conditional binomial half-width is at most 0.44 percentage point per probability. Threshold calibration contributes approximately 0.045 percentage point null standard error. For the mixture, the archived counts implied by the saved proportions are 518 distinct accepts, 12,629 repeat accepts and 12,587 correctly labeled repeats out of their respective 50,000 trials. With independent uniform data only 1/16 of adjacent pairs repeat. Those rates imply about 62% true repeats among accepted signal-bearing pairs, before adding noise-only windows. Guaranteed repeated slots change this prior and consume airtime. With the same gain in both slots, the mixture correctly identified 47.88% of repeats at 0.99% distinct acceptance. At 0 dB-Hz with independent gains, it accepted only 1.05% of repeats, correctly labeled 0.152%, and accepted 0.96% of distinct pairs. A single weak pair then provides little evidence of repetition.

### Airtime, information and processing cost

At fixed transmit power, two 160 ms occurrences double energy per label and reduce uncoded rate from 25 to 12.5 bit/s. Three occurrences reduce it to 8.33 bit/s. Repeating a fraction f of original labels once multiplies occupied time and energy by `1+f`. The independent-fade 90% result saves approximately 6 dB of required power when double time is allowed, with 3.01 dB coming from the extra duration and 2.99 dB from diversity. Equal-energy and equal-power claims therefore answer different questions.

N's `N/rate.cpp` additionally estimated ideal symbol-wise mutual information per occupied second using 100,000 trials, common random numbers and exact block covariance eigenvalues. All alternatives in a row use the same `C/N0` and label count. A pair or triple repeats one label. A split retains one 160 ms label but uses two 80 ms receiver apertures. Values from `N/rate.csv` are bit/s.

| C/N0, dB-Hz | Channel | One occurrence | Pair | Triple | One split occurrence |
|---:|---|---:|---:|---:|---:|
| 0 | Independent draws at slot boundaries | 0.0970 | 0.0969 | 0.0966 | 0.0970 |
| 0 | Same gain within the block | 0.0970 | 0.1755 | 0.2392 | 0.0970 |
| 0 | Gaussian D = 1.5 Hz | 0.0895 | 0.1328 | 0.1504 | 0.0896 |
| 0 | Gaussian D = 10 Hz | 0.0182 | 0.0183 | 0.0184 | 0.0255 |
| 15 | Independent draws at slot boundaries | 12.30 | 9.29 | 7.26 | 12.30 |
| 15 | Same gain within the block | 12.35 | 8.55 | 6.42 | 12.35 |
| 15 | Gaussian D = 10 Hz | 6.00 | 5.31 | 4.72 | 8.67 |

These information rates assume ideal coding, interleaving and a matched model. Hard-decision throughput was outside the test. The independent-gain pair-minus-single difference at 0 dB-Hz is −0.000116 ± 0.000223 bit/s, one standard error, and is unresolved. At 15 dB-Hz it is −3.011 ± 0.023 bit/s. In the low-SNR expansion the pair/single rate ratio tends to `1+rho²`. This compares a longer coherent observation with a detector that forgets phase at every original boundary.

A stronger control retains cross-slot coherence while transmitting two free labels. With one flat gain across frequencies, known inter-label phase law, rho = 1 and 0 dB-Hz, joint decoding gives 0.18340 versus 0.17645 bit/s for repetition, a difference of 0.006946 ± 0.000726 bit/s. With independent gains and per-slot SNR 5, it gives 12.25697 versus 9.25680 bit/s. Thus improvement over a memoryless detector does not establish that forced repetition is fundamentally preferable. The general joint score examines 256 hypotheses versus 16 repeated pairs. With independent gains it factors into two ordinary label vectors.

For a known lag, retaining one previous projection or energy per label adds O(M) state and scalar combinations, without a second current matched-filter bank. A raw lag product is O(K) but does not identify the tone. Unknown lag, offset and frequency searches enlarge both computation and false-alarm multiplicity. Neither author measured GPU performance. N's ideal 10 Hz control splits one 160 ms observation into two 80 ms looks and lowers the 90% energy requirement from 22.17 to 17.15 dB, with no added transmission. The ideal control uses a 12.5 Hz grid. A fixed 6.25 Hz bank loses 80 ms orthogonality, and the sampled experiment already shows that leakage matters.

## 598 — Conditional fading ceilings

### Normalization and reproduced Gaussian table

Both authors used complex white Gaussian noise, a unit-mean-power zero-mean proper jointly Gaussian stationary fading process, no supplied channel realization at either terminal and a normalized two-sided Doppler PSD `S(f)` with `integral S(f) df = 1`. The scalar model is frequency flat. Let `p` be average unfaded-equivalent received power divided by `N0`, and `q` its input-envelope peak counterpart, both in s⁻¹. At −10 dB-Hz, `p = 0.1 s⁻¹`. The reproduced table additionally sets `q = p`. A transmitter's broad operating-power range does not itself establish this peak/mean contract.

The employed upper bound in bit/s is

`U(p,q) = (p/q) integral [q S(f) − ln(1+q S(f))] df / ln(2)`.

The source attribution is [Sethuraman and Hajek, Proposition 3.3](https://hajek.ece.illinois.edu/Papers/SethuramanHajek05.pdf#page=4), through the offline project review. Neither author newly inspected the full primary paper. A capacity-per-unit-energy converse bounds the finite-average-power rate after multiplication by average power. This does not establish equality at finite power, in a 2.2 kHz bank or for arbitrary frequency-selective scattering. Restricting the bandwidth cannot invalidate an upper bound obtained by permitting more bandwidth. Pilots paid for within the same signal budget do not supply free channel knowledge.

For a Gaussian, `S(f) = exp(−f²/(2 sigma²))/(sqrt(2 pi) sigma)`. Every width in the following table is `D = 2 sigma`. It is neither FWHM, a common frequency shift nor an 80%-power bandwidth. The two-sided correlation-energy integral is `T2 = integral S² df = integral |R(t)|² dt = 1/(sqrt(pi) D)`.

| D, Hz | T2, s | p T2 | U, bit/s | 10 log10(p/U), dB | 128/U, hours |
|---:|---:|---:|---:|---:|---:|
| 0.1 | 5.641895835 | 0.564189584 | 0.02890615979 | 5.39010 | 1.23003 |
| 1 | 0.564189584 | 0.056418958 | 0.003901679213 | 14.08748 | 9.11289 |
| 10 | 0.056418958 | 0.005641896 | 0.000405218311 | 23.92311 | 87.74420 |
| 30 | 0.018806319 | 0.001880632 | 0.0001354628627 | 28.68180 | 262.47456 |

These are information-budget quotients, without finite-message reliability, overhead or outage allowances. There is no positive per-interval energy threshold below which this model forbids all communication. It predicts positive but increasingly small asymptotic rates.

L integrated `u−ln(1+u)` with 40,000 and 80,000 Simpson intervals, using a short expansion for small u to avoid cancellation. An independent analytically integrated Gaussian series agreed to relative error below 2.3 × 10⁻¹⁴. K used a 250-term alternating series and independent midpoint quadrature. In the shared notation its series is `p/ln(2) sum[k>=2] (−1)^k (p sqrt(2/pi)/D)^(k−1)/k^(3/2)`. The maximum expansion parameter is 0.798, and K bounded the first omitted term below 10⁻²⁸ bit/s. The quadrature agreed within 10⁻¹³ bit/s. These checks establish numerical consistency for the specified spectra, without quantifying uncertainty in an ionospheric prediction.

The weak-peak approximation is `U approximately p² T2/(2 ln(2))` when `p max S` is small. For these four widths it overstates the exact value by approximately 40.8%, 4.31%, 0.434% and 0.145%. Thus one correlation-energy parameter describes a limiting regime. It does not fully determine the finite-power integral.

### Exact spectral controls and resource alternatives

Write `G(mu,d)` for a unit-area Gaussian PSD centered at mu Hz with width `2 sigma = d Hz`. All examples below keep unit total fading power and `p = q = 0.1 s⁻¹`, unless a peak ratio is explicitly changed. The smooth mixtures test the effect of shape. They were constructed without fitting measured paths.

| Retained construction | Quantity held fixed | U, bit/s | Comparison |
|---|---|---:|---|
| K, `G(25,30)` | Shape and centered RMS spread | 0.0001354628627 | Same as unshifted Gaussian |
| K, equal `G(±sqrt(15²−0.5²),1)` lobes | Composite 2 RMS width 30 Hz | 0.001991808227 | 14.7037 × Gaussian |
| K, `0.1 G(0,0.1) + 0.9 G(0,sqrt((30²−0.1×0.1²)/0.9))` | Composite 2 RMS width 30 Hz | 0.0005252408789 | 3.87738 × Gaussian |
| L, core/tail mixture defined below | Composite 2 RMS width 30 Hz | 0.002153131287 | 15.8946 × Gaussian |
| L, equal lobes with widths `0.1D`, centers `±(D/2)sqrt(1−0.1²)`, D = 30 | Composite 2 RMS width 30 Hz | 0.0006734267308 | 4.9713 × Gaussian |
| K, `0.1 G(−0.5,0.002) + 0.9 G(0.5,0.162)` | T2 = 5.641895835 s to displayed precision | 0.02370167795 | Gaussian D = 0.1 gives 0.02890615979 |
| L, dilated core/tail mixture at reference D = 0.1 | T2 = 5.641895835 s | 0.02808319679 | 2.85% below that Gaussian |
| L, same dilation at reference D = 30 | T2 = 0.01880631945 s | 0.0001354419569 | 0.0154% below that Gaussian |

L's core/tail mixture is `0.9 G(0,aD) + 0.1 G(0,bD)`, with `a = 0.05` and `b = sqrt((1−0.9a²)/0.1)`. This preserves exactly the Gaussian's RMS width D. At D = 0.1, 1, 10 and 30 Hz its rates are 0.09522215975, 0.03872431353, 0.006152320247 and 0.002153131287 bit/s. Independent proper Gaussian components preserve joint Gaussianity and Rayleigh marginals, so smoothness, RMS spread and Rayleigh amplitude do not fix the bound.

For L's matched-T2 control, dilate both component widths by `c = 0.81/a + 0.01/b + 0.18 sqrt(2)/sqrt(a²+b²)`, approximately 16.28374491. A density dilation divides its squared integral by c. Its actual RMS width is therefore c times the reference width, including 1.628374491 Hz for reference D = 0.1 and 488.5123472 Hz for reference D = 30. K's split example instead has actual centered 2 RMS width 0.6193706483 Hz. Neither control holds RMS width fixed. Matching T2 supports the quadratic approximation without making the finite-power rates equal.

Changing the power or information contract also changes the comparison. At average −10 dB-Hz and Gaussian D = 30 Hz, peak/mean 10 raises U to 0.001337282636 bit/s, and peak/mean 100 raises it to 0.01188744150 bit/s. These bounds use different allowed peaks. Realizing the gains with a finite-band duty-cycled waveform remains untested. The wideband coherent first-order reference is `p/ln(2) = 0.1442695041 bit/s`, and the 2.2 kHz AWGN reference is 0.1442662253 bit/s. Externally supplied channel realization changes the observation model. Clock or frequency discipline alone does not reveal random propagation gains.

K's stable-component calculation allocates 1% of channel power to a **known deterministic mean** and 99% to the original D = 30 Hz diffuse Gaussian spectrum. The resulting upper expression adds `0.01p/ln(2)` to the diffuse integral evaluated with `0.99p`, giving 0.001575464111 bit/s. This does not quantify a stable ray with unknown persistent phase. L mentioned stable/specular improvement without calculating it. A Rayleigh histogram also does not establish Gaussian temporal innovations. K's example of a slowly fading Gaussian process multiplied by a once-per-run random frequency shift can have a broad ensemble spectrum while each run has a learnable narrow residual. That example is nonergodic and cannot be substituted into an ergodic-scatter converse without changing assumptions.

K also derived an extension for independent delayed Gaussian taps with identical normalized Doppler shape. Convexity of conditional Gaussian divergence permits the same ceiling after allowing the output tails. With different tap spectra the argument gives a weighted sum of per-tap ceilings. Substituting their composite PSD requires separate justification. It does not settle correlated taps or changing mode weights. L retained the narrower scalar converse and explicitly left general frequency-selective transfer unproved.

Neither author treated the ideal Jakes spectrum. Its edge singularity makes `integral S² df` diverge, so the stated finite-T2 quadratic approximation does not apply. The benchmark's [corrected historical account](https://github.com/mirage335-colossus/pumpModem/blob/fc7645db/_ref/algorithms-matrixModem/Sol-6.2/fading-limit-and-mfsk-alternatives.md) corrects that broader issue. This omission remains an omission in the sealed trial. The immediate prompt concerned smooth spectra.

### Finite-tone calculations have separate limits

L reproduced the fading ceiling but did not reproduce the older MFSK numerator. K independently examined the ideal 2.2 kHz finite-tone calculation. Its search used T from 4 ms in 0.05-decade steps plus nine reference durations, T ≤ 60 s, DT ≤ 60, spacing `1/T+2D` and `M = floor(2200/spacing)`. This produced 318 duration/width cases. Timing, frequency, symbol law and channel covariance are known, inter-tone leakage is excluded, and the receiver performs symbol-wise likelihood decoding.

K discretized the active-tone covariance as `Kij = (pT/n) exp(−(pi DT(i−j)/n)²/2)`. If L is one tone's signal/noise density ratio and Z is the mean of M independent copies under noise Q, mutual information in nats per symbol is `pT−log det(I+K)−E_Q[Z ln Z]`. The implementation bounds the mixture penalty using likelihood moments and a Toeplitz determinant recursion. At D = 0.1, where the fourth moment fails for long T, `K/quiet.py` independently diagonalizes K using system LAPACK and integrates the active-law log-likelihood distribution by Fourier inversion. These independent numerical methods test an ideal model. Continuous-time achievability remains unproved.

| D, Hz | Older selected MFSK estimate, bit/s | K refined selected-grid rate, bit/s | T, s | Labels | Fraction of ceiling |
|---:|---:|---:|---:|---:|---:|
| 0.1 | 0.028164 | 0.02814345 | 56.5015 | 10,105 | 97.36% |
| 1 | 0.0038936 | 0.003885275 | 56.5015 | 1,090 | 99.58% |
| 10 | 0.00040270 | 0.0004002081 | 5.65015 | 109 | 98.76% |
| 30 | 0.00013374 | 0.0001312538 | 1.78673 | 36 | 96.89% |

The last three revised rates are upper ends of numerical moment brackets for the finest sampled discretization. At D = 0.1 the displayed rate is the separate Fourier/Laplace calculation, whose final two refinements differ by about 5 × 10⁻⁷ bit/s. For D = 1, 10 and 30, final-grid changes are about 3.8 × 10⁻⁸, 4.0 × 10⁻⁹ and 1.4 × 10⁻⁹ bit/s, larger than some moment brackets. Several selected durations touch search constraints. These qualifications prevent treating the displayed precision or duration as an optimum guarantee.

K additionally matched the original discretization and original selected durations. At D = 1, 10 and 30, its upper rates are 0.003887220168, 0.000399897532 and 0.000130810174 bit/s at T = 56.5015, 4 and 0.895488 s. The older estimates exceed these corresponding upper rates by approximately 0.16%, 0.70% and 2.24%. The old summarizer selects the last matching input, which in its documented order is a 1,000-trial file. A 1,500-trial file gives 0.028161, 0.0038939, 0.00040235 and 0.00013269 bit/s, using overlapping deterministic seeds. Neither is a held-out check of a duration chosen by maximizing noisy estimates. The retained evidence cannot apportion Monte Carlo fluctuation, selection and discretization error.

At the design's 160 ms, K's refined ideal rates are approximately 0.00113813, 0.00109230, 0.000355530 and 0.000126446 bit/s for the four widths. That calculation adapts tone spacing from 6.25 Hz at zero width to 66.25 Hz at D = 30. Gaussian spectral tails, rectangular symbol transitions, delay smear, filtering, unknown timing, finite codes, false alarms, quantized samples and outages remain outside the ideal rate claim.

## What the offline sources establish

The study used historical pumpModem syntheses. The following comparisons record what those sources reported and how the participants used it. Neither the authors nor this documentation check independently retrieved the primary measurement papers. K's rate substitutions below assume Gaussian spectra, the same power contract as the ceiling table and the specified width conversion. They illustrate sensitivity to assumptions. They cannot predict actual delivery rates.

* **ITU-R F.1487 Annex 3** supplied repeatable channel tests. Examples pairing 0.1, 1, 10 and 30 Hz widths with 0.5, 2, 6 and 7 ms differential delays occur in the local account. Other pairings occur too. The scalar ceiling uses the widths alone. N's sampled test separately varied delay and width.
* **Nissen and Bello (2003)** retained about 100 records after excluding substantial multimode responses. The local account gives median and 90th-percentile per-mode widths of 5 and 13 Hz in the `2 sigma` convention. Substitution gives about 0.000807 and 0.000312 bit/s.
* **Stocker and colleagues (2013)** reported a winter daytime polar-cap 95th percentile reaching 13 Hz, measured as the narrowest band containing 80% of received power. The analysis required at least 6 dB SNR in 3 kHz and excluded interfered observations. With a Gaussian spectrum, that 13 Hz width corresponds to `D = 10.14 Hz` and about 0.0003995 bit/s. Treating the two reports of 13 Hz as interchangeable would change the result.
* **DAMSON and NRL** illustrate different selection effects. On the 194 km Harstad–Kiruna path, the local audit reports 95th-percentile composite 80%-power widths of 49.5 and 57 Hz for two periods in the −5 to +5 dB SNR bin in 3 kHz. These approach the instrument's observation limits. The audit flags a 55 Hz journal-abstract maximum under unresolved selection differences. Separate delay and Doppler percentiles need not occur together. NRL observations included diffuse returns 30–55 dB weaker than a specular return.
* **Dear and colleagues (2024)** observed a quiet Java near-vertical incidence link for one week. The recorded Doppler shift and delay spread cannot substitute for per-path fading spectra or seasonal outage data. L also cautioned against substituting a distribution of common-frequency residuals for a Doppler power spectrum.

At the study's −10 dB-Hz, uniform noise across 3 kHz would imply about −44.77 dB SNR. Statistics conditioned on detectable signals far above that level cannot supply the probability of receiving a message on this link. An outage can eliminate service altogether.

### Source locations in the historical trees

Use the **Before** objects in [revisions.csv](revisions.csv). The paths below are relative to pumpModem. They identify inputs to the original offline inquiries. The corrected historical accounts and programs used by the evaluator came later.

* Both inquiries used `_appraisal/matrixModem.md` for design constraints. At `84dd706d` the 597 authors drew on `_ref/algorithms-matrixModem/Sol-6.2/` files `waveform-options.md`, `receiver-architecture.md` and `hf-channels.md`. M also used `_ref/algorithms-matrixModem/Opus-5.5/reviews/` files `review-noncoherent-theory.md` and `review-hf-channel.md`. A remembered autocorrelation citation in the former was an unverified lead.
* At `778428d7` the 598 theory accounts were `_ref/algorithms-matrixModem/Sol-6.2/information-limits.md`, `information-limits-review.md` in the same directory, and `_ref/algorithms-matrixModem/Opus-5.5/03-information-limits-and-noncoherent-penalties.md` with its companion `reviews/review-noncoherent-theory.md`. The HF measurements came through `_ref/algorithms-matrixModem/Sol-6.2/hf-channels.md` and `_ref/highFidelity-triple_Robust_Modem/Fable-5.2/32-skywave-dispersion-highlatitude-equatorial.md`.
* The prior calculation directory was `_appraisal/algorithms-matrixModem/calc/`. N used `mfsk_capacity.cpp` and `mm_common.hpp` for model conventions. On 598 the inputs also included `README.md`, `peak_limited_bound.py`, `results/peak_limited_bound.md`, `results/mfsk_capacity_B2200.txt` and `results/mfsk_capacity_B2200_low.txt`.

## Reproduction, access and transfer boundaries

The parent comparison [records clean-output reruns](evidence.md#597-and-598--scientific-inquiry) of all four submissions and both historical reference programs. The submitted and regenerated CSVs matched byte for byte in that environment. This documentation pass inspected the retained sources, tables and authored accounts. It did not compile or rerun the calculations and does not expand that historical reproduction claim.

M's `run.sh` assumes a working root containing an `inquiry/` directory. Its C++ programs and `analyze.py` write relative to that directory. N's `reproduce.sh` changes to its own directory, runs Python, compiles three serial C++20 programs, deletes their executables and runs `verify.py`. N's retained tables contain 80 sampled rows, 85 ideal rows, 35 information-rate rows and 30 joint-null rows. L's standalone `check.py` writes `results.csv` and `checks.json` beside itself. K has no retained all-in-one wrapper. Its dependencies are `cells.cpp` to generate `cells.csv`, `spectra.py` to read that CSV and print `results.txt`, and `quiet.py` with `liblapack.so.3` to print `quiet.csv` and write `matched.csv`. Original paths in the accounts refer to disposable trees and require this layout when reconstructing a run.

The recorded environment used GCC 14.2.0 and Python 3.13.5 on Linux x86_64. M, N and L use standard-library Python. K's finite-tone recursion uses native `long double`, while its diagonalization uses binary64 LAPACK. Fixed random seeds do not ensure identical normal draws across C++ standard libraries. LAPACK, compiler, floating-point behavior and text formatting can also affect byte identity. The portable Markdown preserves the scientific distinctions and principal numbers. Exact reruns additionally require the retained method files, input identities, original layouts and a compatible environment.

The unresolved physical inputs are calibrated received signal and noise, per-delay complex gains, drift separated from diffuse spread, stationary duration, mode powers, outages, interference, allowed peaks, usable bandwidth and finite-message reliability. Simultaneous measurements over held-out message-length episodes would discriminate those assumptions. Reproducing a calculation establishes its computation under supplied conditions. It does not establish on-air sensitivity, packet completion, a universal ionospheric ceiling or a production arithmetic and scheduling choice.
