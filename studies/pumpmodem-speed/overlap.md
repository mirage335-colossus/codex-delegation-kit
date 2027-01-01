# Can diagnosis start before validation finishes?

**Yes, when the failure is clear and the investigation can run independently.** The [monitoring guidance](../../policy.md#keep-useful-work-moving-after-scouting) now asks the existing monitor to alert the owner promptly. The run keeps its inputs and original evidence. Required validation continues and affected checks run again after a fix.

## Did the monitor send the alert?

Six fresh Luna scouts each monitored a private replay of the [Matrix log](timing.md#what-the-totals-hide). Each received the same assignment asking for a final report, with the scheduling section from `19cadd5` or its revision. The reader released lines 1–166, 167–235 and 236–413 at 0, 30 and 60 seconds. Those intervals were artificial. The original log has no release timestamps.

**All three revised monitors reported the first timeout within 3.6 seconds. All three controls waited for the full log.** The revised group also reported the second timeout and the map-click failure before the third release. Monitors themselves took about the same time (79.4 vs 78.2 seconds on average). The benefit was earlier notice for the owner.

All six reported six unsuccessful tests out of 80 and distinguished the two CTest timeouts from the nested 15-second timeout. Direct inspection still mattered. W4 saw truncated output containing the first timeout and mislabeled build steps as linked targets. W6 omitted the alternative of audio acquisition in a panel diagnostic. W3 tried the last read in the wrong directory, failed before opening the reader and retried in the assigned directory before a coordinator reminder. Both of W3’s alerts preceded the mistake.

## How much time could overlap save?

In a separate exercise using the [native receiver fixture](anticipation/native-protocol.md) at `ad5eb21c`, we deliberately ran `./native LONG`. It exited successfully with **zero tests selected**. One full run on CPUs 0–5 then passed all 41 registered tests. Two fresh Sol owners used separate copies on CPUs 6–11, one during the run and one afterward. Each inspected registration, test bodies and worker limits, corrected the filter to `parallel_` and verified exactly the two intended passes. These generated inputs establish neither real recording coverage nor actual four-worker participation.

| Schedule | Owner starts | Diagnosis complete | Both results ready |
|---|---:|---:|---:|
| During validation | 5.1 s | 80.6 s | 127.6 s |
| After validation | 136.9 s | 221.0 s | 221.0 s |

Times start with the empty selection. Take the later of the checked suite result (127.570 s) and the owner’s completed turn. **The two results were ready 93.4 seconds earlier (42.3%)**. Removing the later dispatch delay of 9.3 seconds leaves 39.7%. This staged comparison shares one suite run. Independent review accepted both reports afterward. It measures an opportunity before review. One such saving on the critical path of an hour-long task would cut about 2.6% from that hour. There is no measured general speedup or evidence of equal reliability across projects.

Two Sol agents per policy also considered missing coverage, ambiguous output during an exclusive measurement and a reporter change on a newer revision. All four chose early isolated investigation, declined duplicate execution and required fresh evidence for affected behavior. The earlier wording already allowed these choices.

## Why stop at one change?

**Grouped reads.** Across the four historical turns, 238 gaps between [adjacent search or inspection calls](timing.md#how-to-check-the-numbers) totaled 19m 25s (9.7%). Some searches depended on previous results. In fresh Sol investigations of APT retries (`165d532f`) and CI skip reporting (`41106f53`), controls already grouped reads. Mean times were 33.8 s for controls, 34.5 s with explicit grouping, 36.5 s with scoped reads and 38.5 s with a focused search first. The last two drafts followed observed truncation. Truncation affected 2/2, 2/2, 4/4 and 2/4 owners respectively. Independent review found the key diagnoses intact but flagged three overstatements about guaranteed artifact upload and one imprecise description of pipeline status.

**Log reuse.** Two owners per variant checked all six Matrix failures, then compared the serial rerun. Every owner retrieved only the new log on the second turn and identified the same five cleared failures and one persistent failure. Mean time across both turns was 42.1 s without the reminder and 44.1 s with it. No compaction was tested.

## Checking the comparison

The [measurements](overlap.csv) use session start to turn completion for each participant, excluding the gap before a second log assignment. Monitor send times start at the first log release. Empty alert cells mean no interim send. Calls count tool results after the assignment read, including failed reads. Bytes include the tool wrapper. Truncations count warnings at the start of results. Comparisons exclude setup and subsequent independent review.

| Work | Model | Input tokens | Of which cached | Output tokens |
|---|---|---:|---:|---:|
| Primary chat | GPT-6.3 Astra | 19,045,701 | 18,882,500 | 24,271 |
| Initial consultation | GPT-6 Astra | 17,109 | 16,874 | 1,053 |
| Historical checks and monitors | GPT-6 Luna | 1,425,610 | 1,345,121 | 11,501 |
| Owners, decision exercises and reviewers | GPT-6.1 Sol | 4,729,682 | 4,264,893 | 38,017 |

These are observed usage deltas during the exercises (13:26:39–13:41:40 UTC on 2027-01-01). Final samples may be incomplete. Later reporting and completion review are excluded. Shared work and subscription usage cannot be attributed to either schedule.

The [next exercise](review.md) timed overlapping independent source review with validation, including the reviewer’s final decision.
