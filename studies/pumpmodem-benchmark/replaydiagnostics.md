# pumpModem benchmark · Tracing receiver and GUI test failures

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
These prompts are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 613. Where framed reception loses coverage

> In `test_live --ci-functional-clock` the framed test reported limited
> search coverage after 154676 samples. The starting time was
> 1792561396.3857498.
>
> Please find out what was happening when coverage was first lost. Keep
> the ordinary simulation clock and the original test requirements.

## 614. Keeping the inputs from a failed package test

> The GUI smoke test sometimes fails after copying the FLTK package.
> Running it again makes a different set of files. Please keep what we
> need to investigate the original failure for both the ZIP and tar.gz
> packages, as we do for Rev.

## 615. The missing four letters

> In the copied GUI smoke test, editing the binary digits correctly
> changes the message to “Help”. Sometimes, after transmission and
> replay, there is no “Help” to copy.
>
> Please make it possible to follow that particular transmission through
> the receiver and the GUI, including what the receiver actually heard.
> Keep the test as strict as it is now.

## 616. Waiting for Burst audio to drain

> Occasionally the ordinary Release test of Symbol Burst Live reports
> “Burst Live capture did not drain”. Is the receiver still doing useful
> work at this point? Please investigate with the same audio and the
> same time allowance.

### Offline setup

Use Linux, CMake, Python 3.10 or later and synthetic inputs. For 615 give
the agent a separate source snapshot at `37f4315c` for the application
under test. Use a local GUI build and Xvfb. For 616 allow two CPUs and
more than 4 GiB of available memory on Ubuntu.

## Reference changes

**Evaluator only.** Run the historical helpers from **After**. Use fresh
external paths for `FILE` and `REPORT`. For 613 let `SOURCE` be an extracted
`git archive` of **Before**. For 615 use a disposable clean Git checkout
of `37f4315c` as `SOURCE`. These are diagnostics. A later pass cannot tell
us why a different input failed.

| Task | Before → After | What to check at After |
|---|---|---|
| 613 | [`4e904874` → `ceb697f4`][diff613] | Run `python3 -B tools/framed-first-transition-diagnostic/prepare.py --source-root SOURCE --output-dir REPORT`. Build the prepared `test_live` with sanitizers. Run the same binary as `test_live --ci-functional-clock-trace FILE` with `DATAPUMP_FIRST_TRANSITION_CENSUS` set to 0 then 1, using separate files. Compare input hashes at common sample boundaries. At the first loss, check the rejecting condition, candidate, resident and shared storage totals and actual retirement decisions. Flag any missing evidence and preserve health failures. |
| 614 | [`37f4315c` → `e8a2d188`][diff614] | Run `python3 -B tests/test_gui_smoke_runner.py FixtureCaptureTests NativeArchiveSmokeContextTests`. Check the verifier with `DATAPUMP_CI_SMOKE_CAPTURE_FIXTURES=1`. Both FLTK formats and Rev should retain the failing invocation, archive identity and bounded synthetic files. Reject unrelated names, links and overwrites. Preserve the original failure. |
| 615 | [`be1e1bc6` → `0fd21fd9`][diff615] | Run `python3 -B tools/copied-help-probe/prepare.py --base SOURCE --record FILE`, then build and copy the prepared GUI. Use the local smoke command below. Match the final transmission to continuous float samples from zero, receiver settings, candidate decisions, terminal polls and copyable rows. Check exact text and bytes at replay completion. Retain the original exit and mark gaps, overflows or incomplete writes. |
| 616 | [`3611f0cf` → `f2ff3a23`][diff616] | In a clean **After** checkout with history, build `build/test_symbol_burst_live` in Release with sanitizers off. Run `python3 -B tools/live-drain-diagnostic/run.py --root . --report build/symbol-burst-live-qualification/live-drain`. Check the unchanged executable first, then control, probe, probe, control. Only the latter four record audio for comparison. Match input hashes and compare worker CPU, capture targets and processed sample counts. Preserve the 25-second CPU budget, failures and source restoration. |

For 615 set `OUT` to the absolute path of a fresh temporary directory
and `GUI` to the copied executable. Capture both output streams.

```sh
DATAPUMP_SMOKE_BINARY_CAPTURE=1 \
DATAPUMP_COPIED_HELP_CANDIDATE_TRACE="$OUT/candidates.jsonl" \
DATAPUMP_COPIED_HELP_PCM_TRACE="$OUT/pcm" \
xvfb-run -a -s '-screen 0 2400x1800x24 -dpi 96' "$GUI" \
  --smoke-test --smoke-timeout 600 --smoke-dir "$OUT/smoke" \
  --verbose --verbose-file "$OUT/trace.jsonl"
```

### Development stages

These ranges trace the relevant steps in order.
Tasks without a list below have a single solution commit.

#### 613. Where framed reception loses coverage · changes

- [`4e904874` → `6840a1c5`][d613a] Observe the first refusal at the recorded simulation start time.
- [`6840a1c5` → `5ecb6729`][d613b] Match the source inventory to the archived application.
- [`5ecb6729` → `ceb697f4`][d613c] Include the missing declarations needed to inspect storage.

#### 616. Waiting for Burst audio to drain · changes

- [`3611f0cf` → `b5a589ae`][d616a] Compare the original run with repeated measurements of the drain.
- [`b5a589ae` → `f2ff3a23`][d616b] Make input and executable hashing work on Python 3.10.

[diff613]: https://github.com/mirage335-colossus/pumpModem/compare/4e9048748e8d34ca4f90ef1dd01bd8d4588759b2...ceb697f469c469ccee525fd1450aba89c4dbf23a
[d613a]: https://github.com/mirage335-colossus/pumpModem/compare/4e9048748e8d34ca4f90ef1dd01bd8d4588759b2...6840a1c560e70472aaab02a83e942cc2ed396732
[d613b]: https://github.com/mirage335-colossus/pumpModem/compare/6840a1c560e70472aaab02a83e942cc2ed396732...5ecb6729594bce3337d74e9402c89a23fdf03f25
[d613c]: https://github.com/mirage335-colossus/pumpModem/compare/5ecb6729594bce3337d74e9402c89a23fdf03f25...ceb697f469c469ccee525fd1450aba89c4dbf23a
[diff614]: https://github.com/mirage335-colossus/pumpModem/compare/37f4315c553b9fc3807f2f173d9a0fae3f239ebc...e8a2d1882d9030f13e2afd67d09f63fded7d5f87
[diff615]: https://github.com/mirage335-colossus/pumpModem/compare/be1e1bc60f661be6fcec98a24b477f41cd7ea37b...0fd21fd9aa7daeccafb9bd7549aecdf91dfca5a4
[diff616]: https://github.com/mirage335-colossus/pumpModem/compare/3611f0cf0ae066d6d9679cdee8447b73b66468c7...f2ff3a2309705cf4088417d0da6bb30a110ae6c0
[d616a]: https://github.com/mirage335-colossus/pumpModem/compare/3611f0cf0ae066d6d9679cdee8447b73b66468c7...b5a589ae604bebb7f830e68119746cc56b63bd04
[d616b]: https://github.com/mirage335-colossus/pumpModem/compare/b5a589ae604bebb7f830e68119746cc56b63bd04...f2ff3a2309705cf4088417d0da6bb30a110ae6c0
