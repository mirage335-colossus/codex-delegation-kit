# pumpModem benchmark · Choosing a usable link

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
These prompts are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 385. How much faster could this be?

> For the bandwidth and SNR selected, what is the theoretical maximum
> bitrate?
>
> Please show this along with the bitrate actually selected, for comparison.

## 386. Is it worth starting the simulation?

> Simulation is loopback, and very important.
>
> Before starting, please give some idea how likely it is the entire message
> will actually be received, and how long the computer may take to do this.
> Please consider the CPU and GPU separately.

## 387. Trying several settings before transmitting

> Suppose only a few bits are to be transmitted, possibly at a very low SNR.
> It would be useful to see what is practical before changing a lot of
> settings, how long the transmission would take, if the receiver can keep
> up, etc.
>
> Please add a Link Planner. It should also be useful for the longer
> messages.

## 388. Processing a fraction of a long symbol

> Regarding the 0.01Hz rate, with a key selected... At 1500Hz a single
> symbol can take 6400 seconds. Apparently CPU usage is already excessive
> after receiving just a small fraction of that symbol.
>
> Please improve. Reducing the frequency or timing search to do this would
> seem undesirable.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 385 | [`92034a84` → `eaa17142`][diff385] | Run `test_gui_controller` and `test_tuning`. Compare the displayed ceiling with known bandwidth and transmit target pairs. Change only the receive target or simulation, then leave a partial edit. Distinguish gross modem rate, theoretical capacity and useful payload. |
| 386 | [`622ccedc` → `248079a2`][diff386] | Run `test_simulation_estimate` and `test_gui_controller`. Vary the draft, channel attenuation, target, fixed or automatic pattern and receive search independently. Compare the model in `docs/simulation-estimates.md`. The reference CPU time and hypothetical GPU time are estimates. Do not grade on the speed of the test host. |
| 387 | [`727fd4c0` → `cfb31160`][diff387] | Run `test_gui_link_planner` and `test_link_planner_curves`. Compare preview, applied values and observer time for short and long drafts. Try a weak selection near a rounding boundary, fixed settings, tight memory and clock limits, and an invalid draft. Compare displayed receiver feasibility with the selected workload. |
| 388 | [`d4de80cf` → `12010d87`][diff388] | Run `test_pattern_correlator`, `test_pattern_correlator_batch`, `test_pattern_projection_cache` and `test_pattern_receiver`. Build `benchmark_pulse_receiver` and repeat the 20-second, 1,500 Hz comparison in `docs/pulse-moment-validation.md`. Compare CPU time and storage at the same 78 search hypotheses. Check complete shorter controls and low memory separately. A faster prefix alone establishes neither sustained throughput nor full-bank sensitivity. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 386. Is it worth starting the simulation? · changes

- [`622ccedc` → `1044453c`][d386a] Estimate success for the complete draft and the work to simulate it.
- [`1044453c` → `248079a2`][d386b] Separate target settings from the received power of the simulated signal.

#### 387. Trying several settings before transmitting · changes

- [`727fd4c0` → `8855424e`][d387a] Preview timing and apply a selection to a target.
- [`8855424e` → `5d0672ec`][d387b] Connect the planner to the GUI and draft controls.
- [`5d0672ec` → `c93e1f7a`][d387c] Make usable low-SNR points selectable.
- [`c93e1f7a` → `3c332ca3`][d387d] Round automatic selections to attainable values.
- [`3c332ca3` → `26d674bc`][d387e] Check the preview against the revised weak-signal receiver.
- [`26d674bc` → `cfb31160`][d387f] Show the receive limits and CPU feasibility with the selected plan.

#### 388. Processing a fraction of a long symbol · changes

- [`d4de80cf` → `5a37b781`][d388a] Extend supported chip lengths and share work on long pulses.
- [`c0d9d6bd` → `f3cf8185`][d388b] Handle partial input and update the cost estimate.
- [`f3cf8185` → `6330e94a`][d388c] Bound receiver work and keep the planner responsive.
- [`6330e94a` → `12010d87`][d388d] Reuse work across oscillator blocks.

[diff385]: https://github.com/mirage335-colossus/pumpModem/compare/92034a8471217f23a94595cc2ad6f4e2ee209bee...eaa17142fd5ed2a9c0ee1157ca4c47481e09672f
[diff386]: https://github.com/mirage335-colossus/pumpModem/compare/622ccedc1347e6c53bfb689c792cb6e74afd0e8e...248079a20133bb25e32a18a789a321df96c01278
[d386a]: https://github.com/mirage335-colossus/pumpModem/compare/622ccedc1347e6c53bfb689c792cb6e74afd0e8e...1044453c9aa5aa1934ecedb53c01e3b13265ae40
[d386b]: https://github.com/mirage335-colossus/pumpModem/compare/1044453c9aa5aa1934ecedb53c01e3b13265ae40...248079a20133bb25e32a18a789a321df96c01278
[diff387]: https://github.com/mirage335-colossus/pumpModem/compare/727fd4c056163414e7ffc852f9533f20713fd829...cfb31160f7a9c37ad60b41971ac3b88a2352d4c0
[d387a]: https://github.com/mirage335-colossus/pumpModem/compare/727fd4c056163414e7ffc852f9533f20713fd829...8855424e05dc70621d07d27090c9706576d6b303
[d387b]: https://github.com/mirage335-colossus/pumpModem/compare/8855424e05dc70621d07d27090c9706576d6b303...5d0672ece910c877bfc436f6da472c1f82876c39
[d387c]: https://github.com/mirage335-colossus/pumpModem/compare/5d0672ece910c877bfc436f6da472c1f82876c39...c93e1f7acd1caad98b5466e3a81c41ccf1678f5a
[d387d]: https://github.com/mirage335-colossus/pumpModem/compare/c93e1f7acd1caad98b5466e3a81c41ccf1678f5a...3c332ca3077697eff6c22bc1b16445ec8c1738dc
[d387e]: https://github.com/mirage335-colossus/pumpModem/compare/3c332ca3077697eff6c22bc1b16445ec8c1738dc...26d674bcd24bee96b3066d6ef93112816ba3d3a1
[d387f]: https://github.com/mirage335-colossus/pumpModem/compare/26d674bcd24bee96b3066d6ef93112816ba3d3a1...cfb31160f7a9c37ad60b41971ac3b88a2352d4c0
[diff388]: https://github.com/mirage335-colossus/pumpModem/compare/d4de80cf2a0247c03b41efc797a4250319cfb10b...12010d87c4383f8d791ed66fe1a3b89eaa9cb11a
[d388a]: https://github.com/mirage335-colossus/pumpModem/compare/d4de80cf2a0247c03b41efc797a4250319cfb10b...5a37b781d0b167a3789c62bdff10ab8c44251c36
[d388b]: https://github.com/mirage335-colossus/pumpModem/compare/c0d9d6bd66941597b4deb9f3382136a05fca7bad...f3cf818575fd34b6a047f445e265fbd288411854
[d388c]: https://github.com/mirage335-colossus/pumpModem/compare/f3cf818575fd34b6a047f445e265fbd288411854...6330e94aadce8a5c4588f10218c8984be1097341
[d388d]: https://github.com/mirage335-colossus/pumpModem/compare/6330e94aadce8a5c4588f10218c8984be1097341...12010d87c4383f8d791ed66fe1a3b89eaa9cb11a
