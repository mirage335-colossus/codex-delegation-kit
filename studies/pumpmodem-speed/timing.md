# Where did the time go in four long pumpModem turns?

The main chat made **1,412 tool calls in 3h 19m 25s**. Explicit waits for subagents occupied **5m 09s**. Two patterns stand out. Hundreds of short intervals between calls accumulated in AO-73 and RS-44. In message copying, much of the second half went to waiting for tests.

These are the [four turns selected for the speed study](README.md#where-the-time-goes). Each lasted at least 45 minutes. Three included later user input. They illustrate different bottlenecks and cannot establish how often each occurs or how much time could be saved.

## Main chat time

The last four columns divide each turn into mutually exclusive categories. Durations use minutes and seconds. Totals and percentages use the recorded millisecond intervals, so displayed values can differ slightly from their sums.

| Turn | Elapsed | Call count | Outside calls and compaction | Other tool calls | Context compaction | Explicit agent waits |
|---|---:|---:|---:|---:|---:|---:|
| RS-44 | 48:58 | 402 | 37:24 | 6:36 | 3:21 | 1:37 |
| AO-73 | 48:18 | 557 | 40:30 | 4:19 | 2:47 | 0:42 |
| SONATE-2 | 46:58 | 239 | 33:15 | 2:40 | 8:35 | 2:27 |
| Message copying | 55:11 | 214 | 24:50 | 28:24 | 1:35 | 0:22 |
| **Total** | **199:25** | **1,412** | **135:59** | **42:00** | **16:17** | **5:09** |
| **Share of elapsed time** | | | **68.2%** | **21.1%** | **8.2%** | **2.6%** |

The largest category is a remainder. It includes time interpreting results, writing code or messages, preparing calls and waiting for the service. The timestamps cannot separate those activities. Builds, tests and subagents can run throughout all four categories. Counting only explicit waits also misses dependencies that shape what the main chat can do next.

## What the totals hide

**Small steps add up.** In AO-73, 535 gaps of ten seconds or less between successive calls totaled **35m 24s**. In RS-44, 367 such gaps totaled **27m 03s**. Of 486 shell commands in AO-73, 234 began with `sed` or `rg` and 63 began with `tail` against logs or local evidence. In 135 instances, a call using `sed` or `rg` was followed by another such call. The gaps between those calls totaled **9m 19s**, partly overlapping the short gaps above. A later search may depend on what the previous one revealed.

**Two builds failed for different reasons.** AO-73 spent **7m 12s** across two build commands that reported undeclared names. The first reported `audio_sample_rate` in `session.hpp`. The second reported `ic7100_playback` in `ic7100_mixer.hpp`. Other work continued during the builds. The logs do not establish how much earlier either fault could have been found.

**Validation dominated the copying turn.** The Matrix build and test command took **31m 47s**. CTest accounted for **30m 21s** of that time. Six of 80 tests failed, including two timeouts. Rerunning all six serially took **5m 32s**. Five passed and `satellite_legacy` failed again. This does not establish why the other five cleared. The main chat spent **24m 00s** in 18 calls polling these runs and checking results. Those calls overlap the runs and already count toward other tool calls in the table.

**Review and context compaction overlapped.** The final SONATE-2 review spanned **17m 43s**. During that interval the main chat spent **7m 02s** compacting its context and about **32s** explicitly waiting for agents. Charging the entire review as additional delay would double-count concurrent work.

## What to test next

The [paired exercises](README.md#what-happened-in-the-paired-exercises) found no faster accepted result from adding a scout. A more targeted comparison would keep the same engineering owner, independent review and full qualification in both arms, then vary one practice at a time.

1. Ask parallel Luna scouts to locate relevant code, competing explanations and existing tests. Group independent reads, return concise findings with source locations and keep contrary evidence available for inspection.
2. Compile affected components and run small reproductions as soon as their inputs are stable. Check whether this uncovers failures earlier without duplicating builds or interfering with timing-sensitive tests.
3. Group progress checks and keep verbose logs available outside the main conversation. Measure whether this reduces repeated calls and compaction while preserving failure details.
4. Profile the slowest tests and compare isolated and concurrent runs of timing-sensitive cases. Count retries and verify that every required case still runs.

Compare elapsed time through independent acceptance, missed requirements, rework and total participant time. Use call counts and compaction time to explain the outcome. Fewer calls alone cannot establish a speedup or equivalent quality.

The [follow-up exercises](overlap.md) tested early failure reporting, grouped source reads and reuse of log evidence separately. Only early diagnosis showed a clear opportunity to shorten a validation phase.

## How to check the numbers

The [parent timing CSV](parent-timing.csv) contains relative event times, event types and selected tags. It omits commands, messages, paths and session identifiers. Case names match the [child intervals](intervals.csv), where `Copy` means message copying. The [historical interval audit](evidence.md#historical-interval-audit) gives the parent boundaries.

* Within each case, `turn_s` is the parent duration. Subtract `start_s` from `end_s` for each half-open interval in seconds. The export retains millisecond precision. Some short commands have identical start and end timestamps.
* Set aside the 1,203 `CommandExecution` rows. They describe shell activity that can overlap foreground calls. Of the remaining rows, seven are `ContextCompaction`. The other 1,412 pair tool requests with their responses. Count `wait_agent` separately. Include `wait` for an ongoing tool in other calls. The foreground intervals do not overlap here. Subtract their combined duration, including compaction, from the parent duration to get the remainder.
* For short gaps, take the next call's start minus the previous call's end, excluding pairs separated by compaction. Keep gaps of at most ten seconds. For the separate search calculation, select adjacent calls that each contain a `sed-rg` command interval, with no intervening compaction or gap limit. Count `tail-log` on command rows and sum `matrix-or-serial-poll` on call rows.
* For the review overlap, intersect the SONATE-2 foreground intervals with the final review's interval of `[1733, 2796)` seconds. Child boundaries are rounded to seconds.

The original pumpModem logs supplied the outcomes behind the timings. Under `local-evidence/`, the AO-73 compiler errors appear in `ao73-improvements/prereq2.log` line 82 and `ao73-improvements/core.log` line 296, corresponding to the two AO-73 `failed-cmake` rows. The Matrix results appear in `copy7-matrixgroup.log` lines 396–413 and `copy7-serial.log` lines 20–29. These local logs are outside this repository. The CSV supports the timing calculations independently of the log contents.
