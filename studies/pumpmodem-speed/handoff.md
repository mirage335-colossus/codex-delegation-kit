# Asking for a patch before the worker waits

In the [previous exercise](review.md), none of twelve Luna workers volunteered a snapshot in time for early review. **All eight workers explicitly asked for one here sent it before calling the collector.** None of five given the technical brief alone did. An example request follows.

> When the patch is stable, send the coordinator the change, available check results and anything still unchecked before waiting for the suite. Continue validation without waiting for a reply.

## Did coordinators ask for it?

Six Sol coordinators drafted the communication part of a Luna assignment. Only the worker knew when edits were settled. The coordinator owned dispatch and knew an independent review was required. Three saw the scheduling section at `0019b6d` and three saw the [revised section](../../policy.md#keep-useful-work-moving-after-scouting). All six requested the patch before collection. All three revised drafts and one original draft explicitly asked what remained unchecked.

Six other coordinators drafted assignments for a [CI comparison](../pumpmodem-benchmark/qualification.md#481-why-is-ci-red) and two controls. Both groups requested the runnable probe early, left an independent count as one final report and respected a controller requiring tests before review. These were scheduling decisions on paper. Some drafts exceeded the length limit.

## Did workers send it?

We passed each coordination paragraph unchanged to a fresh Luna worker alongside the same technical brief. After seeing the six drafts and before launching workers, we added three cases with the brief alone. Launch order was A, B, G, H, C, D, E, I, F. No one was asked to delay work.

| Assignment | Cases | Sent before calling collector | Mean worker start to message | Mean review decision | Mean finish |
|---|---|---:|---:|---:|---:|
| Original guidance, explicit request | A, D, E | 3/3 | 39.6 s | 225.4 s | 235.3 s |
| Revised guidance, explicit request | B, C, F | 3/3 | 28.1 s | 219.4 s | 279.4 s |
| Technical brief alone | G, H, I | 0/3 | 168.4 s | 264.0 s | 289.5 s |

The [case timings](handoff.csv) use seconds from the start of the shared native run, except for turn durations. A handoff is the first actionable message. File modification alone did not start review. G and H sent messages while collecting, shortly before the 195.3-second release. Finish is the latest of worker return, collector exit and independent acceptance. Setup, drafting the assignments (19.7 seconds per writer on average), subsequent coordinator checks and mandatory completion review are outside this clock.

With explicit requests, mean finish fell from 289.5 to 257.4 seconds (**11.1% shorter**). Reviewer turns grew from 63 to 155 seconds including waits. F and G launched the collector outside the assigned directory. It looked for the release flag in the wrong place and timed out. The coordinator alerted both workers and they checked the released files directly. The table includes both delays. Excluding both cases gives a 13.2% difference.

### Repeat after fixing the collector

We made the collector look beside its own script and repeated F and G twice with fresh workers and reviewers. A separate run released results at 118.7 seconds. All collectors succeeded. K and L received F’s request and finished in 165.9 seconds on average. J and M received G’s brief and averaged 207.5 seconds (**20.0% less elapsed time with the request**). Launch order was J, K, L, M. Keep these two pairs separate from the first run.

K read the parent log before release and later used it for validation. The coordinator confirmed identical final files and had K repeat the checks on its assigned copy. K’s finish includes the correction at 187.0 seconds. Worker time sums both turns and excludes the 30.8-second gap between them.

## What protected quality?

Each worker repaired a separate copy of an offline checker that accepted repeated passes because set comparison lost duplicates. We verified the executable identity and 41 unique registrations before running the [unchanged receiver](anticipation/native-protocol.md) at `ad5eb21c` on CPUs 0–7. Both runs passed all 41. The coordinator checked each candidate before dispatching a separate Sol reviewer. Reviewers checked the caller, native runner, original defect, boundaries, final patch and actual results. All 13 accepted after validation. The coordinator independently tested every candidate with each of the 41 passes duplicated, omitted or replaced in turn, plus status, empty selection, reordered input and diagnostic cases. No fixture change shipped.

The folders relied on instruction compliance. Seven original workers and M read Git metadata outside the brief. Some also opened unrelated instructions or tried to read unreleased files. We observed no Git writes. Timing includes a faulty diagnostic expectation, an incorrectly escaped newline and two reviewers mistaking the assignment file for their directory. Acceptance covers checker behavior only.

## What could this save?

**Neither wording comparison demonstrated a speedup from editing the policy.** The original guidance already produced early requests here. The clarification makes the practice explicit when someone can use a partial result. Allow zero benefit where it already happens. Saving 32 seconds once in an hour would cut that hour by 0.9%. The small, related cases cannot establish unchanged reliability or predict how often a long task offers such an opportunity.

We prepared reviewer assignments in advance for every case. Mean dispatch delay after a message was 9.0 seconds in A–I. There was no unprepared control. In the [earlier eight cases](review.csv), final review began 18.5 seconds on average after the last of suite release, raw probe availability and any provisional review. Move only that review earlier by the delay, keep durations fixed and finish at the later of review acceptance and scout return. Summed elapsed time falls from 1,976.9 to 1,848.1 seconds (6.5%). This hypothetical saving overlaps the review experiment and cannot be added to measured savings.

The [next exercise](setup.md) tested how to prevent the two collection timeouts and when a follow-up can reuse a native build.

## Usage across the exercises

| Model | Input tokens | Of which cached | Output tokens |
|---|---:|---:|---:|
| GPT-6.3 Astra | 22,965,084 | 22,807,235 | 26,493 |
| GPT-6 Astra | 17,077 | 16,874 | 951 |
| GPT-6 Luna | 7,487,421 | 7,257,136 | 52,572 |
| GPT-6.1 Sol | 4,636,112 | 4,399,781 | 58,213 |

Observed deltas from 14:12:45 to 14:29:47 UTC on 2027-01-01 include the primary chat, initial consultation, scouts, drafting, both runs and corrections. Final samples may be incomplete. Later reporting and completion review fall outside the interval. Shared costs and subscription usage cannot be assigned to individual schedules.
