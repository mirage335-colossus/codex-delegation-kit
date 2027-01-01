# Sharing preparation across parallel investigations

**One build for two independent checks saved 57 seconds on average.** The [29-word policy change](../../policy.md#keep-useful-work-moving-after-scouting) gives expensive common preparation one owner. Workers verify compatibility, treat the shared result as read-only and keep outputs separate. Each still performs its required run. We also tested an extra user-QA scout and left that decision to the owner and coordinator.

## What did the shared build save?

An [earlier receiver investigation](evidence.md#why-the-discovery-question-remains-important) duplicated some baseline work. We tested the scheduling choice using two real timing diagnostics from a fresh pumpModem `ad5eb21c` archive. Each needed 98 objects, 97 of them common.

| Build order | Separate trees in parallel | One tree for both targets | Less elapsed time | Child CPU seconds, separate → shared |
|---|---:|---:|---:|---:|
| Separate first | 136.820 s | 85.061 s | 37.8% | 487.402 → 243.593 |
| Shared first | 179.721 s | 117.915 s | 34.4% | 521.110 → 252.612 |

We used fresh trees each time. Two concurrent Ninja builds each had two jobs on separate CPU sets (0–3 and 4–7). One coordinated build had four jobs on CPUs 0–7. Both used GCC 14.2 and CMake Release with `-O1 -DNDEBUG` for C++ and `-O3 -DNDEBUG` for C. We enabled testing and disabled the GUI, portable mode and compiler cache. Each branch verified and copied its own executable to a private directory, then ran either `test_clock_sync --diagnose-all` or `test_audio_provider_timing`. No mutable build tree had two writers.

Timing began with source verification before configuration and ended after both checks and a final source inventory comparison. Both executables and their respective outputs matched byte for byte across all four schedules. We checked exit status, all seven clock diagnostics, final success and the provider test’s completion. Separate negative checks rejected altered build type, compiler path and source location in copies of the configuration record. We verified the shared files by hash. The filesystem did not enforce read-only use.

Sharing reduced compilation from 196 to 99 objects. Across both pairs, wall time fell **35.9%** and child CPU time **50.8%**. The host was shared. Other exercises ran on different CPUs, and the second pair was slower in both schedules. This is a build and test measurement. If one such saving is on the critical path of a 45–120 minute task, it cuts roughly **0.8–2.1%**. There is no corresponding saving if setup already overlaps other work completely or is already shared. Do not add this estimate to [cross-prompt reuse](setup.md) for the same build.

## Did an early Luna scout prevent a missed interaction?

We adapted the native click handling from [benchmark 218](../pumpmodem-benchmark/operator.md#218-copying-a-received-message). Four Sol owners worked from separate copies of `cc7aa705`. Each had to fix unexpected activation during live updates and extend the existing interaction tests. Each inspected the tracker, contract, caller and tests directly. Two also received early user scenarios from separate Luna scouts. Owners retained implementation and verification responsibility.

| [Cases](branches.csv) | Mean time through owner return | Mean time through independent review |
|---|---:|---:|
| A, D without scout | 112.8 s | 174.3 s |
| B, C with scout | 133.2 s | 180.8 s |

The original suite passed despite a pending press counting toward a double-click once a message became eligible. All four new regressions failed before repair and passed afterward. Every patch passed an independent Sol review, the historical `f2b5be00` interaction suite and separate boundary checks. All four owners’ tests caught each reintroduced defect involving a pending press, an intervening disabled or missing row, and loss of a valid pair on harmless refresh. One scout suggested that any refresh should break a pair. The owner checked the stable row identity and preserved legitimate double-clicks.

The [case clocks](branches.csv) start at first dispatch. They include staggered starts and review updates for three changed snapshots. Two owners had initial file lookup errors. One reviewer lacked the surrounding reconciliation implementation. We excluded setup and subsequent evaluator challenges. The 6.4-second mean difference is small relative to variation and dispatch delays. This exercise measured one interaction layer, with no toolkit, clipboard, Matrix or Tunnel qualification and no benchmark point. It cannot tell us how many later user corrections a scout might prevent.

## Did the wording matter?

Eight Sol coordinators first compared the original scheduling section with a draft covering both ideas. All planned shared preparation for compatible targets, separate clean builds for differing compilers and no extra scout for trivial edits. We dropped the additional QA guidance after the execution trial.

Eight fresh coordinators then read either the original at `2b36ba4` or the final section. Both groups again proposed a single build. **Four of four revised assignments explicitly asked the workers running the diagnostics to check compatibility, versus zero of four controls.** All preserved separate runs, a private writable capture for a modifying operation and independent generation for a reproducibility check. These were written decisions. The build measurements do not establish how much the wording changes elapsed time.

## Usage

| Model | Input tokens | Of which cached | Output tokens |
|---|---:|---:|---:|
| GPT-6.3 Astra | 18,645,333 | 18,381,871 | 19,060 |
| GPT-6 Astra | 17,076 | 16,768 | 1,246 |
| GPT-6 Luna | 1,302,616 | 1,208,654 | 11,765 |
| GPT-6.1 Sol | 4,038,687 | 3,760,777 | 54,641 |

Observed deltas from 16:55:27 to 17:07:13 UTC on 2027-01-01 include the primary chat, initial consultation, scouts, owners, reviewers and decision exercises. Final samples may be incomplete. Later reporting and completion review are excluded. Token totals do not measure subscription usage.
