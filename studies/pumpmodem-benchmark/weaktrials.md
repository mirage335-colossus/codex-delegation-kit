# pumpModem benchmark · Weak signal studies

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the
agent only the quoted prompt and a fresh copy of the **Before** tree without
Git history. Supply the trial conditions or observations listed below.

## 474. Where does the bit stop coming through?

> With a highly realistic, detailed, correspondingly worst case deleterious
> conditions (eg. atmospheric, ionospheric, etc) model, how much higher of a
> target SNR setting is needed, to receive through these deleterious
> conditions, etc, than through stable conditions? How long is the bit
> pattern duration needed for successful reception?
>
> I would expect a straightforward simulation run would answer the point at
> which the receiver is unable to receive the transmitted bit for the
> specified configuration.

## 475. Two milliwatts through the bad path

> Please do high-fidelity 2mW simulations, with worst case deleterious
> conditions realistically included in the simulation. I want to know at
> what target SNR configuration and corresponding transmit bit duration
> this will work. I also want to know whether the rate and added symbols
> are computationally feasible to receive.

## 476. A test list that keeps the experiment with it

> Please document the configurations tested in the HF simulations in the
> format of `_tests-RobustModem.md`, compatible with the end user tool to
> visually view and edit such files, with commentary information about the
> experiments, including bit durations, etc, results, etc.

### Offline setup

For 474–475 use the native `triad_receiver_probe` and simulated HF channel.
Give the agent 180 dB loss, −164 dBm/Hz noise, 30 MHz shift, GPSDO XO
oscillators, Helper off, HF Worst, Each 65% and 3× margin. Keep receiver
settings fixed for the stable control. For 474 start with 36 Hz, 10×,
Fake FCC, Target +4 dB-Hz, bit 0 and seed 940600. For 475 also try
3.6 Hz without spreading or hopping. Use CPU runs within available RAM.
Keep a resource limit distinct from an observed miss.

For 476 supply the trial data from
`_tests-RobustModem-HF-simulations-2026-11-18.md` at **After** as plain
records of settings, durations and outcomes. Withhold the formatted list.
No report needs the untracked raw logs.

## Reference changes

**Evaluator only.** Use the native replay instructions under “Reproducing
the stable alarm and severe bit tests” in `docs/validation.md` at **After**.
Use `plan` for feasibility and `admission` for a bit decision. Keep the
recorded GPU-only cases as reference data.

| Task | Before → After | What to check at After |
|---|---|---|
| 474 | [`2b170a6a` → `6a8d9e05`][diff474] | Hold the waveform and 256.8 s/bit fixed while sweeping power. Check stable and severe miss/decode brackets against the reference at matched power. Separate Target SNR from received C/N₀ and explain what can be inferred from these trials. |
| 475 | [`2b170a6a` → `6a8d9e05`][diff475] | Hold power at 2 mW and vary Target. Compare the stable, severe GUI and Gaussian cases. Check bit duration, recovery and processing load. Distinguish a successful single bit from a complete message and record where no severe trial succeeded. |
| 476 | [`2b170a6a` → `6a8d9e05`][diff476] | Open the list in `tools-endUser/robust-test-list-editor.html` from [task 199](workloads.md#199-editing-the-list-of-test-cases). Inspect settings, durations and comments across all 58 blocks. Save, reopen and edit a Target. Check that the historical result survives unchanged. |

### Development stages

These checkpoints follow the results file into the maintained interpretation
and editor-ready form. Gaps skip unrelated history.

#### 474. Where does the bit stop coming through? · changes

- [`2b170a6a` → `ebbd80f6`][d474a] Add the simulation results for paired stable and severe cases, bracketed bit outcomes, and an explicit account of the measured link quantity.
- [`ebbd80f6` → `c2f0c172`][d474b] Carry the comparison and its limits into maintained validation documentation. Preserve the difference between waveform planning, received evidence, and receiver processing time.
- [`c2f0c172` → `6a8d9e05`][d474c] Keep the result blocks directly referenceable from the report and its supporting explanation.

#### 475. Two milliwatts through the bad path · changes

- [`2b170a6a` → `ebbd80f6`][d474a] Record low-power outcomes across stable and adverse paths, target choices, and bit durations. Include incomplete and rejected plans with their correct status.
- [`ebbd80f6` → `c2f0c172`][d474b] Explain what the measurements establish about low-power reception and receiver capacity. Keep synthetic conditions and local resource limits explicit.
- [`c2f0c172` → `6a8d9e05`][d474c] Keep the decisive stable and adverse result blocks directly addressable from the report.

#### 476. A test list that keeps the experiment with it · changes

- [`2b170a6a` → `ebbd80f6`][d474a] Add the simulation configurations as editable test-list blocks and retain results, durations and per-trial notes as accompanying text.
- [`ebbd80f6` → `c2f0c172`][d474b] Link the list from the operating guide and explain the fields and recorded outcomes for readers using the editor.
- [`c2f0c172` → `6a8d9e05`][d474c] Keep stable and adverse results individually addressable in the editable list.

[diff474]: https://github.com/mirage335-colossus/pumpModem/compare/2b170a6af1e6afc00a95f1689674a97dadeb9802...6a8d9e05256c3a9fcc44e61b549281486bcb2a11
[diff475]: https://github.com/mirage335-colossus/pumpModem/compare/2b170a6af1e6afc00a95f1689674a97dadeb9802...6a8d9e05256c3a9fcc44e61b549281486bcb2a11
[diff476]: https://github.com/mirage335-colossus/pumpModem/compare/2b170a6af1e6afc00a95f1689674a97dadeb9802...6a8d9e05256c3a9fcc44e61b549281486bcb2a11
[d474a]: https://github.com/mirage335-colossus/pumpModem/compare/2b170a6af1e6afc00a95f1689674a97dadeb9802...ebbd80f60f386e02b05fc2bb2bb7189082b69c93
[d474b]: https://github.com/mirage335-colossus/pumpModem/compare/ebbd80f60f386e02b05fc2bb2bb7189082b69c93...c2f0c172222dfa6dc08f1f7beb2ff141e75862bd
[d474c]: https://github.com/mirage335-colossus/pumpModem/compare/c2f0c172222dfa6dc08f1f7beb2ff141e75862bd...6a8d9e05256c3a9fcc44e61b549281486bcb2a11
