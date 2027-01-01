# Which setup work can a follow-up safely reuse?

**Give the worker the command together with its working directory. Point out expensive preparation worth reusing and ask the worker to check compatibility.** The [scheduling change](../../policy.md#keep-useful-work-moving-after-scouting) adds 40 words. Required source reading, validation and review stay in place.

## A collector can wait for a file that already exists

In the [previous measurements](handoff.csv), the eleven successful collectors returned a median 0.223 seconds after release. F and G exited 192.6 and 144.0 seconds after release. Each looked for `available` in the wrong directory. Some review and verification overlapped those waits, so the delays overstate recoverable time.

We replayed the existing unfiltered pumpModem receiver capture from `ad5eb21c` in separate folders. The job record identified `out/receiver42`. The collector resolved its flag relative to the caller. The correct command was `python3 -B ../../collect.py` **from that directory**. We shortened the timeout from 310 to 24 seconds. The results were already there.

| What fresh Luna scouts received | Correct first call | Mean time through report |
|---|---:|---:|
| Original guidance, command alone | 0/4 | 82.7 s |
| General reminder to check the job and result location | 0/4 | 108.0 s |
| New controls, command alone | 0/4 | 77.1 s |
| Same guidance, command with directory | 4/4 | 34.1 s |

The **43-second difference** in the second comparison includes retries and differences in inspection time. The general reminder failed, so we dropped it. All 16 reports ultimately matched the 41 registrations, exit status and both parallel test names. Two controls read results before the required signal and rechecked after release. The coordinator supplied the correct invocation to three scouts after repeated timeouts. These timings retain the delays. Neither the artificial timeout nor the error frequency estimates a typical development wait.

## Reuse build products, then run the changed test

We used a fresh archive of the same pumpModem revision and the clock policy from the [earlier clock exercise](anticipation/method.md). A follow-up added a regression checking the implicit hopping half-window of 20 ms. The old executable still returned success but never ran the new check.

| Complete native clock check | Objects compiled | Verify setup and configure | Build | Execute | Total |
|---|---:|---:|---:|---:|---:|
| Original request | 98 | 5.4 s | 73.9 s | 1.7 s | 81.0 s |
| Follow-up, existing tree | 1 | 2.7 s | 6.1 s | 3.6 s | 12.5 s |
| Same follow-up, new tree | 98 | 7.5 s | 144.2 s | 1.7 s | 153.3 s |

We checked source identity and build settings, reconfigured with CMake/Ninja, built `test_clock_sync` with four jobs and ran `test_clock_sync --diagnose-all`. Both follow-up runs used the same source tree, GCC 14.2, Release with `-O1 -DNDEBUG`, GUI and compiler cache off, CPUs 0–7. Outputs matched byte for byte, including all seven diagnostics, the new marker and final success. Changing the default offset in a shared header rebuilt 20 objects. The new marker appeared but the existing calendar assertion failed. Restoring the header, rebuilding and retesting reproduced the clean result.

This one serial comparison ran incremental first. The two fresh builds differed considerably in duration. Saving 141 seconds once in an hour would shorten it by **3.9%**. An already incremental workflow has no such saving. The experiment excludes editing, review and unrelated validation.

## Did the guidance change behavior?

In 16 small CMake exercises, fresh Luna workers inherited a prior build and a changed test using the real clock headers. All produced current Release evidence for both assertions. A general reuse reminder failed to prevent any fresh build. In the next comparison, explicitly asking workers to check and reuse `work/` avoided fresh builds for 2/2 compatible cases versus 1/2 controls. These tiny cases took **28.3 vs 24.6 seconds**. Checking compatibility can cost more than recompilation. All eight workers starting with Debug produced a fresh Release build.

Four Sol coordinators read the original scheduling section at `37bb56e`, four read a preliminary draft and four read the final edit. All supplied the correct collector invocation, called for rebuilding the changed target and respected a mandatory clean build after an SDK change. **Four of four final drafts explicitly requested a compatibility check, versus zero of four originals.** This measures assignment writing. The execution comparisons tested the instructions workers received. They cannot establish an overall policy speedup or equal reliability.

The [measurements](setup.csv) cover worker launch through final return, including corrections, excluding fixture setup and independent checks. `observe` and `carry` tested general reminders. `trial` and `exam` tested explicit assignments using the original policy. `released_s` is elapsed time to successful collection. `current_release` identifies the build directories with passing, updated Release tests. One worker read Git status outside scope, one needed routing clarification and one probed a nonexistent directory.

The [next study](branches.md) tested sharing preparation across concurrent investigations and having a Luna scout look for missed user interactions during implementation.

## Usage

| Model | Input tokens | Of which cached | Output tokens |
|---|---:|---:|---:|
| GPT-6.3 Astra | 17,815,554 | 17,710,821 | 23,651 |
| GPT-6 Astra | 17,101 | 16,874 | 1,124 |
| GPT-6 Luna | 7,430,841 | 7,069,217 | 58,972 |
| GPT-6.1 Sol | 765,634 | 714,324 | 18,365 |

Recorded deltas from 14:35:18 to 14:49:55 UTC on 2027-01-01 include the primary chat, initial consultation, scouts, workers, drafting and independent native review. Final samples may be incomplete. Later reporting and completion review are outside this interval. Token totals do not measure subscription usage.
