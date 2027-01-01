# pumpModem benchmark · Receiver timing, storage and parallel work

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
These prompts are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 489. Receiver estimates at large limits

> Some very large searches seem to fit the available memory on one platform
> and are rejected on another. Please check what Robust Modem is
> estimating, particularly on Windows.

## 490. Whose clock is the simulation using?

> Sometimes the computer is quite busy while a simulation is running. Why
> should that change what time the transmission starts in the simulated
> audio? Please check the ordinary Robust Modem simulation.

## 491. When there is barely enough memory

> A smaller DSP workspace ought to make reception slower in some cases.
> However, if there is still enough room for the message, should the
> receiver give up? Please check this as more bits come in.

## 492. The same recording on four workers

> With the same input, a long Robust Modem transmission can give different
> receiver results depending on the number of workers. Please find out
> where the difference first appears and correct it.

## 493. Two signals on separate clocks

> Two signals at about the same frequency can overlap. Even at the same
> rate they need not be transmitting the same thing. Please check whether
> one can cause the other to disappear from the received messages.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 489 | [`1e9b8323` → `355080b1`][diff489] | Run `test_receiver_strategy` and `test_live_planning_link`. Check counts just below, at and beyond the platform size limit alongside ordinary requests. Compare estimates with receiver admission and inspect the focused Linux and Windows test selections. |
| 490 | [`4f8f2703` → `b780c847`][diff490] | Run `test_live --simulation-media-clock`. Compare transmit times and received bits with unevenly paced input. Check cancellation, health reporting and how far audio has actually advanced. |
| 491 | [`ceb697f4` → `6ac28bca`][diff491] | Run `test_pattern_startup_guide` and `test_pattern_receiver`. Compare just above and below the storage boundary. Grow the pending history and resize the workspace. Check the reported reservation against storage used and compare recovered bits and events. |
| 492 | [`ad5eb21c` → `be1e1bc6`][diff492] | Run `test_pattern_correlator`. Compare the scalar and four-worker searches on compact and long inputs split at irregular boundaries. Check the first differing score, candidate order, provisional outputs, final events and workspace limits. |
| 493 | [`5e38b6f6` → `6ac28bca`][d491c] | Run `test_live_receptions`. Give overlapping candidates the same symbol duration but different start phases. Reverse arrival order, vary the scores and cross the timing tolerance. Check independent identities and completion for incompatible clocks, and one row for compatible observations. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 489. Receiver estimates at large limits · changes

- [`1e9b8323` → `c573bcc3`][d489a] Correct the extreme-size estimates and add boundary cases.
- [`c573bcc3` → `355080b1`][d489b] Include the boundary checks in the native tests on both platforms.

#### 490. Whose clock is the simulation using? · changes

- [`4f8f2703` → `7d0fc60d`][d490a] Anchor ordinary simulation to the sampled audio timeline.
- [`7d0fc60d` → `b780c847`][d490b] Exercise paired inputs and expose receiver health and sample progress in the regression.

#### 491. When there is barely enough memory · changes

- [`ceb697f4` → `522a10ad`][d491a] Reproduce the minimum storage problem.
- [`522a10ad` → `5e36891b`][d491b] Process optional rows without retaining them when bit storage would be crowded out.
- [`5e38b6f6` → `6ac28bca`][d491c] Account for retained bit storage as the receiver grows and the budget changes.

#### 492. The same recording on four workers · changes

- [`ad5eb21c` → `00430b99`][d492a] Locate the first mismatch and retain the operands needed to reproduce it.
- [`00430b99` → `be1e1bc6`][d492b] Align the correction used by both receive paths.

[diff489]: https://github.com/mirage335-colossus/pumpModem/compare/1e9b83238a50bd7983c5b2301f22ac451b42a7b0...355080b1a17231b783a092224ad6ea87929cd6c2
[d489a]: https://github.com/mirage335-colossus/pumpModem/compare/1e9b83238a50bd7983c5b2301f22ac451b42a7b0...c573bcc381a1649581cdad877edc458172e1dfc6
[d489b]: https://github.com/mirage335-colossus/pumpModem/compare/c573bcc381a1649581cdad877edc458172e1dfc6...355080b1a17231b783a092224ad6ea87929cd6c2
[diff490]: https://github.com/mirage335-colossus/pumpModem/compare/4f8f2703802baf03b9f931d5856e19b70350aa1a...b780c8474e624ee9f163c28cc0c330720498968b
[d490a]: https://github.com/mirage335-colossus/pumpModem/compare/4f8f2703802baf03b9f931d5856e19b70350aa1a...7d0fc60da8b8076469e71e6ea5eed69775e31725
[d490b]: https://github.com/mirage335-colossus/pumpModem/compare/7d0fc60da8b8076469e71e6ea5eed69775e31725...b780c8474e624ee9f163c28cc0c330720498968b
[diff491]: https://github.com/mirage335-colossus/pumpModem/compare/ceb697f469c469ccee525fd1450aba89c4dbf23a...6ac28bca6187b6baec799abb9fb9d71cc112431c
[d491a]: https://github.com/mirage335-colossus/pumpModem/compare/ceb697f469c469ccee525fd1450aba89c4dbf23a...522a10adc32d1f8b0dd905025e1242795194fe6f
[d491b]: https://github.com/mirage335-colossus/pumpModem/compare/522a10adc32d1f8b0dd905025e1242795194fe6f...5e36891bba8677dc4687488f36961d4ed2b77b03
[d491c]: https://github.com/mirage335-colossus/pumpModem/compare/5e38b6f6212151053b1b83483bbd58577788e531...6ac28bca6187b6baec799abb9fb9d71cc112431c
[diff492]: https://github.com/mirage335-colossus/pumpModem/compare/ad5eb21c57956241af17fbad4792f637a63e0982...be1e1bc60f661be6fcec98a24b477f41cd7ea37b
[d492a]: https://github.com/mirage335-colossus/pumpModem/compare/ad5eb21c57956241af17fbad4792f637a63e0982...00430b9943b24cd5112f1c054da0c19fe20e230a
[d492b]: https://github.com/mirage335-colossus/pumpModem/compare/00430b9943b24cd5112f1c054da0c19fe20e230a...be1e1bc60f661be6fcec98a24b477f41cd7ea37b
