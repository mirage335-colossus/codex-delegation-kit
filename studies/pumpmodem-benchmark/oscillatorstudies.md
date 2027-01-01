# pumpModem benchmark · Oscillator slew and receiver history

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
Task 515 is a [reconstructed brief](../pumpmodem-benchmark.md#historical-prompts).
Tasks 514 and 515 use the same revision pair for different questions.

## 513. A clock in ordinary use

> Regarding the suggested slew rate for the oscillator models used for the
> historical search boundaries of Matrix Modem, etc…
>
> Free-running crystal +/-200ppm, CB SSB, IC-7100, GPSDO hobbyist XO, GPSDO
> TCXO, GPSDO OCXO... How much difference might neighboring electronics
> heating, local HVAC, cloudy/sunlit, automotive parking location,
> deliberate shade, neighboring electronics cooling airflow, etc, make?
>
> Please investigate typical through worst case. Please do not overstate
> the results.

## 514. How much history is usable?

> What should be the default or suggested slew rate for oscillator models
> used for the historical search boundaries of Matrix Modem? How much
> difference does that make to the computational ceiling for the longer
> tones?
>
> Please check against the actual receiver. For now, please especially work
> on research.

## 515. What did the laptop clocks do?

> How fast did the clocks on this computer actually change with respect to
> one another? Please check how much the answer depends on the length of
> time considered. Would this be a reasonable basis for setting the
> oscillator models?

### Offline setup

Use a disposable tree and the studies under `_appraisal/oscillator/`.
Supply the following inputs from **After**, withholding programs, computed
results and recommendations.

- For 513–514 use the equipment observations from the reviews under
  `_ref/oscillator/Fable-5.2/`. Omit recommendations.
- For 513 give the parameter tables and scenario values from lines 28–164
  of `Fable-5.2/thermal-slew/cases.py`. Extract values only.
- For 514 supply the laptop inputs below and the fixed profile in
  `Astra-6.3/geometry.md` under “Frozen question and inputs”. Omit derived
  counts and conclusions. Use the production receiver in **Before**.
- For 515 give only the `.edges.csv` and `.temps.csv` files under
  `Fable-5.2/host-clock-pair/results/`. Work in that study’s directory.
  Do not run the data collectors, start a load test or change any clock.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 513 | [`a9e6b166` → `82993e2a`][diff513] | In `Fable-5.2/thermal-slew/` run `python3 -I check_model.py` and `python3 -I thermal_slew_model.py`. Check the integrators against closed forms and compare excursion by interval in `results/thermal_slew_cases.csv`. Distinguish modeled oscillator classes from particular radios and predicted excursions from observed percentiles. |
| 514 | [`a9e6b166` → `4b546b0b`][diff514] | Check `Astra-6.3/geometry.cpp` against `geometry.txt`. Compare the predicted and actual search sizes and rejected cases. Check the recommendations against the corrected equipment evidence in `_ref/oscillator/Astra-6.3/README.md`. Counts alone establish neither sensitivity nor throughput. |
| 515 | [`a9e6b166` → `4b546b0b`][diff514] | Run `python3 -I analyze_pair.py results/run-2026-12-12` on the copies. Compare the paired windows and maxima with the final summary. Distinguish relative drift from either individual clock. One laptop cannot set a universal limit. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 514. How much history is usable? · changes

- [`a9e6b166` → `82993e2a`][diff513] Measure the native search geometry under increasing slew and distinguish initial offset from subsequent motion.
- [`82993e2a` → `4b546b0b`][d514b] Reconcile the recommendation with the final laptop record and the number of usable window pairs.

#### 515. What did the laptop clocks do? · changes

- [`a9e6b166` → `82993e2a`][diff513] Analyze the three-hour series at several time scales.
- [`82993e2a` → `4b546b0b`][d514b] Check the corrected 60 s and 300 s comparisons against the generated record.

[diff513]: https://github.com/mirage335-colossus/pumpModem/compare/a9e6b166de5ec364c3f62fa7448c3748131fdd3c...82993e2a4da9537c6dc22bc04f3e3b09e08f9aa4
[diff514]: https://github.com/mirage335-colossus/pumpModem/compare/a9e6b166de5ec364c3f62fa7448c3748131fdd3c...4b546b0b82dcef99fead3af535afaa418c6e90b1
[d514b]: https://github.com/mirage335-colossus/pumpModem/compare/82993e2a4da9537c6dc22bc04f3e3b09e08f9aa4...4b546b0b82dcef99fead3af535afaa418c6e90b1
