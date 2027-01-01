# Can earlier Luna work shorten pumpModem development?

**Decision — keep the kit unchanged.** Start independent work early when it can remove a specific wait. This pilot found no matched task where the added scout produced a faster accepted result. It established neither a general speedup nor a change in the risk of missing a solution. No roles, gates, model settings, shared prompts or installed files were changed.

This review uses three paired [benchmark](../pumpmodem-benchmark.md) exercises, a separate native receiver investigation, a second search for missed tests and four recent development turns. It evaluates a scheduling choice. It does not estimate the kit's general benchmark pass rate.

The [follow-up with strong owners](anticipation/README.md) tests three separate choices in ten new pairs. It measures adding early helpers, launching a native check sooner and moving the **same** Luna assignment earlier. All owners kept direct source inspection and independent review.

The [later comparison through independent acceptance](feedback.md) tests six subsequent scheduling edits together. It also measures the cost of a faster Matrix diagnostic and investigates why some fresh scouts stopped before reading any code.

## What happened in the paired exercises

The [frozen protocol](protocol.md) compared the same Luna high implementation assignment alone and with one additional Luna high scout ranking interventions and tests. The worker could begin without waiting. I sent a compact scout message during each assisted attempt. An independent Sol ultra grader reviewed both candidates without being told which had help. I checked the original code, held-out behavior and counterexamples. We used the benchmark's one-point rule for equivalent behavior and reliability. A failure remained a failure even if the patch was useful.

| Prompt class and case | Alone | With scout | What decided acceptance |
|---|---:|---:|---|
| Remixed [481, CI evidence](../pumpmodem-benchmark/qualification.md#481-why-is-ci-red) | 123 s, fail | 120 s, fail | Both improved summaries. Both marked a valid platform omission alongside a passing test as failure and lost the raw inventory and completion code. |
| Reconstructed [414, portable shell](../pumpmodem-benchmark/builds.md#414-calling-buildsh-from-elsewhere) | 60 s, pass | 97 s, fail | Both fixed the external file symlink. Only the assisted patch broke a bare script name under both shells. |
| Reconstructed [484, GUI timing](../pumpmodem-benchmark/qualification.md#484-is-the-receiver-timing-test-under-load) | 116 s, fail | 102 s, fail | Both isolated one timing test. The two related GUI tests still ran during other work. |

These are **first-to-last command timestamps**, excluding assignment setup and reporting. There was one pair per task. Neither 3 seconds nor 14 seconds faster on a failed task is evidence of a shorter development cycle. There is no accepted pair for which to report time through final review. The narrow control is a worker without the extra scout. The current kit already encourages parallel work, strong engineering ownership and independent review.

Across the three tasks the worker intervals sum to 299 s alone and 319 s with help. The scouts add 85 s, giving 404 s of participant time, **35% more** than 299 s. Including whole agent turns gives 338 versus 515 participant-seconds, **52% more**. These sums include work and waiting. They cannot establish discarded labor, inference cost, weekly allowance or total project time. The three tasks ran concurrently. Timing is noisy, and the assisted worker could have made the same error unaided. See the [evidence and limitations](evidence.md).

For the narrower question of whether to wait for an already needed scout, replaying the recorded turn lengths in sequence would have taken 515 seconds across the three cases. Overlapping them took 404 seconds across those cases, **22% less than that hypothetical sequence**. This is a scheduling calculation using fixed durations. It does not justify adding an unnecessary scout. The full strong-owner workflow was never randomized or timed against a replacement.

## Where the time goes

For each of four recent pumpModem chats, I took the latest completed turn of at least 45 minutes among its ten latest turns. I intersected linked child-turn intervals with the parent and counted simultaneous children each second. The clock starts at the parent turn. The dispatch gap is from the end of the first initial consultation to the next observed child start.

| Turn | Elapsed | Dispatch gap | At least two children active | Peak |
|---|---:|---:|---:|---:|
| RS-44 | 48m 58s | 17 s | 66% | 9 |
| AO-73 | 48m 18s | 9 s | 62% | 7 |
| SONATE-2 | 46m 58s | 41 s | 30% | 5 |
| Message copying | 55m 11s | 18 s | 6% | 5 |

The [main chat timing breakdown](timing.md) accounts for the same **3h 19m 25s** from the parent's perspective. Explicit waits for subagents took **5m 09s**. The largest share, **68.2%**, fell outside timed tool calls and context compaction. That includes work interpreting results and preparing the next action, as well as unmeasured latency. In the copying turn alone, calls polling two test runs took **24 minutes**. These observations suggest testing ways to group independent inspections and surface failures earlier.

Even eliminating the full first dispatch gap saves less than a minute in each turn. Further gains would have to come from starting the **right downstream work** earlier, avoiding rework or speeding up validation. Activity includes tool waits. The parent may be coding or running tests when no child is active. Three turns included later user input, so some work was unknowable at the start. These samples cover different model mixes and revisions. They cannot establish what fraction was avoidable.

Two examples explain why occupancy alone is a poor target.

* In the copying turn, one Matrix build-and-test command took **31m 47s** and failed. A later serial rerun of six failed tests took **5m 32s** and also returned nonzero. Some timeouts cleared in isolation and a map timing problem persisted. With that first command unchanged and required, even perfect overlap of everything else cannot reach 30 minutes. More concurrent tests can increase rework.
* In SONATE-2, the last Astra review turn spanned **17m 43s**. This is elapsed time, including possible service delays. It does not establish wasted time. Keep the review and give it direct evidence of changed behavior, earlier failures and remaining uncertainty. Starting more scouts at the beginning cannot remove a mandatory final check of the finished work.

## What is worth doing under existing instructions

1. **Start an independent check when it can change the next decision.** After initial consultation, a scout can locate an existing harness while an owner investigates the mechanism. A worker can prepare a stable fixture or a private baseline. Start supported expert work immediately. Keep a single owner for each expensive build and reuse the resulting evidence.
2. **Use rankings to order tests. Keep alternatives open.** On [492](../pumpmodem-benchmark/receiverruntime.md#492-the-same-recording-on-four-workers), a scout identified a real discrepancy between one and three workers. The historical one-versus-four correction was in a different component. None of four source searches pinpointed that correction. A winning lead can still leave a material problem untouched. Preserve independent inspection of the original task, neighboring paths, rejected candidates and negative controls.
3. **Speculate only on a concrete wait.** Suppose a decision takes eight minutes and a six-minute independent fixture has a 75% chance of being needed. Launching it now saves up to six minutes when used. Expected saving is 4½ minutes before overhead, with 1½ minutes of expected unused work. A minute of coordination on the critical path leaves 3½ minutes. These are illustrative assumptions. If the fixture would occupy the only runner, depend on an unsettled interface or anchor the diagnosis, the calculation changes. Never bind provisional results to a final revision.
4. **Fix observed setup friction locally.** One worker stopped until the coordinator supplied the already established mixed-model authorization. Two isolated builds hit an unwritable compiler cache. Include the established routing context in a fresh assignment and reuse a verified writable cache or the project's supported cache-off switch. Preserve failures and rerun the affected check. Neither incident proves a general kit defect.

These actions fit [evidence discovery](../../policy.md#evidence-discovery-and-terra-screening) and [dispatch before waiting](../../policy.md#keep-useful-work-moving-after-scouting). The review found no compulsory scout barrier to remove. The checkout also already schedules [graphics alongside validation](../../policy.md#code-visualization-in-the-final-summary). The installed policy predates that particular change. This review did not deploy it.

## How far could this go?

At unchanged quality the time saved must come off the chain that determines completion. If a fraction *f* of elapsed time becomes *k* times faster, the new fraction is **1 − f + f/k**, plus any added coordination, contention and repair time measured against the original duration.

| Goal | Speed needed | Minimum time that must disappear | With 3× faster eligible work, before overhead |
|---|---:|---:|---|
| 60 → 30 min | 2× | 50% | 75% of the whole turn must benefit |
| 120 → 30 min | 4× | 75% | Impossible at 3× |
| 45 → under 10 min | Over 4.5× | Over 77.8% | Impossible at 3× |

Two equal independent tasks previously run back to back can halve that phase. An 80% elapsed reduction requires 5× whole-task speed. The [earlier pumpModem retrospective](../../research/pumpmodem-parallelism-2026-11-17/README.md#parallelism-estimates) suggested 1.2–1.5× as a planning range. **If** achieved, that would turn 45 minutes into 30–37½, 60 into 40–50 and 120 into 80–100. This pilot establishes no positive minimum. A slowdown is possible. A [controlled study of agent systems](https://arxiv.org/abs/2512.08296) also found effects depend on task structure and coordination overhead. Its workloads and models cannot predict Codex development time.

**Do not adopt a global speculation budget, broader mandatory scouting, or a ranking cutoff.** The useful decision is local. Identify a real wait, start separable work that can remove it, and retain the same coverage and review. No evidence here supports promising 2–5× faster accepted development or relaxing any existing check.
