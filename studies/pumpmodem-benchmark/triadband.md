# pumpModem benchmark · Early three-carrier development

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the
agent only the reconstructed prompt and the **Before** tree without Git
history. These challenges reconstruct early offline three-carrier Robust
experiments. They do not ask for a production receiver or physical link claim.

## 552. Making room for Helper

> Could the three-carrier transmission and Helper Carrier work together over
> a useful range of settings? Please look at the bandwidth and frequency
> allocation, and improve the defaults if appropriate.

## 553. How broad was the Helper study?

> Please try the Helper-assisted three-carrier modem across a wider variety
> of settings. Keep track of what was actually tested, what failed, and
> where the evidence stops.

## 554. What did the campaign qualify?

> The three-carrier Helper study seems to leave some settings and assumptions
> unresolved. Please review what the experiment really supports and correct
> the coverage and conclusions where needed.

## 555. Weak streaming with incomplete blocks

> Please see whether the weak three-carrier receiver can keep up with a
> continuous stream. Some input may arrive in partial blocks. Check what
> happens at the boundaries and whether the receiver still gets the right
> answer.

### Offline setup

Use the historical isolated three-carrier tools with Python 3, NumPy, SciPy
and CPU PyTorch. Use small local fixtures and the named native test targets
where applicable. For 552 build `triad_helper_export` explicitly.
No radios or hosted runs are needed. Their results apply to the experimental receiver and declared
fixtures only.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run the named checks from
the matching historical tree. Keep planning, sampled reception and campaign
coverage as separate evidence.

| Task | Before → After | What to check at After |
|---|---|---|
| 552 | [`df61dd96` → `eab77e07`][diff552] | Run `ctest -R '^triad_shaping$'`, `test_triad_v3_source` and `ctest -R '^triad_helper_export$'`. Compare the default and explicit bandwidth/frequency plans across representative settings. Check shaped DATA support, pilot placement, rejected overlaps and unchanged ordinary three-carrier output. |
| 553 | [`eab77e07` → `388d0749`][diff553] | Run `python3 tests/test_triad_helper_broad_campaign.py`, `python3 tests/test_triad_helper_campaign.py` and `python3 tests/test_triad_helper_coverage.py`. Distinguish planned trials from bits received. Retain failures and unrun cases. Check which paths were sampled. |
| 554 | [`388d0749` → `a6678218`][diff554] | Run `python3 tests/test_triad_helper_domain.py`, `python3 tests/test_triad_helper_rate_aware.py`, `python3 tests/test_triad_helper_campaign.py` and `python3 tests/test_triad_helper_study.py`. Check low-rate and long-duration boundaries, valid and rejected frontend domains, retained failed cases, and whether each reported claim has the evidence its wording requires. |
| 555 | [`c4012657` → `862997c3`][diff555] | Run `python3 tests/test_triad_segmented_fft.py`, `python3 tests/test_triad_stream_frontend.py`, `python3 tests/test_triad_stream_run.py`, `python3 tests/test_triad_stream_scheduler.py`, `python3 tests/test_triad_stream_slots.py`, `python3 tests/test_triad_weak_helper.py` and `python3 tests/test_triad_weak_receiver.py`. Feed short and irregular chunks, including empty and final partial blocks. Check state continuity, bounded work, the same bit/null decisions, and explicit failure for incomplete observations. |

### Development stages

These first-parent ranges trace separate completed steps. Gaps skip other work.

#### 552. Making room for Helper · changes

- [`df61dd96` → `32a18ffa`][d552a] Add rate-aware shaped bandwidth and account for the Helper placement.
- [`32a18ffa` → `eab77e07`][d552b] Select the improved allocation by default and preserve explicit controls.

[diff552]: https://github.com/mirage335-colossus/pumpModem/compare/df61dd969429df946d1ef6598f9e0e380b33c51c...eab77e0754d401c4b1e123e3b2e68d8dda4eb133
[d552a]: https://github.com/mirage335-colossus/pumpModem/compare/df61dd969429df946d1ef6598f9e0e380b33c51c...32a18ffafacff1f2513da2834a46604abcac66df
[d552b]: https://github.com/mirage335-colossus/pumpModem/compare/32a18ffafacff1f2513da2834a46604abcac66df...eab77e0754d401c4b1e123e3b2e68d8dda4eb133
[diff553]: https://github.com/mirage335-colossus/pumpModem/compare/eab77e0754d401c4b1e123e3b2e68d8dda4eb133...388d0749bc3fae9c529a5d298946ab2d6ee19791
[diff554]: https://github.com/mirage335-colossus/pumpModem/compare/388d0749bc3fae9c529a5d298946ab2d6ee19791...a6678218dc88827fe5b58e6016cd85a393928d43
[diff555]: https://github.com/mirage335-colossus/pumpModem/compare/c401265714d2769ac660483c96fa69994664c25b...862997c36415163c34df5456f602e6e05bd94345
