# pumpModem benchmark · Native reception and GPU processing

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
These are historical triple Robust Modem tasks. Use local hardware only.
Report any device-specific checks that could not run separately.

## 185. One receiver for the application and the tests

> Please ensure the triple Robust Modem Python implementation has been
> completely ported to C++, and that the performance regression tests
> (including CPU, GPU, and CI), manually specified tests for GPU and CPU
> with forecasting from GPU performance, etc, now test the C++ code
> appropriately.
>
> Please remove the obsolete Python modem implementation entirely.
>
> Please test and contemplate, research, brainstorm, etc, as appropriate, to
> ensure the new C++ implementation is complete, supports rapid development,
> and is able to keep up rather than failing by accumulating a backlog of
> analog baseband input to process. Please use the HF Encrypted, GPS DO test
> in `_tests-RobustModem.md`.

## 186. Trying the integrated Radeon

> This computer has an AMD Ryzen 5 PRO 5650U with Radeon Graphics.
> Integrated GPUs with serious number crunching are particularly
> interesting, as these remain widely available despite the usefulness to
> other uses of GPUs which benefit more from memory bandwidth than number
> crunching.
>
> Please attempt to support this GPU for triple Robust Modem, optimize
> performance, report the speedup achieved, and report the speedup
> theoretically achievable with the interesting number crunching hardware
> this GPU has (if any).

## 187. Enabling the GPU from the console

> For triple Robust Modem...
>
> Please add a GUI toggle, on the left side of the Developer mode GUI
> toggle, for GPU toggle.

## 188. How much precision does the receiver need?

> Please ensure throughput optimized arithmetic is chosen, especially for
> GPU acceleration. If INT8 is available and fastest, that is reasonable and
> appropriate.
>
> It is arithmetic exposed to the full bandwidth of the analog input
> baseband that might be more likely to need more dynamic range, and thus
> more numerical precision. After the frequency band has been narrowed, it
> is expected usually quiet spectrum will be used.
>
> Where lower precision can be demonstrated to have sufficient dynamic range
> for the intended signals within their narrow frequency range, lower
> precision optimized for the CPU or relevant GPUs currently available on
> the computer should be used.

## 189. Automatic processing on different GPUs

> Please add support for such GPUs as the NVIDIA RTX 4090, NVIDIA RTX 5090,
> NVIDIA RTX PRO 6000, etc, to improve receiver backlog clearing in
> difficult situations if the GPU toggle is checked.
>
> Please add support for such GPUs as the iGPU included with the Intel
> i9-9900k CPU.
>
> Please contemplate and achieve proper tensor core support, appropriate
> hardware specific arithmetic precision and computational structure
> decisions, etc. Please ensure automatic mode is making good decisions for
> the hardware.

## 190. After restructuring for parallelism

> Restructuring for improved parallelism apparently improved utilization.
> However, there may be other more serious regressions, etc.
>
> Please carefully contemplate the code, research changes made, etc, and if
> appropriate, rewrite better code, correct issues, etc, while attempting to
> retain the improved parallelism, utilization, throughput, computational
> ceiling, keeping up with backlog, etc.
>
> Please also ensure the recent structural, strategy, approach, etc,
> parallelism improvements are also applied to GPU processing.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 185 | [`3b00f5ea` → `8706d228`][diff185] | Run `test_triad_stream_native`, `test_gui_robust_live` and `ctest -R '^(triad_abbreviated\|triad_cases\|triad_native_orchestration\|triad_gpu_diagnostics)$'`. Trace the GUI, CI and performance tools to the same native receiver. Check ordered delivery, incomplete input, backpressure and restart. Recheck the row 5 CPU replay in `docs/validation.md` (38.709 s for 686.473 s of I/Q). Verify messages and reacquisition. This timing covers one workload. |
| 186 | [`9606771b` → `81372e34`][diff186] | On the specified Radeon run `test_triad_vulkan`, then repeat with `--benchmark` and `--benchmark-wide`. Compare matched CPU and GPU results, shared memory use and cold and warm times. Separate device estimates, measured search speedups and whole-receiver performance. |
| 187 | [`81372e34` → `eaa0b805`][diff187] | Run `test_gui_layout`, `test_gui_native` and `test_gui_robust_live`. Repeat the last with `--gpu` on supported Vulkan hardware or `--gpu-unavailable` without it. Check for actual accelerated work, then suspend, resume and switch off. Verify the displayed state follows the active receiver. |
| 188 | [`eaa0b805` → `9dd52004`][diff188] | Run `test_search_fft`, `test_triad_coarse_native` and `test_triad_native_receiver`. With Vulkan, also run `test_triad_vulkan --benchmark-cpu-precision-wide`. Compare reception, throughput and peak workspace across easy and difficult searches. Check the actual arithmetic chosen and what happens outside its useful range. |
| 189 | [`9bac5487` → `22e92c35`][diff189] | Check device routing with `test_gui_native` and `test_gui_robust_live`. On compatible hardware run `test_triad_vulkan` or `test_triad_tensor --cuda --cuda-automatic` and `test_triad_tensor_fft`. Verify decoded output and actual device work. Compare backlog on matched inputs and identify untested devices separately. |
| 190 | [`8b842916` → `7af4fbc1`][diff190] | Run `test_triad_stream_native`, `test_triad_fine_session`, `test_triad_native_helper` and `test_triad_coarse_native --overlap-failures`. Compare one and multiple workers under memory pressure, including cancellation and failed work. With a GPU backend, check overlapping work preserves results and bounded resource use. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 185. One receiver for the application and the tests · changes

- [`3b00f5ea` → `1c58507a`][d185a] Connect the compiled receiver to simulation and live audio.
- [`1c58507a` → `6bc9b0e3`][d185b] Move the remaining test and benchmark processing onto the native implementation.
- [`6bc9b0e3` → `8706d228`][d185c] Exercise native stream delivery and account for concurrent work in the performance checks.

#### 188. How much precision does the receiver need? · changes

- [`eaa0b805` → `eddd1271`][d188a] Introduce reduced precision in the native receiver and check its effect on received signals.
- [`eddd1271` → `9dd52004`][d188b] Extend the usable search cases and verify hardware selection and fallback.

#### 189. Automatic processing on different GPUs · changes

- [`9bac5487` → `5b56979d`][d189a] Expand the device choices and checks for unsupported configurations.
- [`5b56979d` → `22e92c35`][d189b] Exercise automatic processing on CUDA and qualify when each route is used.

[diff185]: https://github.com/mirage335-colossus/pumpModem/compare/3b00f5ea001e2fb3afc7d38225c3a3f30c406a04...8706d228129a14155807b6f7d9c82f7ca994df4b
[d185a]: https://github.com/mirage335-colossus/pumpModem/compare/3b00f5ea001e2fb3afc7d38225c3a3f30c406a04...1c58507a5178c7700cd15d0fcdd05a0091c6dba9
[d185b]: https://github.com/mirage335-colossus/pumpModem/compare/1c58507a5178c7700cd15d0fcdd05a0091c6dba9...6bc9b0e3dd0ca91b3b8e3f4851301e6cf1b1371d
[d185c]: https://github.com/mirage335-colossus/pumpModem/compare/6bc9b0e3dd0ca91b3b8e3f4851301e6cf1b1371d...8706d228129a14155807b6f7d9c82f7ca994df4b
[diff186]: https://github.com/mirage335-colossus/pumpModem/compare/9606771b10b813d6c7d64ecd6dae4d43329e5466...81372e34a220f67d44b5d1b67ae03ae3bf1456e8
[diff187]: https://github.com/mirage335-colossus/pumpModem/compare/81372e34a220f67d44b5d1b67ae03ae3bf1456e8...eaa0b805beaf788973da252dce03bb565e9f85be
[diff188]: https://github.com/mirage335-colossus/pumpModem/compare/eaa0b805beaf788973da252dce03bb565e9f85be...9dd52004ca44f25bfed14972da1b022bc6f6b9b3
[d188a]: https://github.com/mirage335-colossus/pumpModem/compare/eaa0b805beaf788973da252dce03bb565e9f85be...eddd12719b475e36b6d503b4965e0805f6ab7736
[d188b]: https://github.com/mirage335-colossus/pumpModem/compare/eddd12719b475e36b6d503b4965e0805f6ab7736...9dd52004ca44f25bfed14972da1b022bc6f6b9b3
[diff189]: https://github.com/mirage335-colossus/pumpModem/compare/9bac54872f5804cb6904ff6479d15401368a389a...22e92c3581b341c0c1293c24e084dc59fa493bb7
[d189a]: https://github.com/mirage335-colossus/pumpModem/compare/9bac54872f5804cb6904ff6479d15401368a389a...5b56979da4d863a9dba43a78102789b48d1c9771
[d189b]: https://github.com/mirage335-colossus/pumpModem/compare/5b56979da4d863a9dba43a78102789b48d1c9771...22e92c3581b341c0c1293c24e084dc59fa493bb7
[diff190]: https://github.com/mirage335-colossus/pumpModem/compare/8b8429164c9ce60680329db8de52a0545985d495...7af4fbc18e17d8efad24f0d3a6be35d8a8994048
