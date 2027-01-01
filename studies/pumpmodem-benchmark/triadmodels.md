# pumpModem benchmark · Probability models and acquisition

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the
agent only the quoted prompt and the **Before** tree without Git history.
These prompts are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 548. What does the channel model assume?

> Could we make a small reference for the three-carrier channel calculations?
> I want to be able to tell when the result depends on treating channel
> samples as independent, and when the model itself is no longer a good fit.

## 549. Shifted frequency windows

> For the three-carrier receiver the channel can drift during a long
> observation. Please compare the likely bit choices over shifted parts of
> the received signal.
> It should be clear what assumptions this makes and what the calculation
> can't tell us.

## 550. How much of the configuration space is covered?

> How many different configurations would we have to try for the
> three-carrier Robust Modem? Please make it possible to check which
> combinations the tests actually cover, even if we can't run them all.

## 551. A quicker timing search

> The three-carrier timing search is expensive over a whole capture.
> Please see whether it can be made practical. Please check it against
> the received samples, including when the model doesn't fit very well.

### Offline setup

These are isolated three-carrier studies. They do not change the ordinary
Robust Modem. Use Python 3 with NumPy and SciPy for the reference and coverage
checks. The windowed likelihood and acquisition checks also use CPU PyTorch.
The targeted tests generate their own small synthetic fixtures. No recorded
audio, GPU, network access or native build is needed. Run each listed test
from the repository root at its **After** revision.

## Reference changes

**Evaluator only.** Compare behavior at **After**. The stated tests are
offline checks for the demonstrated capability, not qualification of the
whole modem or channel model.

| Task | Before → After | What to check at After |
|---|---|---|
| 548 | [`ea05d3a8` → `e8cd8109`][diff548] | Run `python3 -m unittest discover -s tests -p 'test_triad_covariance_reference.py'`. Check zero and nonzero Doppler, finite covariance, likelihood and distance calculations, invalid inputs, and the documented distinction between the Gaussian prior and the finite selective channel. |
| 549 | [`ea05d3a8` → `e8cd8109`][diff549] | Run `python3 -m unittest discover -s tests -p 'test_triad_gaussian_window.py'`. Exercise shifted windows, multiple candidate bits and variance scales. Check the fixed reference convention and that the stated independent-window approximation is not silently treated as a physical guarantee. |
| 550 | [`e8cd8109` → `10b9ff23`][diff550] | Run `python3 -m unittest discover -s tests -p 'test_triad_coverage.py'`, then repeat with `test_triad_coverage_bounds.py` and `test_triad_factor_census.py`. Check the large-space count, lazy slices, pairwise coverage, bounds and census validation. Distinguish exact bookkeeping from sampled performance evidence. |
| 551 | [`10b9ff23` → `242ea15f`][diff551] | Run `python3 -m unittest discover -s tests -p 'test_triad_fft_acquire.py'`. Check actual-observation scoring, parity with direct calculations, shifted timing/frequency/drift cases, erasures and duplicate templates, unsupported front ends, and explicit work-limit failures. Keep simulator truth out of decisions and treat performance claims as scoped to their recorded workload. |

### Development stages

The broad coverage task spans successive first-parent changes. Gaps skip
unrelated work.

#### 550. How much of the configuration space is covered? · changes

- [`e8cd8109` → `23181c2d`][d550a] Add the broad configuration coverage and native-input analysis tools.
- [`23181c2d` → `10b9ff23`][d550b] Extend the checks around coverage bounds, configuration cases and channel behavior.

[diff548]: https://github.com/mirage335-colossus/pumpModem/compare/ea05d3a8346be7b06a2a53c0e4050e44a963b34b...e8cd8109b316a2b5c8423ca909834b792564bd96
[diff549]: https://github.com/mirage335-colossus/pumpModem/compare/ea05d3a8346be7b06a2a53c0e4050e44a963b34b...e8cd8109b316a2b5c8423ca909834b792564bd96
[diff550]: https://github.com/mirage335-colossus/pumpModem/compare/e8cd8109b316a2b5c8423ca909834b792564bd96...10b9ff235dcdbe6a48b216fb6f3a02b4e2de20ec
[diff551]: https://github.com/mirage335-colossus/pumpModem/compare/10b9ff235dcdbe6a48b216fb6f3a02b4e2de20ec...242ea15fa032ee117b9113a7f3cd07cc6e9f0254
[d550a]: https://github.com/mirage335-colossus/pumpModem/compare/e8cd8109b316a2b5c8423ca909834b792564bd96...23181c2d5063184bec74c943f103a7004bec2b54
[d550b]: https://github.com/mirage335-colossus/pumpModem/compare/23181c2d5063184bec74c943f103a7004bec2b54...10b9ff235dcdbe6a48b216fb6f3a02b4e2de20ec
