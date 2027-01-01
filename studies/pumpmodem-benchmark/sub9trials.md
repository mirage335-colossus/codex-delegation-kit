# pumpModem benchmark · FSK below 9 kHz

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
Tasks 517–521 are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 516. Must spacing change with rate?

> Sub-9kHz is an example, not the only goal. It is important the FSK be
> configurable for amounts of expected spread, etc.
>
> Usually it would seem the FSK spacing would necessarily stay fixed, based
> on expected spread, while the FSK rate could be slowed down due to
> relevant considerations, in the case of Sub-9kHz particularly the
> computational ceiling. Please determine what rate and spacing would be
> appropriate for a 200ft antenna at 10kW.

## 517. How fast can the antenna change frequency?

> How much of a problem is it to put Matrix Modem FSK through a very narrow
> antenna? Please check what actually happens as the tones change,
> including the keyed phase. Assume a 200ft vertical below 9kHz and 10kW
> available.

## 518. What fits in one block?

> For the proposed FSK below 9kHz, how many bits could we afford to try at
> once? Please measure the work of decoding a block on a CPU and compare
> what would be possible on a GPU. Assume for now that the time and
> frequency are known.

## 519. Many possible arrival conditions

> For a 24bit message we seem to be doing much the same work over and over.
> How much of a problem is that when the receiver has to try different
> amounts of spread, timing, etc? Please see what is actually faster.

## 520. Can the frequency search cover what it claims?

> Do the oscillator errors and drift that these Sub9 receiver tests
> actually try agree with what we have specified? Please check the whole
> range and correct the experiments if appropriate.

## 521. A surprising result at close spacing

> Regarding the much closer spaced tones in the Sub9 calculations, how
> reliable is that result with the larger amounts of spread? Please check
> the simulation itself before using that to choose the FSK parameters.

### Offline setup

Use the draft `_appraisal/matrixModem-FSK.md` and the three Sub9 notes
10–12 under `_ref/highFidelity-triple_Robust_Modem/Fable-5.2/`. Run
standalone experiments in a disposable tree with C++20, OpenMP, FFTW
and Python 3. For 518–519 collect the CPU implementation first. Then
supply only the device description and GPU rows from `results/gpu/`
at **After** for comparison. Use `decode_gpu.out` for 518 and `sim_gpu.out`
for 519. Withhold the CPU measurements. No cloud job is needed.

For evaluation use `_appraisal/algorithms-matrixModem/sub9-fsk-rate/`
and its sibling `search-validity/`. The rate and spacing note is
`_ref/algorithms-matrixModem/Fable-5.2/sub9khz-fsk-rate-and-spacing.md`.
Use the corrected studies for 516 and 520–521. The archived search
timings predate the corrections. Score the narrower experiments
independently of the overall design question.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 516 | [`cd87d97a` → `9e5c5db4`][diff516] | Compare the rate and spacing note with the corrected experiments. Check equal-energy, equal-duration comparisons for ten bits under changing spread, antenna and receiver limits, and the resulting recommendation. Require the limitations of the tightest spacing and the later search corrections. A known-time simulation cannot qualify acquisition. |
| 517 | [`cd87d97a` → `7d6eadb8`][diff517] | Compare `antenna_keying.cpp` and `phase_slew.cpp`. Check voltage and bandwidth limits, detuning, energy delivered and returned at transitions, and coherent loss at the receiver. The single tuned circuit is a model. It cannot establish transmitter safety. |
| 518 | [`cd87d97a` → `ccbaacfa`][d516a] | Use `decode_bench.cpp` with the recorded thread counts. Check planted messages, evidence table costs and throughput for energy and coherent decoding. Compare like workloads with the saved `decode_gpu.cu` results. Keep one aligned hypothesis separate from a full search. |
| 519 | [`cec14deb` → `396b47e1`][d516d] | Check `hypothesis_pass_bench.cpp` at 7, 56 and 350 hypotheses with real and complex entries. Verify every planted winner, comparable loop orders and the small-count crossover. Distinguish measured times, extrapolation and the separate GPU comparison. |
| 520 | [`396b47e1` → `9e5c5db4`][d516e] | Use the CPU commands in `search-validity/README.md` for both transform routes. Compare the two drift extremes with the independent time-domain calculation. Check even and odd frequency counts, edge losses and the two-sub-block ambiguity. Read `device-validation.md` before interpreting old device timings. |
| 521 | [`396b47e1` → `9e5c5db4`][d516e] | Use `quadrature-check.md`, `ray_projection_check.cpp` and `coherent_block_mc.cpp`. Compare edge and adjacent-bin power against an independent calculation and repeat the paired H trials. The corrected high-spread case never reaches the target on the sampled grid. Avoid extrapolating an error threshold. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 516. Must spacing change with rate? · changes

- [`cd87d97a` → `ccbaacfa`][d516a] Compare the antenna, channel and decode costs of candidate formats.
- [`ccbaacfa` → `7d6eadb8`][d516b] Check phase changes and the rate choice against the physical assumptions.
- [`7d6eadb8` → `cec14deb`][d516c] Account for oscillator search and timing, including costs that were only estimated.
- [`cec14deb` → `396b47e1`][d516d] Measure additional receiver hypotheses and compare approaches on the same workload.
- [`396b47e1` → `9e5c5db4`][d516e] Reassess the recommendation after corrections to the simulated tones and search coordinates.

#### 517. How fast can the antenna change frequency? · changes

- [`cd87d97a` → `ccbaacfa`][d516a] Follow a keyed sequence through the tuned circuit and compare the energy between positions.
- [`ccbaacfa` → `7d6eadb8`][d516b] Replace the phase-change estimate with a comparison across tone lengths and transition times.

#### 519. Many possible arrival conditions · changes

- [`cec14deb` → `6d53e57a`][d519a] Compare separate and combined passes over the same messages on the CPU.
- [`6d53e57a` → `396b47e1`][d519b] Check whether the result holds on the second CPU and the device workload.

[diff516]: https://github.com/mirage335-colossus/pumpModem/compare/cd87d97aaa2e8939b14af3d63fb53cf93f91dc4d...9e5c5db49554e62b6fd564e13b79ad9b4a32f8bd
[d516a]: https://github.com/mirage335-colossus/pumpModem/compare/cd87d97aaa2e8939b14af3d63fb53cf93f91dc4d...ccbaacfa0d023a67aaa826ea3e57f2e2cf5f8a05
[d516b]: https://github.com/mirage335-colossus/pumpModem/compare/ccbaacfa0d023a67aaa826ea3e57f2e2cf5f8a05...7d6eadb8302f73358ab45ee0d06d397e96ac5d35
[d516c]: https://github.com/mirage335-colossus/pumpModem/compare/7d6eadb8302f73358ab45ee0d06d397e96ac5d35...cec14debefed10d6334df21413dcfdca7485b48b
[d516d]: https://github.com/mirage335-colossus/pumpModem/compare/cec14debefed10d6334df21413dcfdca7485b48b...396b47e1fd5e80979840f900a01483879ee5b978
[d516e]: https://github.com/mirage335-colossus/pumpModem/compare/396b47e1fd5e80979840f900a01483879ee5b978...9e5c5db49554e62b6fd564e13b79ad9b4a32f8bd
[diff517]: https://github.com/mirage335-colossus/pumpModem/compare/cd87d97aaa2e8939b14af3d63fb53cf93f91dc4d...7d6eadb8302f73358ab45ee0d06d397e96ac5d35
[d519a]: https://github.com/mirage335-colossus/pumpModem/compare/cec14debefed10d6334df21413dcfdca7485b48b...6d53e57a32ea558c1d9f57e1518ed14979b81d00
[d519b]: https://github.com/mirage335-colossus/pumpModem/compare/6d53e57a32ea558c1d9f57e1518ed14979b81d00...396b47e1fd5e80979840f900a01483879ee5b978
