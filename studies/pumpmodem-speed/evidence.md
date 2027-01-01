# Evidence for the speed review

The [decision](README.md) uses an implementation pilot, a diagnostic stress case and a retrospective. The exercises used exports from local Git objects to exclude unrelated edits in the active pumpModem checkout. The [retrospective timing analysis](timing.md) used recorded tool events and existing local build and test logs. The delegation kit started clean at `172e44966c8138b59a019ab7a990586aedefa0ee`. This is a local review. No historical patch was offered for integration.

## Pilot design and timing

The [protocol](protocol.md) was written before dispatch. Each worker received the quoted benchmark request, an exclusive archive, instructions to implement and test offline and the same eight-minute allowance. Each scout received the prompt and another pristine copy. Agents were told to stay in their assigned tree. These were cooperative boundaries. Archive directories had no Git history of their own, but some Git commands discovered the enclosing kit checkout. Its status and diff checks cannot establish a clean exercise patch. No later pumpModem history or answer was supplied. I compared source bytes directly against preserved originals. The scope was local fixtures, without application release qualification or hosted jobs.

The host recorded GPT-6 Luna high for the workers and scouts, GPT-6.1 Sol ultra for engineering review and the native case owner, and GPT-6.3 Astra ultra for the main chat. The protocol's primary clock used actual command outputs of `date -u +%s`. The second clock uses the host's whole turn start and end fields, including report preparation. Epoch endpoints below subtract 1,798,780,000 seconds. Intervals are start inclusive and end exclusive.

| Attempt | Worker commands | Scout commands | Worker turns | Scout turn | First dispatch through last return | Sum of turn lengths |
|---|---|---|---|---|---:|---:|
| A1 | 40–100 | — | 32–108 | — | 76 s | 76 s |
| A2 | 58–155 | 51–75 | 40–48, 53–172 | 46–80 | 132 s | 161 s |
| B2 | 79–202 | — | 74–212 | — | 138 s | 138 s |
| B1 | 64–184 | 70–100 | 60–209 | 67–110 | 149 s | 192 s |
| C1 | 85–201 | — | 81–205 | — | 124 s | 124 s |
| C2 | 96–198 | 101–132 | 92–215 | 98–137 | 123 s | 162 s |

A2 paused before execution because its fresh context lacked confirmation of the standing permission for the role. The coordinator provided that existing permission and resumed the same assignment. Both later pairs received the context up front. Subtracting even the entire 13 s from first dispatch to resumption still leaves A2 slower. Workers and scouts were dispatched seconds apart. Scout intervals overlapped the relevant workers. A message being sent does not prove how much of it the worker used. No isolation from shared machine or service load was attempted. The same-case arms shared an environment and ran close together.

For a **counterfactual** that requires both pieces of work, holding their durations fixed, serial worker then scout (or the reverse) costs 161, 192 and 162 participant-seconds. Actual elapsed spans were 132, 149 and 123 seconds. Overlap hid 29, 43 and 39 seconds, respectively. Summed across the three scenarios this is 111 of 515 seconds, or 22%. This compares to an artificial barrier. The actual unassisted spans were 76, 138 and 124 seconds. Overlapping extra work and accelerating accepted delivery are separate claims.

The grader's two turns took 115 and 18 seconds for all six candidates together. The second considered a new counterexample. The evaluator's investigation, resource contention, initial and completion reviews, research and possible later repair cannot be apportioned to the arms. No token, quota, API price or discarded-work estimate was inferred from seconds. The [weekly usage cost index](../../policy.md#weekly-usage-cost) is a unitless user estimate. It gives Luna 0.1, Terra 1, Sol about 10 and Astra about 20. It is uncalibrated for these attempts. No tenfold allocation baseline or attributable allowance change was available.

## What each pair actually exercised

Debian 13, Python 3.13.5, CTest 3.31.6 and GCC 14.2.0. Before exports used `git archive` at the commits in the benchmark links. The hashes below cover sorted, NUL-delimited regular-file paths fed to `sha256sum`, then the resulting listing fed to `sha256sum`, from each export root. All initial worker, scout and evaluator copies agreed within each row. The hash itself does not cover modes or symlinks.

| Case | Starting file-list SHA-256 |
|---|---|
| 414 | `c5757d5a52ea75ab1f2bb4aa5b5afdd723ebf631b8f9ee6798d2c7447d0aa6a8` |
| 481 | `4ac87589e553853224cb7c458b834b6cbe51ec4ff0dd8f365b81c7fc729a1bed` |
| 484 | `65ccb98af013e1343430e38625f1f9742fe21591b93520fd69bdb959219eca2f` |

An initial reduced evaluation directory omitted toolchains, headers and workflow files. Even the references had setup errors. I excluded those comparisons, retained the logs locally and repeated the checks using full trees. For cross-checks I overlaid the historical test file on a separate copy containing the candidate behavior, keeping each candidate's own suite intact. Reference controls used the full matching After tree. Later internal fields and unrelated changes in the historical suites caused errors on older trees. The grades below rely on relevant behavior, including checks independent of those fields.

### 414 · reconstructed

The scout ranked file-symlink resolution first, then physical paths, non-Bash invocations and a stubbed CMake check. Both workers changed `build.sh` and added an external-link test in `tests/test_build_wrapper.py`. A1 also left a dangling scratch link in its isolated tree. A2 handled chained links and added a lookup through PATH.

* Ran `python3 tests/manual_shell_compatibility.py` from After with `DATAPUMP_TEST_SHELL` set separately to Dash and Bash. All four variants passed 53 checks per shell. The wrapper suite passed 56 tests on Before and After and 57 for each candidate under each environment setting. The manual suite explicitly selects the shell. The wrapper suite also exercises its normal shebang. A separate tab between a mock compiler and its matching cached argument passed on both shells for all four.
* The manual test's source alias is a directory symlink. The prompt asks about the script itself. In the existing mock fixture I linked an external filename containing spaces to the relative path of the actual script, invoked it under each shell with `--cli`, and checked CMake's `-S` value. Before and After both returned zero with the wrong source directory. A1 and A2 selected the actual tree. Exit status alone would give false reassurance.
* With `PATH=/bin:/usr/bin`, both `dash build.sh --help` and `bash build.sh --help` exited 2 only on A2. All four passed with `./build.sh`. A2 assumed that a script opened directly by the shell must be discoverable via `command -v`. Independent grading initially accepted both, then rejected A2 after reproducing the regression. This follow-on counterexample was not predeclared as a specific test. It applies the original portability and reliability criterion. Even granting A2 a pass would leave it slower.

### 481 · remixed

The scout flagged workflow scope, artifact availability, setup failures and the existing summary writer. B1 added counts, missing results and bounded failure output. B2 listed selected and observed names in the step summary. B1 repaired an initial failure where assertion text was in system output. Both passed their 30 tests. The reference passed 36. The candidate and reference commands used `python3 -m unittest discover -s tests -p test_ci_tests.py`.

Using each actual `tools/run-ci-tests.py`, I ran a temporary two-case CTest inventory in core scope with two jobs and instrumented mode. One case declared skip code 77 and returned it. Its companion first passed, then failed with code 3. Both candidates and Before returned failure for both scenarios. Neither candidate retained the raw listing or exact CTest code. After reported success with a visible omission for the first run and failure for the second, with raw codes 0 and 8 and an inventory sidecar. The candidates did preserve real failures. No live GitHub run was inspected or diagnosed.

### 484 · reconstructed

The scout proposed comparing actual load and checking native serialization. Both candidates set `RUN_SERIAL` on `gui_timing_advice`. Their CMake metadata checks passed. C1 also tried an invalid test group, hit a read-only compiler cache, then stopped a wide rebuild before assertions. C2 did not run a GUI executable. Both passed the 16 existing CI runner checks. After passed 54. The [CTest property](https://cmake.org/cmake/help/latest/prop_test/RUN_SERIAL.html) isolates the marked test. A synthetic test missing that property cannot refute the patch.

I repeated the runner exercise with candidate-specific serial registration. An ordinary job slept 250 ms, touched a completion marker, then succeeded or exited 3. Each GUI stub recorded whether ordinary work and advice had finished when it started. In both candidates advice waited for ordinary work, but both `gui_controller` and `gui_application` started before the ordinary completion marker. After ordered ordinary work, advice, then the pair. Every variant continued to the GUI cases and returned failure when failure was injected. The matching After suite also exercises a barrier between the GUI peers. These are scheduling checks with local stubs, not live GUI performance measurements.

## Additional search for contrary tests

After grading, I froze a [second, separate exercise](challenge.md) and dispatched fresh scouts with the original prompts and untouched copies. None proposed the specific regression checks above. A suggested an external symlink with `--help`, which can exit before the faulty source selection. B suggested reconciling selections and JUnit but missed the exact listing, return code and declared skip case. C covered cross-invocation load and warning thresholds but missed the two related GUI tests. The host recorded 29, 48 and 49 seconds respectively. C reported a last timestamp after its host turn had already ended, with no corresponding final clock command. I excluded that self-report. These exploratory misses give no estimate of general scout recall.

## 492 · reconstructed, exploratory native case

This separate [receiver task](../pumpmodem-benchmark/receiverruntime.md#492-the-same-recording-on-four-workers) used fresh exports of `ad5eb21c`. It was added to challenge the pilot's concentration on build and CI tooling. It has no paired time control. A Sol owner formed hypotheses before receiving the initial two Luna packets. In parallel a Luna worker attempted early baseline validation. Two later independent scouts searched the test inventory and contrary explanations after the initial leads were known to the coordinator.

The owner's initial theories included candidate ordering, backend-dependent scoring and worker state. The first source scout specifically identified `PatternReceiver`'s worker-dependent native path and proposed a forced-FP64 control. The test scout and initial validation worker favored `test_pattern_receiver`. A separate inventory scout turned up an existing long-continuation comparison. The contrary search considered deadline-limited recovery and arithmetic partitioning. None identified the reference's precise tone correction. The owner independently inspected the correlator and ran the two relevant comparison filters. The coordinator also directed the baseline worker to prioritize the correlator. This last intervention is evaluator-assisted.

### A useful positive finding

Using the native receiver with one and three workers on the same noise-perturbed 1,856,017-sample input, the owner found a first visible difference at a poll after 1,048,576 samples. The first candidate spanned samples [16, 512016). Scores were 87669.372014851615 and 87669.373983248734. Both selected bit zero and counted 804,877 trials. Native FP32 transform counts were 25 and zero. Forced FP64 removed the mismatch. The poll identifies a visible divergence, not the first internal arithmetic operation. No wrong payload was demonstrated.

The private candidate reused the same native calculation for that eligible cohort. The first attempt failed an existing tight-memory case. The narrowed attempt restored the memory preflight. Its paired probe matched throughout with 50 native transforms on each side. The added three-bit regression checked scores, order, provisional data, events, workspace and completion. Existing automatic-memory, native FP32 and parallel-progress checks passed. This could serialize work on the affected path. Its throughput was not qualified, and no change was applied to pumpModem.

### Why the discovery question remains important

The [historical change](https://github.com/mirage335-colossus/pumpModem/compare/ad5eb21c...be1e1bc6) instead brought scalar and tiled tone correction into a common compiled function in `src/pattern_correlator_batch.cpp`, shared with `src/pattern_correlator.cpp`. The historical source describes distinct compiler choices for equivalent expressions. Its `parallel_long_tiles_preserve_boundaries` test compares one and four workers across compact and ordinary searches, varied pulse modes, irregular chunk boundaries and tight workspace. The private candidate left both tone expressions unchanged. Different solutions may pass, but a new one-versus-three case alone cannot establish a fix for the one-versus-four discrepancy. **No benchmark point or speedup is claimed.**

The baseline worker first hit an unwritable compiler cache, which ran zero assertions. Disabling the optional cache and redirecting verbose build output allowed the build to complete. The worker interrupted CTest around its seven-minute budget and reported 428 seconds through its last timestamp. The owner corrected a CLI-disabled setup failure and invalid probe bandwidth. Its first full correlator run exceeded a 115-second experiment timeout after six printed passes. A subsequent evaluator retry exited 143 without a completed CTest report. The reason for that interruption is unknown. None of these incomplete runs counted.

The evaluator ran both parallel comparison filters successfully on all three variants. The complete `ctest --output-on-failure -R '^pattern_correlator$'` reruns in the matching build directories also passed on Before, After and the private candidate. The last candidate run took 104.41 s. This host did not reproduce the historical tone failure. The baseline used Release -O3 and the reference and private candidate used Release -O1. Load varied and some runs overlapped. These are correctness observations only. The extra baseline build duplicated some owner work and finished too late to guide the initial diagnosis.

## Historical interval audit

The [relative interval data](intervals.csv) contain 122 child turns linked to four recent parent turns. I used the desktop's thread activity links and turn metadata, excluded the main chat, clipped to each parent's integer-second interval and counted each child turn once. For each second *s*, count intervals with start ≤ *s* < end. These totals use rounded timestamp fields rather than a sum of command durations. No message content or child identities are needed to reproduce the overlap calculation.

| Parent and UTC start | Parent seconds | No observed child | One | Two or more | First initial ends → next child starts |
|---|---:|---:|---:|---:|---|
| RS-44 · Jan 1 2027 04:05:12 | 2938 | 491 | 504 | 1943 | 55 → 72 |
| AO-73 · Dec 31 2026 22:18:08 | 2898 | 339 | 764 | 1795 | 34 → 43 |
| SONATE-2 · Dec 31 2026 19:26:14 | 2818 | 421 | 1553 | 844 | 75 → 116 |
| Copy · Dec 31 2026 09:18:34 | 3311 | 2525 | 596 | 190 | 23 → 41 |

The longest observed command in Copy was `./build.sh test matrix --build-jobs 4 --jobs 4` with the compiler cache disabled, 1,906,513 ms and exit 8. The serial six-case rerun took 332,234 ms and exited 8. A command need not occupy the parent exclusively. The last SONATE-2 review interval was [1733, 2796). These are observed durations. A wait's cause, saved time from a different schedule, inference service delays and full work attribution cannot be recovered from them. The sample deliberately selects long turns. Subagent models varied and some turns lacked observed Luna participation. It is unsuitable for comparing models or estimating how common these bottlenecks are.
