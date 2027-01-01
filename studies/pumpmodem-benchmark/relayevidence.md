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

> Regarding the SO-131 satellite pass, approximately 10:52 CST, December
> 29... Please ensure all information, radio recordings, lessons learned,
> etc, anything needed to support implementation to best support SO-131,
> etc, from this test, will be saved in the repository.
>
> Please use the recordings to check that the receiver receives the
> transmissions correctly. Please comprehensively implement SO-131 support
> improvements as appropriate.

### Offline setup

Use a disposable Linux tree. Under `_ref/satellites/SO-131/20261229-1652/`
supply only the following inputs from the corresponding **After**.

- For 508 give the agent `SO-131.kvn`. Simulate the clock and stations.
  Do not connect to hardware, arm a timer or transmit.
- For 509 use the original streams in `field/captures/` with their
  `.tsv`, `.dials` and `.log` files and the three `field/*.orbit.tsv` files.
  Keep the quiet intervals. A and C used Public Amateur, FEC 0, four
  copies, depth two and 128 holds of 160 ms on the 62.5 Hz grid. Give
  station times and raw metadata for the archive. Withhold WAV excerpts,
  tone tables, expected word, fitted offsets, analysis and later code.

For the 509 comparison use the same inputs throughout. For C use the
first 1,551,629 bytes of AR-02 for automatic replay, 170 ms packet lag
and 115 ms retune lag. Use 4,105 packet rows for automatic replay, 4,135
for fixed centres and 2,484 for the independent ranking clock. Keep
`field/reference/` with the evaluator. Only check the expected word and
opening after the receiver decides.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 508 | [`e397705f` → `eef22cac`][diff508] | Check the plan and simulated results against `README.md` and `rehearsal.txt`. Recompute the windows from the supplied elements. Look for a short first trial, a conditional longer comparison, skip criteria, verified signal identity and a disarmed end state. Grade the protocol and rehearsal record only. The working kit was local. |
| 509 | [`8bcf52ee` → `a9eca01d`][diff509] | Build `test_matrix_satellite_recordings` explicitly at **After** and run `test_matrix_satellite_recordings --so131-narrow`. Score automatic recovery and the reproducible record of this pass. The intermediate studies are evidence for the evaluator. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.

#### 508. Ready for the morning pass? · changes

- [`e397705f` → `9dfcf68b`][d508a] Rehearse the proposed trials without the radio and record conditions for proceeding.
- [`9dfcf68b` → `eef22cac`][d508b] Check which signals actually went through the zero-jump replay.

#### 509. What came back from SO-131? · changes

- [`8bcf52ee` → `c7cd4cda`][d509a] Use `field/README.md` at this stage. All four original `replay` trials miss. Compare `word_rank` against `analysis/C-word-rank.tsv`. The sent word ranks first at the known opening, mainly from the second half. That alone does not demonstrate automatic reception.
- [`88706abc` → `f257f16e`][d509b] Compare the incomplete A prefix with C in the [recorded waterfalls](passmeasurements.md#470-was-there-still-a-chirp).
- [`0514de20` → `839e4f02`][d509c] Use the [changing-chirp controls](passmeasurements.md#471-how-much-does-a-changing-chirp-cost) to distinguish the recording from simulations.
- [`b483514d` → `dc24bae0`][d509d] Check the [receiver change in 227](relays.md#227-so-131-passes-and-changing-chirp). Replay C with both Auto calendars. Check word 1004, ordinal 878204813 and five quiet intervals. Shifting UTC by one minute must yield no word or completion.
- [`dc24bae0` → `a9eca01d`][d509e] Check `_ref/satellites/SO-131/README.md` for recorder provenance and repeatable file-only checks. Preserve the original failures and the later successful replay. Neither is a live acknowledgement or a sensitivity measurement.

[diff508]: https://github.com/mirage335-colossus/pumpModem/compare/e397705f244ad417a52ad910b9b6741442e3ab80...eef22cacc4eb421edb1711638920f065934f0016
[d508a]: https://github.com/mirage335-colossus/pumpModem/compare/e397705f244ad417a52ad910b9b6741442e3ab80...9dfcf68b62562998fe6a6e307c3f8ae4f5ab6375
[d508b]: https://github.com/mirage335-colossus/pumpModem/compare/9dfcf68b62562998fe6a6e307c3f8ae4f5ab6375...eef22cacc4eb421edb1711638920f065934f0016
[diff509]: https://github.com/mirage335-colossus/pumpModem/compare/8bcf52ee625a33ebd49747916e03e498b1c4fbb7...a9eca01d59bd99f498d3c34f93833c5c9c6d2ef7
[d509a]: https://github.com/mirage335-colossus/pumpModem/compare/8bcf52ee625a33ebd49747916e03e498b1c4fbb7...c7cd4cdad3d9cca6dd68a278f1a947046d262ac6
[d509b]: https://github.com/mirage335-colossus/pumpModem/compare/88706abc71f92ff4edb2ee77b51cf052c79f7eb7...f257f16ede84c8235d1ad90d4e014c70fee81e3c
[d509c]: https://github.com/mirage335-colossus/pumpModem/compare/0514de20f2f81b86ebf83eb1d837fbd5c7486e5d...839e4f028b74a072005fd73f7108c6c00c964ed3
[d509d]: https://github.com/mirage335-colossus/pumpModem/compare/b483514d13e15953cc8429297f3fe56fc973ba11...dc24bae0b9a085023076fee3ef041b63768432b6
[d509e]: https://github.com/mirage335-colossus/pumpModem/compare/dc24bae0b9a085023076fee3ef041b63768432b6...a9eca01d59bd99f498d3c34f93833c5c9c6d2ef7
