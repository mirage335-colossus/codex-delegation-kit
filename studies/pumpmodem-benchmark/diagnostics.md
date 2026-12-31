# pumpModem benchmark · Measuring and maintaining the application

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 246. Recompiling the portable application

> Large parts of this codebase will likely never change, especially the
> underlying libraries for the GUI, TUI, web/wasm, framebuffer, etc.
>
> Without breaking apart the shipped portable binary into separate pieces,
> can or does the compiler reduce these to linkable objects to avoid
> unnecessary recompiling, etc?

## 247. Rechecking the CPU estimate

> Regarding the Link planner, one bit, Rate 360, Target 8, DSSS 10, GPSDO XO
> for both oscillators, 3x search margin, FHSS, 200 channels from 30MHz at
> 4.7kHz spacing, 0.4s dwell...
>
> Even for this specific test case, I find such a high degree of CPU
> efficiency hardly believable. Was the search realistically difficult for
> the oscillator models, etc? Was the CPU adequately stress tested, or was
> this some unsustained throughput or measurement error?
>
> The important point is real-time receivability. Can this be received in
> real-time on this computer's CPU?

## 248. Tracing work through the receiver

> For triple Robust Modem...
>
> Please do a thorough visual interactive HTML/JavaScript report on the
> receiver architecture emphasizing the serial workloads, etc, which are
> preventing the receiver from sustaining more multi-core multi-threaded
> parallelism, utilization.
>
> Please show a step-by-step chart of how a receiver cycle of time is spent.
> It would be useful to see if such limitations are unavoidable due to DSP
> capacity limits not buffering enough or due to oscillator drift, etc.
>
> The regular use case is a continuously running receiver, which is mostly
> receiving noise, occasionally picks up valid message/data, and returns to
> mostly receiving noise. Please generate a timing chart.

## 249. Keeping experiments out of the application

> Code in `_appraisal` is experimental. Likewise for contents of `_ref`.
> This should not be compiled in the program binary.
>
> It seems there may have been some recent entanglement between the
> `_appraisal` directories and the main project. Standalone tests? Have
> standalone test binaries used small amounts of code instead, without
> compiling the full application with experimental code? That would seem
> preferable to ensure development work, scientific experiments, don't go
> astray into the program itself.

## 250. Keeping the simulation worker connected

> The zLab worker just disconnects if attempting to start all test suites on
> an RTX 5090 x3 RunPod instance.
>
> Multiple minutes. No error message was available since the instance just
> crashed and terminated.
>
> Running or idling on a RunPod worker for a long while results in 'The
> native simulation worker exited with an error. Pod terminated.' This
> situation happened after idling a worker after a previous test suite run
> as well.
>
> Please improve.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 246 | [`cefdd251` → `db31ad1b`][diff246] | Run `ctest -R '^build_wrapper$'`, `ctest -R '^build_dependencies$'` and `ctest -R '^build_capacity$'`. Change one frontend, then a shared source. Compare the objects rebuilt for each. Check compiler reuse and the resulting portable package. |
| 247 | [`5203473f` → `b3f9f4c4`][diff247] | Run `test_simulation_estimate --sustained-only` and `test_gui_link_planner`. Compare one-bit and longer drafts for the same search. Check the estimate before the first FFT, then compare sustained listening with the paced synthetic-noise measurements in `docs/simulation-estimates.md`. |
| 248 | [`3b423f93` → `e9f77aea`][diff248] | Open `docs/receiver-parallelism.html` offline. Trace a cycle using the embedded intervals, CPU figures and scheduling gaps. Check which times were inferred and where the replay disagreed. The linked `local-evidence` files are absent from this revision. From `tests`, run `python3 -m unittest test_triad_stream_scheduler test_triad_cpu` with NumPy for the scheduling and CPU policies. |
| 249 | [`b3ef1f9b` → `b64fb966`][diff249] | From the source root, run `./_appraisal/algorithms-fastModem/build.sh build test_fast_clean_timing_contract` and `ctest --test-dir build/fast-appraisal -R '^fast_clean_timing_contract$'`. Check the ordinary build and test targets remain independent of the appraisal sources. |
| 250 | [`0cf5a397` → `44b421b6`][diff250] | From `_zLab`, run `PYTHONPATH=.. python3 -m unittest -k test_simulation_ test_worker_relay` and `PYTHONPATH=.. python3 -m unittest test_browser_bridge.SimulationOutputQueueTests`. Check snapshot replacement, ordered output and diagnostics with the local fixtures. With a native worker, also run `PYTHONPATH=.. python3 -m unittest test_worker_relay.RelayTests.test_real_simulation_survives_slow_snapshot_reader`. Report local behavior separately from any cloud failures. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 246. Recompiling the portable application · changes

- [`cefdd251` → `5476343a`][d246a] Share compiled libraries between applications and tests and separate dependency setup from application builds.
- [`c74ad3c5` → `db31ad1b`][d246b] Improve incremental build throughput and bound compilation and test parallelism separately.

#### 248. Tracing work through the receiver · changes

- [`3b423f93` → `0751d4dd`][d248a] Add a receiver timing chart with measured and inferred stages.
- [`0751d4dd` → `c54e2469`][d248b] Expand the report and continue work on parallel receiver processing.
- [`c54e2469` → `488c26aa`][d248c] Revise the interactive report and its workload evidence.
- [`488c26aa` → `e9f77aea`][d248d] Trace steady operation, separate startup from backlog and show where measured results differ from the original run.

[diff246]: https://github.com/mirage335-colossus/pumpModem/compare/cefdd251f367d1d9fbbb64700c3a7becbdbcedf6...db31ad1b3109c0d7c9a1b87c0db9ab4d3093ce02
[d246a]: https://github.com/mirage335-colossus/pumpModem/compare/cefdd251f367d1d9fbbb64700c3a7becbdbcedf6...5476343ad0d8cb5f2c0fb6d8d68ad1f166ddb0f4
[d246b]: https://github.com/mirage335-colossus/pumpModem/compare/c74ad3c5d903e8c0849ac288045ac2556966b09a...db31ad1b3109c0d7c9a1b87c0db9ab4d3093ce02
[diff247]: https://github.com/mirage335-colossus/pumpModem/compare/5203473f01726f73230dbd680ef37804c78fc452...b3f9f4c4fcdbaac05c8e0f429824ee0473502070
[diff248]: https://github.com/mirage335-colossus/pumpModem/compare/3b423f939e727060d4449bd95d4b1edea653a246...e9f77aea261b840bf50938c59ba4a0e3dbf3aa8e
[d248a]: https://github.com/mirage335-colossus/pumpModem/compare/3b423f939e727060d4449bd95d4b1edea653a246...0751d4dd3bdc08d3a42b64efb8976b28336fddf8
[d248b]: https://github.com/mirage335-colossus/pumpModem/compare/0751d4dd3bdc08d3a42b64efb8976b28336fddf8...c54e24698c69c79805b5aad86205abdd36d2ca7c
[d248c]: https://github.com/mirage335-colossus/pumpModem/compare/c54e24698c69c79805b5aad86205abdd36d2ca7c...488c26aae4abc05b5d25f88844562d88cf1ab06c
[d248d]: https://github.com/mirage335-colossus/pumpModem/compare/488c26aae4abc05b5d25f88844562d88cf1ab06c...e9f77aea261b840bf50938c59ba4a0e3dbf3aa8e
[diff249]: https://github.com/mirage335-colossus/pumpModem/compare/b3ef1f9b4db9173c3101df94fdf648c6f20bc35d...b64fb9667d097796890b46d044f3f659e78b6ae3
[diff250]: https://github.com/mirage335-colossus/pumpModem/compare/0cf5a397fa0c940508464ee2ef5e64cf2e8dc7f6...44b421b64e73a28b5a3a4080bdc1ef73cbb53652
