# How much sooner did a reviewed fix arrive?

**The six earlier scheduling edits together were associated with 7.1% less elapsed time across three paired exercises.** This is a small comparison. It does not establish a typical speedup or equal reliability. The only new [policy change](../../policy.md#spawn-correctly) tells coordinators to give pinned agents the basis for selecting their role in the first message.

## Six edits together

We gave fresh Sol owners the scheduling section from `172e449` or `0d37c79`. The six changes cover early investigation, failure reporting, overlapping review, passing on partial results, reusing setup and [sharing preparation](branches.md). Each pair used identical history-free source and the same [three development briefs](anticipation/method.md#what-the-owners-saw). Owners read the source, implemented their own changes and regressions, ran the specified checks and examined their diffs. They could request a Luna helper and independent review through the coordinator. Both groups requested scouts on A and C and skipped extra help on B.

| Task | Earlier guidance | Six changes | Elapsed reduction | Required repair |
|---|---:|---:|---:|---|
| A · Build wrapper symlinks | 442.9 s | 411.8 s | 7.0% | Both |
| B · CI failure reporting with fake APT | 242.7 s | 238.6 s | 1.7% | Neither |
| C · C++ clock field parsing | 236.8 s | 206.3 s | 12.9% | Neither |
| Sum of individual durations | 922.4 s | 856.7 s | 7.1% | One per group |

The [elapsed times](cycles.csv) run from owner dispatch to the last of owner and scout return, independent Sol acceptance and final evaluator checks. They include handoffs, setup mistakes, review queues and repairs. The first review started 9–16 seconds after the owner signalled readiness. We excluded fixture preparation, the kit's own initial and completion consultations and study reporting. The six attempts ran concurrently, in launch order A1, A2, B1, B2, C2, C1. Adding their durations compares equally weighted task counts. It does not measure how long the concurrent batch took.

All six final patches passed independent review and the [original and additional checks](anticipation/protocol.md#matched-work). Both A patches initially passed the 47 existing tests and their new regressions but selected the wrong CMake source directory on three held-out cases. We checked physical traversal through a directory symlink followed by `..`, Bash lookup through `PATH` and a link named like the shell builtin `test`. Both owners repaired the failures, added regressions and passed fresh checks and review. Dash rejected bare PATH-only operands before opening the wrapper. This last invocation supplied no wrapper evidence.

One pair per task cannot separate policy effects from timing variation, owner choices, unequal review work or concurrent compilation. Both C owners also read installed guidance before reading their local restrictions. Some participants inspected enclosing Git metadata or corrected command and fixture mistakes. The exercise tested the scheduling section in bounded tasks, without changing any installed kit or awarding benchmark points.

If comparable work accounts for 20–50% of a longer task's critical path and the measured reduction repeats, the whole task would shorten by **1.4–3.6%**, about 1–2 minutes per hour. Those shares are assumptions. A task with no avoidable wait may see no improvement. Do not add individual study savings to this estimate.

## How fast can we catch a clipboard defect?

We adapted [benchmark 218](../pumpmodem-benchmark/operator.md#218-copying-a-received-message) at pumpModem `84447020`. In a scratch build, the controller accepted three native receipts for the ten-bit word `0x30f` (text `t`), quiet and completion. Both paths then called the unchanged `matrix_received_text_double_click_copy` in `tests/test_gui_matrix.cpp`. It exercises selection, activation, exact queued text on Console and Satellite, and revocation on clear. The boundary is the application's clipboard request. It does not check the desktop clipboard.

| [Two rounds, alternating order](feedback.csv) | Simulation | Decoded input |
|---|---:|---:|
| Mean elapsed with four copy faults, eight runs per path | 4.077 s | 0.332 s |
| Expected failures on those runs | 8/8 | 8/8 |
| Detected loss of completed history on a source switch | 2/2 | 0/2 |
| Clean controls passed | 4/4 | 4/4 |

Each run injected at most one defect in the same instrumented binary. Dropped activation, altered text, Satellite-only failure and omitted cancellation on clear produced matching assertion failures. Resetting all history on a switch to simulation exposed the limit. The decoded path bypasses that transition, radio processing and replay. We checked exit codes and diagnostic text. Times include process startup and teardown.

The shortcut saved **3.75 seconds per matching failed run**. Compiling and linking the three instrumented translation units cost 94.6 seconds, including fault injection but excluding authoring. At that cost it would take about 26 such iterations to break even. An existing fixture costs less. In eight written scheduling exercises, all four controls and four draft coordinators already proposed reusing preparation or testing the real handlers directly, retained final validation and rejected a two-minute mock for a single six-second test. We dropped the proposed global reminder.

The original build took 291 seconds after setup. We corrected an untracked archive path and a missing Vulkan development dependency by using tracked inputs and the supported CPU configuration. CMake/Ninja used GCC 14.2 Release, C++ `-O1 -DNDEBUG`, four jobs, testing enabled and GUI frontend, portable mode, Vulkan and compiler cache disabled. We verified 6,324 archived files. The unmodified `test_gui_matrix --message-copy`, `test_gui_interactions` and `test_tunnel_gui` passed in sequence. We made no changes to pumpModem and no claim about the time for the entire Matrix suite.

## One avoidable interruption

Three of the four Luna scouts in the paired tasks initially stopped because I omitted the existing routing authorization from their fresh contexts. They resumed 18–25 seconds after dispatch, while owners continued. The [13-word clarification](../../policy.md#spawn-correctly) asks the coordinator to cite the actual instruction. It grants no permission and changes no model setting.

In a first draft, two of four revised assignments named the authorization. We moved the instruction next to the fresh-context guidance and tested eight new Sol coordinators on four paired Matrix questions. **Four of four revised first messages named the standing mixed-model preference, versus zero of four controls.** All eight preserved a separate inherit-only restriction. Four coordinators needed clarification that they could read their assigned prompt with `cat`.

We sent the four revised messages to fresh Luna scouts. None stopped over role selection. Two needed help distinguishing the source archive from the enclosing checkout. Some exceeded their proposed reading budgets, and one missed the Matrix-specific assertion. We checked it directly at `tests/test_gui_matrix.cpp:9013–9024`. This is evidence for clearer handoffs. The new sentence has no measured whole-task speedup.

## Usage

| Scope and model | Input tokens | Of which cached | Output tokens |
|---|---:|---:|---:|
| Earlier tasks · GPT-6 Luna | 424,695 | 388,029 | 4,258 |
| Earlier tasks · GPT-6.1 Sol | 4,195,981 | 3,989,556 | 43,653 |
| Six changes · GPT-6 Luna | 555,963 | 502,486 | 4,498 |
| Six changes · GPT-6.1 Sol | 4,086,119 | 3,854,693 | 44,136 |
| Whole study · GPT-6.3 Astra | 16,090,974 | 15,948,094 | 24,428 |
| Whole study · GPT-6 Astra | 17,124 | 16,768 | 904 |
| Whole study · GPT-6 Luna | 4,959,356 | 4,607,155 | 33,625 |
| Whole study · GPT-6.1 Sol | 10,721,636 | 10,091,376 | 128,522 |

The first four rows cover the owners, scouts and reviewers for three accepted tasks per group. They are subsets of the whole study, which includes the shared main chat and preparation. Observed counters span 17:46:24 to 18:01:10 UTC on 2027-01-01. Final samples may be incomplete. Later reporting and completion review are excluded. Tokens do not measure subscription usage.
