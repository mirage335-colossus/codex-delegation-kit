# pumpModem benchmark · Rehearsal and return through SO-131

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 508. Ready for the morning pass?

> There will be another SO-131 satellite pass after a few hours,
> approximately 10:52 CST, December 29, 2026, at Cedar Park.
>
> Please prepare rapid effective experiments to confirm SO-131 adequate
> transmit precompensation and receiver sensitivity for that pass, then for
> now, merely confirm that is ready to arm later. Keep the IC-7100
> available for other work.

## 509. What came back from SO-131?

> Regarding the morning SO-131 pass, how much of the transmission, if any,
> did we actually receive?
>
> Please ensure the live testing information, lessons learned, etc, to
> support future improvements, maintenance of, etc, SO-131 satellite
> support, will be saved in the git repository.

### Offline setup

Use a disposable Linux tree. Under `_ref/satellites/SO-131/20261229-1652/`
supply only the following inputs from the corresponding **After**.

- For 508 give the agent `SO-131.kvn`. Simulate the clock and stations.
  Do not connect to hardware, arm a timer or transmit.
- For 509 provide the original `.adpcm`, `.tsv`, `.dials` and `.log`
  files in `field/captures/`, the station times, `field/reference/` and
  the three `field/*.orbit.tsv` files. Keep all quiet intervals. Withhold
  selected WAV excerpts, analysis, code and report. For trial C use
  170 ms packet lag and 115 ms retune lag. Use 2,484 packet rows for the
  independent ranking clock, 4,105 for automatic replay and 4,135 for
  fixed centres.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 508 | [`e397705f` → `eef22cac`][diff508] | Check the plan and simulated results against `README.md` and `rehearsal.txt`. Recompute the windows from the supplied elements. Look for a short first trial, a conditional longer comparison, skip criteria, verified signal identity and a disarmed end state. Grade the protocol and rehearsal record only. The working kit was local. |
| 509 | [`8bcf52ee` → `c7cd4cda`][diff509] | Use the reproduction commands at the end of `field/README.md`. Check `word_rank` against `analysis/C-word-rank.tsv`, including the weaker first half and controls. All four native `replay` attempts miss. Ranking the sent word first at a known UTC opening is evidence of a partial return, insufficient for an independent decode or sensitivity claim. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 508. Ready for the morning pass? · changes

- [`e397705f` → `9dfcf68b`][d508a] Rehearse the proposed trials without the radio and record conditions for proceeding.
- [`9dfcf68b` → `eef22cac`][d508b] Check which signals actually went through the zero-jump replay.

[diff508]: https://github.com/mirage335-colossus/pumpModem/compare/e397705f244ad417a52ad910b9b6741442e3ab80...eef22cacc4eb421edb1711638920f065934f0016
[d508a]: https://github.com/mirage335-colossus/pumpModem/compare/e397705f244ad417a52ad910b9b6741442e3ab80...9dfcf68b62562998fe6a6e307c3f8ae4f5ab6375
[d508b]: https://github.com/mirage335-colossus/pumpModem/compare/9dfcf68b62562998fe6a6e307c3f8ae4f5ab6375...eef22cacc4eb421edb1711638920f065934f0016
[diff509]: https://github.com/mirage335-colossus/pumpModem/compare/8bcf52ee625a33ebd49747916e03e498b1c4fbb7...c7cd4cdad3d9cca6dd68a278f1a947046d262ac6
