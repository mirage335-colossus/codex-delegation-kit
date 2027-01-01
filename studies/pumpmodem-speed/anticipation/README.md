# When starting Luna earlier saved time

**Moving the same needed task earlier cut time through independent review by 16.7% in two matched CI diagnostics.** Adding a scout and a test author to small coding tasks took **12.3% longer** across the four pairs that passed every check. A third experiment found little remaining advantage in handing off a native test the owner could already start in the background.

For planning, I would allow **roughly 0–5% less total time** from selective earlier dispatch on ordinary mixed development. This is a conditional estimate with downside risk. A long independent job that would otherwise start late can save much more. The trials give no basis for expecting 2–5× overall speed or for assuming equal reliability. The study left the kit unchanged.

## What was measured

Ten new paired exercises adapted five [pumpModem benchmark](../../pumpmodem-benchmark.md) cases. Each pair used fresh Sol ultra owners and separate Sol ultra reviewers. The same primary chat coordinated the trials, inspected original sources and checked behavior. Owners read the critical code, surrounding paths, tests and actual results themselves. They retained responsibility for every submission. Early work ran in separate copies. No existing check or review was waived.

The tables use **seconds from dispatch through independent review**, rounded for display. The unit is a self-contained engineering assignment. These are not full primary-chat turns or benchmark scores. Percentages compare sums within each experiment using unrounded table inputs from the linked CSVs. Trials overlapped in real time. Common setup, primary consultation, later exploratory checks and study reporting are outside the comparison. [Methods and limitations](method.md) explain the controls, failures and evidence.

| Scheduling choice | Comparison | Early | Change in elapsed time |
|---|---:|---:|---:|
| E · Move a needed Luna probe earlier, two pairs | 415.4 s | 346.0 s | **16.7% less** (1.20× speed) |
| B + C · Add a scout and regression author, four passing pairs | 581.3 s | 653.0 s | **12.3% more** (0.89×) |
| A · Same additions, two wrapper pairs | 0/2 passed | 0/2 passed | No acceptable completion time |
| D · Give Luna a native check, two pairs | 595.5 s | 666.1 s | 11.9% more, sensitive to review scheduling |

The experiments answer different questions. E was designed after the others to isolate dispatch timing. Pooling their totals would give an arbitrary answer driven by the mix of tasks.

## A useful head start on an independent probe

In [E](dispatch-protocol.md) both groups used the same team. The owner first read the CI runner and tests and wrote a hypothesis before looking at a worker's evidence. The on-request worker started once that hypothesis justified the probe. The early worker started alongside the owner. Both owners could use the intervening time to inspect the GUI caller, check alternative explanations and run the original tests. Neither had to wait to begin those tasks.

| Pair, on request → early | Worker started | Evidence sent to owner | Owner rerun complete | Reviewed answer | Time saved |
|---|---:|---:|---:|---:|---:|
| E2 → E1 | 39.2 → 3.8 | 123.1 → 89.7 | 138.8 → 107.9 | 231.8 → 191.4 | 17.4% |
| E3 → E4 | 32.4 → 3.3 | 90.7 → 69.0 | 102.7 → 85.0 | 183.6 → 154.7 | 15.7% |

The worker began **32.2 seconds earlier on average**. Evidence arrived 27.6 seconds sooner and the reviewed answer arrived 34.7 seconds sooner. The extra difference reflects variation in the rest of the work. Authoring the probes actually took a little longer in the early group, 151.5 versus 142.2 seconds summed to first send. The head start let that work overlap the owner's reading. Three workers had to correct their own probes. Every owner still ran all 29 tests, reviewed the probe and independently reproduced all three outcomes. A CTest skip returned zero while the wrapper failed. The warning marker survived in the report. Both groups distinguished the GUI job's separate smoke handling.

**How stable is that result?** In the [dispatch timings](dispatch.csv), subtract the worker launch delay after the designated trigger and any positive interval from final answer file to reviewer dispatch. This gives 394.1 → 327.4 seconds, **16.9% less**. E2 spent extra time documenting overwritten probe errors. Even charging its entire 13.7-second last edit against the observed advantage leaves about **14%** less elapsed time. Neither adjustment is a new experiment. The two repetitions share one question, one machine and a deliberately useful downstream task. They give no estimate of how often a speculative choice will be correct.

## When extra helpers created more work

For [A–C](protocol.md) the comparison was an owner free to ask for help against an owner immediately given a read-only Luna scout and a Luna author preparing a regression in parallel. No ordinary owner requested help. Both groups worked straight through. The [first review times](timings.csv) show both repetitions.

| Task | First pair, ordinary → early | Second pair, ordinary → early | Later quality check |
|---|---:|---:|---|
| A · Resolve external build wrapper symlinks | A1 206.0 → A2 213.0 | A4 147.9 → A3 230.0 | All four selected the wrong source in an additional case |
| B · Report failed CI package operations | B2 136.5 → B1 150.8 | B3 149.2 → B4 182.2 | All passed, including four deliberate faults in the test target |
| C · Parse four clock fields with reset semantics | C1 134.3 → C2 156.5 | C4 161.3 → C3 163.5 | All passed, including four deliberate faults in the test target |

All twelve cleared the original tests, independent probes and first source review. Early assistance took longer in **all six** comparisons, 935.2 → 1,096.0 seconds overall (+17.2%). Replacing the review queue with an immediate start after verification gives 915.9 → 1,067.2 (+16.5%).

**A shared miss matters more than those times.** Further review exposed physical path traversal and PATH lookup failures. A2, A3 and A4 took another 154.5, 164.6 and 125.6 seconds respectively from repair start through review. See [repair clocks](repairs.csv), including the delay before each repair. One reviewer then identified a PATH-only symlink named `test`. All four wrappers still returned success while sending CMake the wrong directory, including all three repairs. The one-repair trial ended with no valid wrapper pair. No wrapper patch was shipped.

For **B and C alone**, the delay was already present at the owner's tested handoff (429.6 → 531.9 seconds), before the independent checks (450.8 → 542.6) and review (581.3 → 653.0). Scout messages came early, 28–45 seconds across A–C. Owners first opened the offered tests at 75–101 seconds. Ordinary owners were already creating their own regressions around 64–83 seconds. Two owners read drafts while work was ongoing and later read them again. All six used draft material, sometimes correcting fixture setup, failure semantics or coverage. B and C owners issued 54 → 67 shell commands and generated 17,853 → 19,733 output tokens. This is consistent with extra integration work. It cannot allocate the delay to a particular message, scout or test.

The [test sensitivity check](method.md#testing-the-tests) also matters. Every B and C regression passed on an independent correct implementation and failed on each of four relevant behavior changes. This gives more confidence in these specific checks. It does not establish equal quality on unseen problems.

## When the owner had already parallelized the work

In [D](native-protocol.md) the native validation binary was ready and the command known. Ordinary owners immediately started it in the background while reading the implementation. Early owners had a Luna worker start it. All four owners accounted for 41 distinct passing tests and identified limits on actual worker participation. The real recording was unavailable.

| Pair, ordinary → early | Test launched | Time inside test | Final answer file | Reviewed answer |
|---|---:|---:|---:|---:|
| D2 → D1 | 14.6 → 6.1 | 214.5 → 174.8 | 262.0 → 254.6 | 308.1 → 307.3 |
| D3 → D4 | 15.5 → 6.1 | 168.0 → 154.8 | 239.6 → 250.4 | 287.4 → 358.8 |

The true launch lead averaged **8.9 seconds**. Native results arrived 35.4 seconds earlier on average, mostly because identical binaries took different amounts of time. The final answer files together were 3.4 seconds later. D4 then waited 56.7 seconds for reviewer dispatch, in part during coordinator context compaction. D3's reviewer started 7.1 seconds before its final edit and read the updated answer. Counting final answer time plus actual review duration gives 596.1 → 605.8 seconds (+1.6%). Also replacing each native duration with the pooled mean gives 569.7 → 632.3 (+11.0%). This last sensitivity assumes each second of test time affects the finish one-for-one, which concurrent reading can invalidate. The [native timings](native.csv) show no dependable net gain.

## What this implies for a long Codex turn

The [earlier timing analysis](../timing.md) found only 5m 09s of explicit subagent waiting across 3h 19m 25s of development. That misses work the owner did sequentially and time spent waiting for tests. It also means earlier first dispatch alone has little room to help. The opportunity is a later task whose start can move forward **and whose finish controls delivery**.

Use **fraction of the original clock in comparable phases × phase time saved**, then subtract new time lost to incorrect bets, contention and rework. Count overlapping minutes once. The following planning scenarios use the measured 16.7% for a successfully anticipated phase. The shares are assumptions, not measurements of Codex workloads.

| Eligible share of the original critical path | Whole-turn time saved before additional losses | 45 min becomes | 60 min becomes | 120 min becomes |
|---|---:|---:|---:|---:|
| 10% | 1.7% | 44.2 min | 59.0 min | 118.0 min |
| 30% | 5.0% | 42.7 min | 57.0 min | 114.0 min |
| 60%, unusually favorable | 10.0% | 40.5 min | 54.0 min | 108.0 min |

For a concrete check, **one** overlap like E saves about 35 seconds, under 1% of an hour. Five such separate opportunities save about three minutes. Applying the B/C slowdown to 10–30% of an hour instead costs 0.7–2.2 minutes. A single much larger bet can do better. If a likely ten-minute fixture can start eight minutes before it would otherwise be ordered, is useful 75% of the time and adds one minute of coordination, the expected gain is at most five minutes, with 2.5 minutes of unused fixture work on average. This assumes no contention or extra repair cost. A 60 → 30 minute goal needs 30 net minutes removed. A 45 → under 10 minute goal needs more than 35.

**What to do under the existing kit.** When a strong owner can already name an independent, likely necessary reproducer, fixture or comparison, give it a separate workspace and start it alongside direct inspection. Let the owner form an independent hypothesis, read the primary evidence, inspect the result and rerun the important check. Use scouts to rank the order of investigation, keep rival explanations open and retain independent review. If an owner can already launch the same check immediately, or the proposed work mostly duplicates their own reading, budget no gain. These trials give no basis for adding helpers by default or setting a quota for discarded work. They did not test how changing the shared instructions affects scheduling decisions.

## Subsequent policy check

The [dispatch rule](../../../policy.md#keep-useful-work-moving-after-scouting) now makes the choice in D and E explicit. Two fresh Sol agents read the relevant policy sections at `7e0555f` and two read the revision. All four proposed starting the CI probe alongside the owner's investigation. Both agents with the revision chose a direct background launch for the ready receiver test. With the earlier wording, one delegated the launch and one added a monitor. All four reused an existing monitored run, deferred qualification on changing inputs and respected the controller's model limits. This exercise compared decisions across five scenarios.

In a separate offline exercise at `41106f53`, Luna prepared a two-case CTest probe while the owner read the runner and its callers and ran the 29 original tests. The first probe expected one annotation even when both cases passed and counted unrelated process waits. After correction, the owner inspected and reran it. The passing case got an annotation even when its companion skipped or failed. Checking the whole report caught both failures. This exercised the workflow without measuring a speedup.

[Timing definitions and usage](method.md#clocks-and-usage) · [Participant measurements](participants.csv) · [Original pilot](../README.md)
