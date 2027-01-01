# pumpModem benchmark · GPU work in triple Robust Modem

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 560. Where does the receiver spend its time?

> For triple Robust Modem... Please attempt to identify and achieve more of
> the full multi-petaflop performance of the FP4 hardware available.
>
> Please ensure all information needed to continue improving FP4 Tensor
> Core hardware utilization, etc, is documented in the repository. Please
> include information about what takes various amounts of receiver time,
> etc.

## 561. Do the speedups work at low rates?

> Please ensure the simulator and GPU accelerated receiver use the
> available effective speed ups developed for triple Robust Modem.
>
> Low-rate (eg. 3.6Hz or less) is often used for the most challenging use
> cases, the most intensive simulations.
>
> Please ensure such alternative configurations are not arbitrarily
> prevented from using what trends suggest or otherwise may be expected to
> provide the fastest, highest ceiling, shortest simulation, etc,
> processing.

## 562. How much CPU does the GPU still need?

> After all, it might be nice to use a GPU, instead of just trying to find
> a computer with something like 128 hardware threads.
>
> If tensor GPU utilization remains low, CPU still slows down getting
> through simulation/backlog processing, or GPU bandwidth slows down the
> pipeline, etc, then it may be very worthwhile to move more processing to
> the GPU side, particularly to use both tensor and non-tensor processing
> as fully as possible.
>
> How much difference does the number of CPU cores make for triple Robust
> Modem?

## 563. Could the receiver run almost entirely on the GPU?

> Intuitively, it would seem that solving for vast, vast numbers of
> different possible frequency, timing, etc, possibilities, maybe with
> other variables such as drift, etc, originating from a tiny amount of
> baseband (usually audio) data, would be well suited to the parallelism of
> GPUs.
>
> Please run experiments to determine clearly whether moving the triple
> Robust Modem receiver software to largely, maybe entirely, run on GPU,
> could achieve more drastically near full utilization of at least the 100
> TOPS of non-tensor FP32 and FP16, along with maybe better utilization of
> the multi-petaflop FP4 Tensor Core processing.

## 564. What if the matrix were much larger?

> For triple Robust Modem... Hypothetically, if the current sophisticated
> receiver strategies were kept, but the numerical methods of FFT or exact
> search were abandoned, in favor of multiplying received baseband (eg.
> audio) waveforms through a huge matrix of the expected transmitted bit
> after reception through an expected range of possible distortion, how
> would this compare in efficiency?
>
> Please estimate plausibly, use what is known to put bounds on the
> possible speedup, the effect on CPU ceiling, and the effect on simulation
> time.

### Offline setup

Use the native receiver and local hardware only. In the **Before** GPU
optimization guide use “First profiling experiment” and “Reproduce the
matched Blackwell runs” for 560 and “Qualification slots” for 561–564.
Take just the local fixture arguments. The results in `docs/validation.md`
at **After** are evaluator evidence. Keep measured timings, extrapolations
and unavailable device checks separate. Tasks 563 and 564 share a report.
One asks where to run the computation, the other asks what to compute.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 560 | [`b3c7c48f` → `d1d3b2a7`][diff560] | Run `test_triad_vulkan_stage_policy` and `test_triad_fine_session`. Reconcile the cost of complete slots with the FP4 event times. Compare automatic selection with the experimental routes and check what happens when a device declines work. |
| 561 | [`d1d3b2a7` → `ba911bdf`][diff561] | Run `test_triad_stream_native`. Check seed 950206, the wider search, 1.8 Hz and the complete five-slot replay. Both routes still choose the wrong bit on the separate severe capture `b4d8fa5a…`. Agreement alone earns no reception credit. |
| 562 | [`cbc9c79f` → `435f827a`][diff562] | Compare 8 and 27 effective hardware threads on the same GPU for the 72 Hz control and 36 Hz holdout. Check the input, decision, service time, CPU seconds and transferred bytes. Each allocation had only one look per route. |
| 563 | [`435f827a` → `b87240c4`][diff563] | Check the resident correlation experiment and the two real producer comparisons in `docs/validation.md`. Compare useful work per second as well as arithmetic rate. Lower upload volume on the 36 Hz case barely changed total service time. |
| 564 | [`435f827a` → `b87240c4`][diff563] | Check bank storage and reuse for live and simulated observations, then compare the 36 Hz strong, weak and noise inputs and the two-ray trials. Both routes missed the weak zero. A faster finite bank does not establish coverage of arbitrary time-varying paths. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 560. Where does the receiver spend its time? · changes

- [`b3c7c48f` → `cdd1cb20`][d560a] Measure candidate offloads and exercise device routes on Blackwell.
- [`cdd1cb20` → `b8b4d8a8`][d560b] Extend fine search, bound its workspace and check native fallback.
- [`b8b4d8a8` → `3bbee54b`][d560c] Compare strategies for the difficult slots and identify work still on the host.
- [`3bbee54b` → `d1d3b2a7`][d560d] Retain the CPU ridge benchmark and cost breakdown and turn remaining proposals into testable steps.

#### 561. Do the speedups work at low rates? · changes

- [`d1d3b2a7` → `cbc9c79f`][d561a] Correct the dense search disagreement and check the cost of the first fix on the wider case.
- [`cbc9c79f` → `ba911bdf`][d561b] Exercise automatic routing at low rates, overlap simulation work and check the quiet tail.

#### 562. How much CPU does the GPU still need? · changes

- [`cbc9c79f` → `ba911bdf`][d561b] Separate fine-stage device work, preparation and waiting, and correct the staging cost.
- [`ba911bdf` → `435f827a`][d562b] Vary host allocation while holding the device, binary and captures fixed.

[diff560]: https://github.com/mirage335-colossus/pumpModem/compare/b3c7c48f9bca62298c4950cb459280275dbe7584...d1d3b2a75e5dca38f5d8606aeee27d6787e2c00f
[d560a]: https://github.com/mirage335-colossus/pumpModem/compare/b3c7c48f9bca62298c4950cb459280275dbe7584...cdd1cb20880e5cd1114234e60c540b11dde1d185
[d560b]: https://github.com/mirage335-colossus/pumpModem/compare/cdd1cb20880e5cd1114234e60c540b11dde1d185...b8b4d8a869f936778600b247289f11fad1e7b2e2
[d560c]: https://github.com/mirage335-colossus/pumpModem/compare/b8b4d8a869f936778600b247289f11fad1e7b2e2...3bbee54b344f6b6747125885213c981a005b5e84
[d560d]: https://github.com/mirage335-colossus/pumpModem/compare/3bbee54b344f6b6747125885213c981a005b5e84...d1d3b2a75e5dca38f5d8606aeee27d6787e2c00f
[diff561]: https://github.com/mirage335-colossus/pumpModem/compare/d1d3b2a75e5dca38f5d8606aeee27d6787e2c00f...ba911bdfed56538a57a48882347d95f8c7c872fb
[d561a]: https://github.com/mirage335-colossus/pumpModem/compare/d1d3b2a75e5dca38f5d8606aeee27d6787e2c00f...cbc9c79ff5add36c85b3f2c7eacd05846d9ee0f3
[d561b]: https://github.com/mirage335-colossus/pumpModem/compare/cbc9c79ff5add36c85b3f2c7eacd05846d9ee0f3...ba911bdfed56538a57a48882347d95f8c7c872fb
[diff562]: https://github.com/mirage335-colossus/pumpModem/compare/cbc9c79ff5add36c85b3f2c7eacd05846d9ee0f3...435f827a31e36b2b79e3d2af036ddd9d7c5f9c3c
[d562b]: https://github.com/mirage335-colossus/pumpModem/compare/ba911bdfed56538a57a48882347d95f8c7c872fb...435f827a31e36b2b79e3d2af036ddd9d7c5f9c3c
[diff563]: https://github.com/mirage335-colossus/pumpModem/compare/435f827a31e36b2b79e3d2af036ddd9d7c5f9c3c...b87240c4ecff56a0309c9597136b23dbb54d2a2c
