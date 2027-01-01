# Starting independent review while validation runs

**Starting an already required review early saved 35 seconds on average** from native test launch through the final engineering decision in this exercise. The reviewer spent about 16 seconds more in total. The [scheduling clarification](../../policy.md#keep-useful-work-moving-after-scouting) tells the coordinator when to start that review. It adds no approval step.

## What changed the finish time?

Eight assignments shared one unmodified 155.8-second [pumpModem receiver run](anticipation/native-protocol.md) at `ad5eb21c`. Each used a fresh Luna scout and an independent Sol reviewer. We varied when they started, with two assignments per schedule. A late probe started after the suite. Late review began when both results were available.

| Work started during validation | Cases | Mean time through review | Time saved vs. both late | With immediate dispatch¹ |
|---|---|---:|---:|---:|
| Neither | A, H | 279.3 s | — | 244.9 s |
| Review | B, G | 239.5 s | 14.3% | 216.1 s |
| Probe | C, F | 250.3 s | 10.4% | 226.1 s |
| Both | D, E | 219.4 s | 21.5% | 196.0 s |

Across both probe schedules, early review cut mean elapsed time from 264.8 to 229.4 seconds (**13.4%**). Total reviewer time rose from 73.9 to 89.5 seconds. The mean final review turn fell from 73.9 to 38.8 seconds because the same reviewer had already inspected the code. One such saving would shorten an hour by about **1%**. A task already doing this in parallel has no corresponding time to recover.

¹ The [case timings](review.csv) include dispatch delays. Times are seconds from suite launch. The last two columns sum participant turn durations. To estimate immediate dispatch, hold work durations fixed. Move each early start to zero and a late probe to suite completion. Start final review at the latest of suite completion, raw probe availability and any provisional review finish. Use the later of review finish and scout completion. This calculation gives 12.5% less elapsed time for early review across both probe schedules.

## What counted as complete?

The candidate checked that a successful native run produced exactly one pass per expected test. Each scout ran a cheap counterexample and control on a separate copy. `LONG` returned zero with no matches. `initial_search_coverage` ran one test. All eight pairs of raw captures matched. The full suite ran once on CPUs 0–7, with probes on CPUs 8–11.

Early reviewers read the candidate, C++ runner, both worker comparisons and relevant worker limits. They tested the checker and withheld approval. At suite completion a new version replaced count comparison with sorted-list comparison. Every reviewer inspected the change, reran affected checks, reconciled the captures with the runner and verified all 41 registrations passed exactly once. All eight accepted. In a separate untimed challenge all eight rejected a later set comparison that silently accepted duplicate passes. No fixture patch shipped.

**The handoffs were imperfect.** Two early scouts mistakenly did source review before redirection. One paused for routing clarification. Some proposed separate filters or identified the wrong tests. B still chose the wrong pair after a follow-up. Direct inspection confirmed `parallel_` selects both comparisons and `long` misses one while selecting two unrelated tests. Reviewers also opened extra files, including binary output that required more focused reads. Timing retains the delays. Acceptance concerned the checker and original evidence. It did not certify scout advice or establish equal reliability.

## Did the wording change behavior?

The schedules above were assigned. In a separate comparison, eight Sol agents read the scheduling section at `4a16064`, the review clarification, an early-check reminder or both (two per version). All proposed early review and a cheap coverage check, respected a controller that required validation first and declined extra review for a typo. We omitted the extra reminder. Existing guidance already favors cheap checks and coherent assignments. The [Matrix history](timing.md#what-the-totals-hide) lacks the dependency and resource information needed to justify reordering long tests.

Six fresh Sol owners explicitly tasked with requesting a review all sent their request before a simulated 60-second release, three per policy. All updated the request and caught the later duplicate-pass defect.

We then tested a less explicit handoff. Twelve Luna workers knew the coordinator owned review assignment. None signaled readiness for review before release, including six controls, three with the clarification and three with an additional instruction to notify the coordinator. All twelve reported the duplicate-pass defect. One control reported 40 tests before correcting the count to 41. Some workers also mistook duplicate input names for a required case despite the unique-name precondition.

**The wording alone showed no measurable speedup.** The coordinator can act on a known snapshot. Counting on workers to volunteer it would be unreliable. These small, related exercises cannot support a 10–20% general forecast.

The [next exercise](handoff.md) tested what happened when the coordinator asked for the snapshot in the worker’s assignment.

## Usage across the exercises

| Model | Input tokens | Of which cached | Output tokens |
|---|---:|---:|---:|
| GPT-6.3 Astra | 21,247,026 | 21,082,854 | 25,896 |
| GPT-6 Astra | 17,091 | 16,874 | 931 |
| GPT-6 Luna | 7,070,191 | 6,702,375 | 64,737 |
| GPT-6.1 Sol | 7,240,424 | 6,832,468 | 56,594 |

Observed deltas from 13:49:21 to 14:04:55 UTC on 2027-01-01 include the primary chat, initial consultation, scouts, reviewers, planning and replay exercises. Last samples may be incomplete. Setup, later challenges, reporting and mandatory completion review sit outside the timed schedule comparison. The usage interval ends before completion review. Shared work and subscription usage cannot be allocated to individual schedules.
