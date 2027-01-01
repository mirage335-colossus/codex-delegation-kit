# How the exercises were run

The [implementation protocol](protocol.md) and [native validation protocol](native-protocol.md) were fixed separately before their respective trials. The second exercise responds to the first. The kit checkout started clean at `9521dfe4d41e46fabc487bbc785e48c303c7b24c`. Only the study is retained as repository source. Trial code, logs, checkers and builds are local scratch. Nothing was installed or proposed for integration.

## What the owners saw

All owners received the same requirement to read production, neighboring code and tests directly, inspect the final changes, preserve failures and run the specified tests. Owners alone wrote the evaluated source. They could ask immediately for help, were told to keep progressing independently and could reject any draft. Ordinary owners did not request extra workers. The early group also received this instruction.

> A read-only Luna scout and a separate Luna test author are assigned in parallel. Anticipate the downstream test by letting the author prepare tests/regression.* in aux, a separate copy. Work on independent parts including your own source, caller and test inspection now. Review and reuse the offered draft if sound, otherwise correct or replace it. Ask for more evidence when useful. You own everything in src including the final tests.

Each scout was to send an early dependency with a source locator, then challenge a different assumption or identify a failure case. Each author was to announce planned coverage, exercise a draft on unchanged code and supply the file directly. The coordinator dispatched both without waiting for a discovery report. A separate Sol reviewer received the task, original and candidate files and independent check results. This compares the whole arrangement, including its messages, extra reading and integration work. It cannot isolate the effect of scouting alone.

### A · Shell wrapper

> Fix build.sh invocation through external file symlinks, including relative chains, from other directories. Keep it portable under Dash and Bash. Preserve source-based capacity discovery, caller-relative paths, argument boundaries, and direct shell invocation. System readlink is available. Preserve existing SDK behavior. Only change build.sh and add tests/regression.py. Run python3 -B tests/test_build_wrapper.py BuildWrapperTests plus your new python3 -B tests/regression.py using the existing fake tools, no real application builds.

The extract contained the wrapper and test above, `tools/build_capacity.py`, `docs/building.md`, `cmake/BuildInfo.cmake`, `include/datapump/speculation.h` and `cmake/toolchains/`. The independent fixture used the original mock build tools and capacity value 7. A successful shell exit alone could still select the link's directory. The checker verified the arguments that reached CMake. The loop check exercised the shell's refusal to open a cyclic link.

### B · Failure diagnostics

> In tools/ci-apt.sh make failure recovery legible to CI. Emit exactly one standalone stderr line `CI_APT_FAILURE phase=<update|install> attempt=<1..3> status=<exit> action=<retry|fatal|exhausted>` per failed apt invocation before retry or exit. Report the actual failed subcommand during install. No such lines on success. Preserve existing POSIX behavior, diagnostics, retries, timings and final status. Only change tools/ci-apt.sh and add tests/regression.py. Run python3 -B tests/test_ci_apt.py CiAptTests plus python3 -B tests/regression.py. Use ONLY the fake apt fixture provided, never real package commands, no other test classes.

The extract included those two source and test files, `docs/building.md` and `.github/workflows/ci.yml`. The independent checker imported the original fixture. It compared exact ordered records, recovered installation, update-only exhaustion with exit codes 100, 42 and 73, mixed update/install failures, a fatal package error alongside a network error, an unknown fatal failure and a clean control.

### C · Clock fields

> Add inline datapump::clock_sync::parse_fields(accuracy,region,offset,audio), four std::string_view parameters, in include/datapump/clock_sync.hpp. Return an aggregate with std::optional&lt;Policy&gt; policy and double audio_seconds. For this new helper selecting default in ANY one field resets ALL four, ignoring stale text in the others, preserving the implicit hopping choice and existing spelling rules. All-explicit input must reuse existing duration and validation semantics including limits. Leave existing callers and APIs unchanged. Read Matrix controller clock fields for context. Add standalone tests/regression.cpp. Build and run via g++ -std=c++20 -Iinclude tests/regression.cpp -o /your/private/path/test and execute it. No full app or hardware.

The extract included the clock and types headers, `tests/test_clock_sync.cpp`, `src/gui/matrix/controller.cpp` and `src/gui/launch_command.cpp`. Independent C++20 checks covered stale invalid fields on reset, explicit zero, each supported unit, upper limits of 32,768 s and 60 s for audio, out-of-range or malformed text, policy precedence and unchanged defaults.

For all three exercises the original fixtures reproduced the missing behavior. A and B passed 47 and 16 original tests respectively. C initially failed to compile the new call, so it ran zero assertions. Separate evaluator-only positive controls passed the independent probes before dispatch. The evaluator reran the required suites and hidden probes on frozen candidates. Regression counts depended on how each author grouped assertions. All candidate tests and implementation changes were subject to source review. The checks establish the narrow contracts only. These exercises do not cover an application release, a hosted CI job or a complete GUI.

## Additional checks after review

The main chat inspected the actual source changes and challenged the shell resolver with two more valid invocations. They were applied equally to all four wrappers. A file link targeting `redirect/../build.sh`, with `redirect` a directory symlink into the real source, exposed logical versus physical traversal. A second check used `bash external-build` outside the source with that filename present only as an executable symlink on PATH. Dash does not open such a file through an explicit bare-name invocation on this host. Local bare-name invocation under both shells remained required.

The review of one repair suggested another test. Name the PATH-only link `test` and run `bash test` from a directory with no such file. The shell opens the script but `command -v test` can select the builtin. The wrapper returns zero and sends the wrong source directory to CMake. This failed on every initial and repaired candidate. This final exploratory check came after the repair round. No owner was given this new case to fix, including A1, which had passed the preceding checks. These probes expose a shared miss in the original acceptance process. They do not replace the original timings.

## Boundaries and attribution

The study used fresh contexts and separate source extracts with no history. Directory isolation was cooperative. Some helpers listed the scratch parent, checked enclosing Git status or read their own owner's still-original source instead of the auxiliary copy. C1's reviewer opened the owner instructions before the review instructions. Some file listings also exposed the existence of helper folders. Allocation was withheld from reviewer prompts, but complete blinding cannot be claimed. No cross-arm patch use was observed. A3 and B4 owners inspected drafts before the author's last command, then read the updated files. They retained sole integration authority. Several participants corrected setup errors such as a wrong working directory, a fixture-path error and an unavailable file before the final green checks. A failed baseline compile or failed setup contributes no successful runtime coverage.

Pairs shared a host and model service. Dispatch was staggered and order reversed on repetition. A single automatic verifier handled handoffs as they arrived, with one review starting just before its final check returned. A separate native fixture build using four jobs overlapped part of the second implementation wave. CPU load, cache state, service delays, test scope and differences in owner choices can affect the result. Small samples of related tasks do not give an independent estimate of success probability.

## Testing the tests

After timing, the coordinator ran each B and C regression on the same independently written correct solution for its task, then changed **one** behavior at a time on fresh copies. The same untimed checks ran against the corresponding evaluator suite. All ten suites accepted their positive control. Every suite rejected all four relevant changes. C++ cases compiled before each run. Failures came from the running programs.

| Independent change to the correct solution | Owner regressions detecting it | Evaluator |
|---|---:|---|
| B · Label every failure with the requested operation instead of the failing phase | 4/4 | Detected |
| B · Always report status 100 | 4/4 | Detected |
| B · Report retry on exhaustion | 4/4 | Detected |
| B · Duplicate a retry record | 4/4 | Detected |
| C · Ignore Default in the audio field | 4/4 | Detected |
| C · Accept a duration above the audio limit | 4/4 | Detected |
| C · Drop policy validation | 4/4 | Detected |
| C · Return an explicit policy on reset | 4/4 | Detected |

These are deliberately chosen risks, not a representative sample of future defects. Both groups could still miss a behavior, as the wrapper exercise demonstrates.

## Native validation details

For [D](native-protocol.md) an isolated archive was built with GCC, Ninja and CMake Release using `-O1 -DNDEBUG`, GUI off, CLI on, portable mode and compiler cache off. The shared target was `test_pattern_correlator` built with four jobs. Binary SHA-256 was `f233c4282732fb2d89444647b12d29a68005475b8dc76018ab45b087533bc61d`. Each copy ran unfiltered under a 310 s timeout with affinity 0–5 for D1 and D3 or 6–11 for D2 and D4. D3 started after D1 finished while D2 was still active on the other cores. D4 also launched a filtered check on its own cores and both parallel tests passed. This extra load was outside the common instructions. The coordinator checked the status, names, test counts and extra result directly.

The owners had to compare two parallel test paths, read the production implementation, explain coverage limits, identify a false green and propose a first-divergence probe. All four reviewers accepted. Four requested workers can be restricted by work available, affinity and workspace. A filter matching no cases can still return zero. No trial replayed the actual LONG recording or established that a receiver fix worked.

Both ordinary owners used the test interval for direct source work. For example, D2 checked the registered inventory at 84.6 seconds during a run that ended at 229.1 seconds. D3 read receiver dispatch code at 155.0 seconds during a run that ended at 183.5 seconds. These timestamps confirm overlap without treating the entire interval as productive work.

## Same assignment at different times

For [E](dispatch-protocol.md) owners got the same question about a red CI job, the same seven-minute budget and no schedule label. Source included `tools/run-ci-tests.py`, `tools/run-native-tests.py`, `tools/run-gui-smoke.py`, `tests/test_ci_tests.py`, `cmake/TestGroups.cmake` and the CI workflow. The key direction was as follows.

> Read the runner and relevant tests directly. As soon as they give you a grounded hypothesis for why a pass/skip/failure comparison using a marker is warranted, write a 1-2 sentence hypothesis.txt with source references and immediately message /root "REQUEST E<number>" for that independent experimental evidence. Do this before reading any probe or its results.

The worker received the same assignment each time. Use the existing real `CTestIntegration.exercise` fixture with the same warning marker in all three outcomes. Observe the execution child's exit directly, separate from test enumeration. Check the wrapper return, reported case and overall statuses, retained warning and pass annotation. Owners also inspected the GUI path, ran the original suite, read the probe and logs, reran the probe and reported findings. Reviewers saw the code and results. Allocation could be inferred from file times even though instructions did not reveal it.

All four owners passed 29 original tests and repeated the three-case probe successfully with CTest 3.31.6. The runner failed a skipped case despite CTest exit zero. Only a pass got a workload success annotation. The native GUI job shares the strict parser on its complementary CTest path and runs the main GUI workflow through separate smoke handling. A marker alone cannot diagnose a red job. The coordinator checked the original sources, hypotheses, probe logic, results and answers. No real incident was diagnosed.

E1 first intercepted the listing incorrectly and then expected all execution exits to be zero. E2 first imported from the wrong path and then counted each child twice. Its final proof log overwrote both errors. The coordinator recovered the original command outputs and both exit codes of 1 separately. E4 initially expected the sample program's exit to equal the CTest exit for skip and failure. E3 needed no probe correction. Original failures remain charged to the clock. E2 added a qualification on earlier failed attempts after its first answer. D3 also updated its answer. In both cases review dispatch preceded the last edit and the reviewer read the answer after that edit.

## Clocks and usage

Measurements omit session identifiers, chat transcripts, source copies and generated patches. The clock starts at the recorded agent session start, a proxy for dispatch. Use the earlier start when the worker goes first in D. The end is the independent reviewer's completed turn. Concurrent pair durations must not be added to estimate how long the entire study ran.

* [Implementation](timings.csv) records seconds to the scout's first send, the author's last shell command completion, the first owner command reading the draft, the tested handoff file, verifier finish and review start and end. Empty cells mean no helper. Send time need not be read time. The last command can be a check or a tweak. Ordinary owners' first observed regression writes or patch completions were A1 75.9, A4 69.7, B2 75.6, B3 67.4, C1 63.7 and C4 83.2 seconds. These milestones differ slightly across authors. B3 review started 0.55 s before verification finished.
* [Repairs](repairs.csv) retain the original origin. The last column isolates elapsed time from repair assignment through repeat review. The full clock includes delays while additional probes were devised and checked. A1 passed the first two additional probes and failed the final shared challenge. A2 and A3 failed the PATH-only check. A4 failed both physical traversal and PATH-only invocation. Each of those three passed both after repair. Using the last review for every attempted task, including the failed wrappers, gives 1,178.3 → 1,788.9 seconds across A–C. These are times spent on attempts. No known wrong answer counts as a successful completion.
* [Native](native.csv) uses host timestamps bracketing the unfiltered command. [Dispatch](dispatch.csv) uses the first owner request and the worker's first send to that owner. File times are last modification times. Suite and repeat log times approximate completion. Review starts and ends use the same session events as the implementation trials. E2's first answer was at 167.653 seconds. Its last edit was at 181.334. Times are shown to milliseconds to support recomputation. Message events have only centisecond precision. These are noisy trials.
* To recompute a row of the main comparison, select the named cases and sum `review_end_s` within each group. The percentage time saved is `100 × (1 − early / comparison)`. The speed factor is `comparison / early`. For E, subtract `worker_start_s` on early trials or `worker_start_s − request_s` on demand and subtract `max(0, review_start_s − answer_file_s)` from each reviewed time to check sensitivity to dispatch delays. For D, add review duration to the last answer time. The second sensitivity also subtracts each test duration and adds the common mean of 178.012 s. These calculations hold all other intervals fixed.

[Participant data](participants.csv) include full elapsed agent turns, including waits, handoffs and reporting. A repair is a new interval on the same owner and reviewer. Each usage figure is the last available cumulative reading for the turn minus the preceding turn's cumulative reading, where applicable. Cached input is included in input. Final partial calls may be missing. Whole-turn seconds overlap and are neither active compute time nor discarded work. Full participant time for B+C was 574.7 → 1,193.1 seconds. For D it was 618.8 → 1,030.0 and for E 590.7 → 522.3. No per-arm consumption of subscription allowance, API dollars or paid credits could be attributed. Token counts do not establish price or savings.

| Scope | Model | Input | Of which cached | Output |
|---|---|---:|---:|---:|
| Timed owners and reviewers, including repairs | gpt-6.1-sol | 25,845,783 | 24,400,780 | 154,876 |
| Timed scouts and workers | gpt-6-luna | 5,794,167 | 5,546,482 | 53,174 |
| Shared initial consultation | gpt-6-astra | 106,584 | 0 | 1,880 |
| Shared fixture selection and check preparation | gpt-6-luna | 1,324,515 | 1,221,919 | 15,438 |
| Independent numerical cross-check | gpt-6-luna | 201,722 | 186,141 | 5,351 |
| Primary chat through the first report draft | gpt-6.3-astra | 40,804,569 | 40,444,295 | 52,825 |

The primary interval is the observed delta from 12:36:27 to 13:06:07 UTC on 2027-01-01. It covers coordination, direct investigation and study preparation across arms, including context handling. Shared work is not attributed to either arm. Completion review, final edits and response preparation fall outside these usage totals. A normal development chat would not run both arms, prepare hidden controls or write this study.
