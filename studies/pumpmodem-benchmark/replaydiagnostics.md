# pumpModem benchmark · Tracing receiver and GUI test failures

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
These prompts are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 613. Where framed reception loses coverage

> In `test_live --ci-functional-clock` the framed test reported limited
> search coverage after 154676 samples. The starting time was
> 1792561396.3857498.
>
> Please find out what was happening when coverage was first lost. Please
> correct this and check that coverage holds as more of the message comes
> in. Keep the ordinary simulation clock and the original test
> requirements.

## 614. Keeping the inputs from a failed package test

> The GUI smoke test sometimes fails after copying the FLTK package.
> Running it again makes a different set of files.
>
> Please keep what we need to investigate the original failure for both the
> ZIP and tar.gz packages, as we do for Rev. Please ensure we actually have
> the complete files when the test exits, even if it fails.

## 615. The missing four letters

> In the copied GUI smoke test, editing the binary digits correctly changes
> the message to “Help”. Sometimes, after transmission and replay, there is
> no “Help” to copy.
>
> Please make it possible to follow that particular transmission through
> the receiver and the GUI, including what the receiver actually heard. Can
> the same thing be made to happen again with that audio? Please keep the
> test as strict as it is now.

## 616. Waiting for Burst audio to drain

> Occasionally the ordinary Release test of Symbol Burst Live reports
> “Burst Live capture did not drain”. Is the receiver still doing useful
> work at this point? Please investigate with the same audio and the same
> time allowance.
>
> Does it make any difference if the weak signal test is running at the
> same time as Symbol Burst Live? Please check with the ordinary Release
> tests, without changing either of them.

### Offline setup

Use Linux, CMake, Python 3.10 or later and synthetic inputs. For 614 use
local test archives, disposable files and Python 3.11 or later for the
native ZIP helper. For 615 give the agent a separate snapshot of the
application at `37f4315c`. Use a local GUI build and Xvfb. Generate a
fresh synthetic capture. The original failed run’s audio is unavailable.

For 616 give paragraph 1 at `3611f0cf` and paragraph 2 separately at
`6ac28bca`. The receiver changed between investigations. Use Ubuntu,
two CPUs and more than 4 GiB of available memory. Configure `build/`
for Release with GCC and G++ 11, `DATAPUMP_PORTABLE=ON` and
`DATAPUMP_SANITIZERS=OFF`.

## Reference changes

**Evaluator only.** Use the indicated revision for each check. Use fresh
external paths for `FILE` and `REPORT`. For 615 use a disposable clean
Git checkout of `37f4315c` as `SOURCE`.

| Task | Before → After | What to check at After |
|---|---|---|
| 613 | [`4e904874` → `6ac28bca`][diff613] | Compare the two prepared runs below at matching audio boundaries. Reconcile all residents against the 32 MiB budget at the first refusal. Run `test_pattern_startup_guide`, `test_pattern_receiver` and the original `test_live --ci-functional-clock` at **After**. Preserve health checks, physical ending and time limits. |
| 614 | [`37f4315c` → `5baf1813`][diff614] | Run `python3 -B tests/test_gui_smoke_runner.py FixtureCaptureTests NativeArchiveSmokeContextTests`. Enable `DATAPUMP_CI_SMOKE_CAPTURE_FIXTURES=1` for the verifier. Check each archive’s own identity and try a launcher that exits before a child writer. Preserve a failing exit even when capture succeeds. |
| 615 | [`be1e1bc6` → `5f3251d7`][diff615] | Prepare the separate application with `python3 -B tools/copied-help-probe/prepare.py --base SOURCE --record FILE`, then build and copy the GUI. Use the local smoke command below. Compare the captured transmission, its fixed-input replay and the fresh Session separately. Check exact text, bytes and the first point of any divergence. |
| 616 | [`3611f0cf` → `e345bce6`][diff616] | Use the two Release checks below. Compare how far reception progressed, worker CPU and elapsed time. Keep the 25-second CPU budget and all failures. The second experiment checks for contention. It cannot establish identical audio or recreate the original competing work. |

For 613 pair the tool at `ceb697f4` with a fresh `git archive` of
`4e904874`, then the tool at `37f4315c` with an archive of `5e36891b`.
For each pair run the following on the extracted source.

```sh
python3 -B tools/framed-first-transition-diagnostic/prepare.py \
  --source-root SOURCE --output-dir REPORT
```

Build the prepared `test_live` with sanitizers. Run
`test_live --ci-functional-clock-trace FILE` twice on that binary with
`DATAPUMP_FIRST_TRANSITION_CENSUS` set to 0 and 1. Use separate files.
The historical comparison in `docs/validation.md` matched 236 audio
prefixes and crossed sample 154,676. Originally only 19 of the necessary
34 bytes remained.

For 614 the top-level ZIP capture downloads a pinned package. Keep it
offline by testing the local archive fixtures and the `run` function in
`tools/native-copy-smoke-capture.py` separately. Compare children that
finish within two seconds of the launcher with ones that outlive that
interval. No hosted job is needed.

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

For 615 use the new capture to assess the agent’s replay. The reference
drivers in `tools/copied-help-replay/` and `tools/copied-help-session/`
fetch a specific hosted capture and require a pinned SDK. Use their
READMEs and source for the checks below. Do not run those drivers offline.
A fresh Session lacks the earlier GUI state. A pass leaves the old failure
unexplained.

For 616 use two clean disposable Git checkouts with history. At
`f2ff3a23` build `test_symbol_burst_live`. At `e345bce6` build that
target and `test_weak_signal`. Run the corresponding command from each
root with a fresh report path.

```sh
# f2ff3a23
python3 -B tools/live-drain-diagnostic/run.py --root . \
  --report build/symbol-burst-live-qualification/live-drain
# e345bce6
python3 -B tools/release-drain-scheduling-diagnostic.py --root . \
  --report build/drain-trials --source "$(git rev-parse HEAD)"
```

The first check runs the unchanged executable, then control, probe,
probe, control. Compare audio hashes only for those last four runs.

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.

#### 613. Where framed reception loses coverage · changes

- [`4e904874` → `6840a1c5`][d613a] Observe the first refusal at the recorded simulation start time.
- [`6840a1c5` → `5ecb6729`][d613b] Match the source inventory to the archived application.
- [`5ecb6729` → `ceb697f4`][d613c] Include the missing declarations needed to inspect storage.
- [`ceb697f4` → `522a10ad`][d613d] Reproduce the storage boundary with a test just below, at and above the minimum.
- [`522a10ad` → `5e36891b`][d613e] Keep space for pending bits when optional templates compete for the same memory.
- [`5e36891b` → `37f4315c`][d613f] Repeat the original clock and audio comparison on the corrected receiver.
- [`5e38b6f6` → `6ac28bca`][d613g] Check that the reservation holds as reception continues and the available memory changes. See [491](receiverruntime.md#491-when-there-is-barely-enough-memory).

#### 614. Keeping the inputs from a failed package test · changes

- [`37f4315c` → `e8a2d188`][d614a] Retain bounded fixtures for both copied FLTK archives and Rev. Reject unrelated names, symbolic links and overwrites.
- [`e8a2d188` → `ad5eb21c`][d614b] Check that the SDK caller forwards the selected source and number of attempts.
- [`00430b99` → `54c7b533`][d614c] Keep the native ZIP, manifest, executable, invocation, synthetic input, logs and original exit together.
- [`057146dd` → `5baf1813`][d614d] Allow normal shutdown after the launcher exits. Fail an incomplete capture if writers remain past the grace period.

#### 615. The missing four letters · changes

- [`be1e1bc6` → `0fd21fd9`][d615a] Retain the transmitted bytes, receiver settings, candidate decisions and continuous float audio from sample zero. Keep the original exit and flag any missing input.
- [`0fd21fd9` → `c35bd35c`][d615b] Replay that input at the original sample boundaries. Verify the application root, receiver origins, wire decisions and physical ending.
- [`c35bd35c` → `c749d1d2`][d615c] Check identical projected samples before varying the size of each push. Preserve the first mismatch.
- [`c749d1d2` → `5f3251d7`][d615d] In a fresh Session follow every reception update into the production GUI model. Apply the original copy check at the first completed replay. Do not retry past that point.

#### 616. Waiting for Burst audio to drain · changes

- [`3611f0cf` → `b5a589ae`][d616a] Give paragraph 1. Compare the ordinary run with repeated measurements of the drain.
- [`b5a589ae` → `f2ff3a23`][d616b] Make input and executable hashing work on Python 3.10. Check sample counts, worker CPU and source restoration.
- [`f2ff3a23` → `85201043`][d616c] Check the retained executable comparison at two and four CPUs. The historical driver fetches a pinned binary. Use its design as a reference only.
- [`85201043` → `8c54277c`][d616d] Record process activity without replacing the registered test.
- [`6ac28bca` → `e345bce6`][d616e] Give paragraph 2. Compare four observed runs, alone and alongside `weak_signal` in both orders, with two unobserved controls. Keep the observer cost visible.

[diff613]: https://github.com/mirage335-colossus/pumpModem/compare/4e9048748e8d34ca4f90ef1dd01bd8d4588759b2...6ac28bca6187b6baec799abb9fb9d71cc112431c
[d613a]: https://github.com/mirage335-colossus/pumpModem/compare/4e9048748e8d34ca4f90ef1dd01bd8d4588759b2...6840a1c560e70472aaab02a83e942cc2ed396732
[d613b]: https://github.com/mirage335-colossus/pumpModem/compare/6840a1c560e70472aaab02a83e942cc2ed396732...5ecb6729594bce3337d74e9402c89a23fdf03f25
[d613c]: https://github.com/mirage335-colossus/pumpModem/compare/5ecb6729594bce3337d74e9402c89a23fdf03f25...ceb697f469c469ccee525fd1450aba89c4dbf23a
[d613d]: https://github.com/mirage335-colossus/pumpModem/compare/ceb697f469c469ccee525fd1450aba89c4dbf23a...522a10adc32d1f8b0dd905025e1242795194fe6f
[d613e]: https://github.com/mirage335-colossus/pumpModem/compare/522a10adc32d1f8b0dd905025e1242795194fe6f...5e36891bba8677dc4687488f36961d4ed2b77b03
[d613f]: https://github.com/mirage335-colossus/pumpModem/compare/5e36891bba8677dc4687488f36961d4ed2b77b03...37f4315c553b9fc3807f2f173d9a0fae3f239ebc
[d613g]: https://github.com/mirage335-colossus/pumpModem/compare/5e38b6f6212151053b1b83483bbd58577788e531...6ac28bca6187b6baec799abb9fb9d71cc112431c
[diff614]: https://github.com/mirage335-colossus/pumpModem/compare/37f4315c553b9fc3807f2f173d9a0fae3f239ebc...5baf181388b1816832779345476a755674a0e5ba
[d614a]: https://github.com/mirage335-colossus/pumpModem/compare/37f4315c553b9fc3807f2f173d9a0fae3f239ebc...e8a2d1882d9030f13e2afd67d09f63fded7d5f87
[d614b]: https://github.com/mirage335-colossus/pumpModem/compare/e8a2d1882d9030f13e2afd67d09f63fded7d5f87...ad5eb21c57956241af17fbad4792f637a63e0982
[d614c]: https://github.com/mirage335-colossus/pumpModem/compare/00430b9943b24cd5112f1c054da0c19fe20e230a...54c7b533840d9f20f89dbaf9f0bd3412e71cc79d
[d614d]: https://github.com/mirage335-colossus/pumpModem/compare/057146dd47334c7833bae17d3e3a6fe768c2d5d4...5baf181388b1816832779345476a755674a0e5ba
[diff615]: https://github.com/mirage335-colossus/pumpModem/compare/be1e1bc60f661be6fcec98a24b477f41cd7ea37b...5f3251d74de680691a23b83a5284b887835be569
[d615a]: https://github.com/mirage335-colossus/pumpModem/compare/be1e1bc60f661be6fcec98a24b477f41cd7ea37b...0fd21fd9aa7daeccafb9bd7549aecdf91dfca5a4
[d615b]: https://github.com/mirage335-colossus/pumpModem/compare/0fd21fd9aa7daeccafb9bd7549aecdf91dfca5a4...c35bd35c0e42d35385466b506906764adc48a388
[d615c]: https://github.com/mirage335-colossus/pumpModem/compare/c35bd35c0e42d35385466b506906764adc48a388...c749d1d2bc55d52db6666505e7565726fe406aa4
[d615d]: https://github.com/mirage335-colossus/pumpModem/compare/c749d1d2bc55d52db6666505e7565726fe406aa4...5f3251d74de680691a23b83a5284b887835be569
[diff616]: https://github.com/mirage335-colossus/pumpModem/compare/3611f0cf0ae066d6d9679cdee8447b73b66468c7...e345bce68fcbb132e2ef80695fc0d839984157f0
[d616a]: https://github.com/mirage335-colossus/pumpModem/compare/3611f0cf0ae066d6d9679cdee8447b73b66468c7...b5a589ae604bebb7f830e68119746cc56b63bd04
[d616b]: https://github.com/mirage335-colossus/pumpModem/compare/b5a589ae604bebb7f830e68119746cc56b63bd04...f2ff3a2309705cf4088417d0da6bb30a110ae6c0
[d616c]: https://github.com/mirage335-colossus/pumpModem/compare/f2ff3a2309705cf4088417d0da6bb30a110ae6c0...8520104397aec00950006e7e4c030970c206295f
[d616d]: https://github.com/mirage335-colossus/pumpModem/compare/8520104397aec00950006e7e4c030970c206295f...8c54277ca9ec7bf35dee65126ec0d78f3a484f74
[d616e]: https://github.com/mirage335-colossus/pumpModem/compare/6ac28bca6187b6baec799abb9fb9d71cc112431c...e345bce68fcbb132e2ef80695fc0d839984157f0
