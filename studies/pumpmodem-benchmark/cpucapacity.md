# pumpModem benchmark · CPU capacity and a continuous receiver

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 574. Can a GPU forecast local CPU performance?

> For triple Robust Modem... Please ensure GPU testing can accurately and
> very rapidly estimate the throughput on the manually specified tests for
> the CPU on this computer.
>
> These manually specified tests are intended to represent what the local
> CPU can do. All local cores/threads should be used, CPU utilization
> should be kept high, and extrapolation from fast GPU experiments to
> multiply by narrow sustained utilization and computation tests on the
> local CPU may be used.

## 575. Which threads should the receiver use?

> Regarding triple Robust Modem...
>
> By default the receiver should use all available hardware threads, to
> ensure all available resources in case of other CPUs, slightly different
> algorithmic situations, etc, are used to keep up with the received analog
> backlog, etc.
>
> Please ensure it is sufficiently prominently documented regarding thermal
> power limits, etc. To use less threads due to temporary or minor effects,
> while less thermally limited computers would still benefit, or while this
> computer itself may benefit from more threads in other unpredictable
> situations, would be a serious regression.

## 576. Can one busy receiver use the whole machine?

> The regular use case is a continuously running receiver, which is mostly
> receiving noise, occasionally picks up valid message/data, and returns to
> mostly receiving noise. And it is important that hardware threads that
> could be used to keep up with the backlog, are used.
>
> Latency is not critical for Robust Modem. Please brainstorm, research,
> contemplate, etc, solutions, drastic if needed, to greatly improve
> performance by greatly improving utilization.
>
> Please do one short sustained test of the final implementation, with
> sufficient same-stream backlog and startup reported separately.

### Offline setup

Use Linux, the historical numerical Python environment and local fixtures.
For 574 simulate the provider. Supply just the synthetic timing samples
and work counters from the acquisition and fine-work cases in
`tests/test_triad_gpu_cpu_forecast.py` at **After**. Withhold assertions.
For 576 use one continuous input from the manual list with
enough queued work to measure service after startup. The historical timing
report is for comparison. A new run need not match that host’s CPU count.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 574 | [`28f08825` → `58d7d8ea`][diff574] | Run `python3 -B tests/test_triad_gpu_cpu_forecast.py` and `python3 -B tests/test_triad_gpu_workload.py`. Try incomplete frequency coverage, a changed implementation, missing local timings and a holdout outside the prediction. A fast device measurement by itself cannot establish local capacity. |
| 575 | [`345e8d70` → `b6f961bc`][diff575] | Run `python3 -B tests/test_triad_manual_confirmation.py`. Try different pilot and measured worker counts, a missing field, an invalid count and a functional run with its own allocation. Check the default against OS limits and the scaling results in `docs/validation.md`. |
| 576 | [`0751d4dd` → `e9f77aea`][diff576] | Run `python3 -B tests/test_triad_slot_executor.py` and `python3 -B tests/test_triad_stream_receiver.py`. Reconcile ordered windows, scored quiet, continued listening and memory with the final 49-window observation. Full occupancy remained unproven and the post-run input digest was missing. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 574. Can a GPU forecast local CPU performance? · changes

- [`28f08825` → `3fb65026`][d574a] Combine measured GPU work with local CPU calibration.
- [`3fb65026` → `345e8d70`][d574b] Check scope, reusable evidence and local fallback.
- [`247b7202` → `3b423f93`][d574c] Keep the prediction in step with the changed receiver and workload accounting.
- [`0751d4dd` → `c54e2469`][d574d] Preserve missing work and uncertainty when comparing parallel alternatives.
- [`488c26aa` → `58d7d8ea`][d574e] Check whether the local and GPU measurements still apply after the receiver changes.

#### 576. Can one busy receiver use the whole machine? · changes

- [`0751d4dd` → `c54e2469`][d574d] Measure continuous service while restructuring work across receiver stages.
- [`488c26aa` → `58d7d8ea`][d574e] Share the input, overlap work and retain ordered decisions and bounded workspace.
- [`58d7d8ea` → `e9f77aea`][d576c] Repeat the sustained measurement on the final shared-input implementation.

[diff574]: https://github.com/mirage335-colossus/pumpModem/compare/28f08825670b76472628b50d98cd648a87aa62e4...58d7d8eaa411e223b0cc71003aa3d8c4cb1f4a06
[d574a]: https://github.com/mirage335-colossus/pumpModem/compare/28f08825670b76472628b50d98cd648a87aa62e4...3fb65026fe21c9f1793687747f3c71c4282a4b6d
[d574b]: https://github.com/mirage335-colossus/pumpModem/compare/3fb65026fe21c9f1793687747f3c71c4282a4b6d...345e8d70f5616d5856d913bb042a06433aa97049
[d574c]: https://github.com/mirage335-colossus/pumpModem/compare/247b7202520d32e4b239fdaa770fbbb8a42d210e...3b423f939e727060d4449bd95d4b1edea653a246
[d574d]: https://github.com/mirage335-colossus/pumpModem/compare/0751d4dd3bdc08d3a42b64efb8976b28336fddf8...c54e24698c69c79805b5aad86205abdd36d2ca7c
[d574e]: https://github.com/mirage335-colossus/pumpModem/compare/488c26aae4abc05b5d25f88844562d88cf1ab06c...58d7d8eaa411e223b0cc71003aa3d8c4cb1f4a06
[diff575]: https://github.com/mirage335-colossus/pumpModem/compare/345e8d70f5616d5856d913bb042a06433aa97049...b6f961bc499667234807190fb95e0d995b2e59ba
[diff576]: https://github.com/mirage335-colossus/pumpModem/compare/0751d4dd3bdc08d3a42b64efb8976b28336fddf8...e9f77aea261b840bf50938c59ba4a0e3dbf3aa8e
[d576c]: https://github.com/mirage335-colossus/pumpModem/compare/58d7d8eaa411e223b0cc71003aa3d8c4cb1f4a06...e9f77aea261b840bf50938c59ba4a0e3dbf3aa8e
