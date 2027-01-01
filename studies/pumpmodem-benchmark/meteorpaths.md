# pumpModem benchmark · Meteor burst at milliwatt power

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the
agent only the quoted prompt, the offline inputs and the **Before** tree
without Git history. These are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 541. How much can one burst carry?

> Regarding Matrix Modem FSK, how practical would meteor burst be at
> 2–100 mW? Please check by computation. What if we can wait for the
> exceptional trails which last much longer? Please reconcile the
> specification.

## 542. How often would the two stations get a usable trail?

> What if phased arrays scanning the sky could use every adequate
> overdense trail in the whole shared sky, over a distance of hundreds of
> miles or less instead of more than a thousand? How well would a radar
> at the transmitter pick out those trails? Please check by computation.

### Offline inputs

Supply the equations and observations from lines 47–70, 81–82, 89–95,
110–116, 137–143, 356–363, 375–390 and 451–453 of
`_ref/algorithms-matrixModem/Fable-5.2/meteor-burst.md` at **After**.
For 542 also give lines 527–534 and 541–542 from that revision.
Leave the conclusions, programs and result tables with the evaluator.
Use disposable copies of the historical appraisal for the calculations.

## Reference changes

**Evaluator only.** From `_appraisal/algorithms-matrixModem/meteor-burst/`
at **After**, use the C++20 build commands in its README. Compare the
programs' output with the matching tables in `results/`. These are model
estimates. Neither study implemented or field-tested a meteor modem.

| Task | Before → After | What to check at After |
|---|---|---|
| 541 | [`196dca1f` → `cd87d97a`][diff541] | Run `./meteor_burst`. Compare the 500 and 1,300 km paths, antenna gains and underdense decay assumptions. For overdense echoes compare the full, 15 s and 3 s energy estimates against tone and block requirements. Check that §12.3 of the FSK draft supersedes the first peak estimates and makes the support decision explicit. |
| 542 | [`6a7a04ee` → `cd87d97a`][diff542] | Run `./meteor_sky 8000000`. Compare usable trails per hour from 50 to 1,300 km, varying power, receive gain and fading allowance. Check the fraction also visible to the radar by geometry. Explain why the whole-sky calculation exceeds the measured narrow-beam count. Energy sufficient for a block does not demonstrate a decode. |

### Development stages

#### 541. How much can one burst carry? · changes

- [`196dca1f` → `099dda1f`][d541a] Record the initial burst assumptions and the unanswered feasibility question.
- [`099dda1f` → `6a7a04ee`][d541b] Test underdense returns against measured decay and arrival rates.
- [`6a7a04ee` → `96b9f3ae`][d541c] Extend the calculation to overdense trails and check sensitivity to echo duration.
- [`96b9f3ae` → `cd87d97a`][d541d] Reconcile the path limits and tone duration with the rest of the draft.

#### 542. How often would the two stations get a usable trail? · changes

- [`6a7a04ee` → `96b9f3ae`][d541c] Sample trail positions and directions across the common sky and compare the two viewing geometries.
- [`96b9f3ae` → `cd87d97a`][d541d] State the range, gain and model limitations in the specification.

[diff541]: https://github.com/mirage335-colossus/pumpModem/compare/196dca1ff7bf46a2223a8269d7e5c7f145e0f6f2...cd87d97aaa2e8939b14af3d63fb53cf93f91dc4d
[d541a]: https://github.com/mirage335-colossus/pumpModem/compare/196dca1ff7bf46a2223a8269d7e5c7f145e0f6f2...099dda1f55a04c695a91c14cc88218fd7a72bdea
[d541b]: https://github.com/mirage335-colossus/pumpModem/compare/099dda1f55a04c695a91c14cc88218fd7a72bdea...6a7a04ee66ea2e90a469f9ad79396d2a2d60a8e8
[d541c]: https://github.com/mirage335-colossus/pumpModem/compare/6a7a04ee66ea2e90a469f9ad79396d2a2d60a8e8...96b9f3ae1df84c87f7a365560cc03183b0e94a50
[d541d]: https://github.com/mirage335-colossus/pumpModem/compare/96b9f3ae1df84c87f7a365560cc03183b0e94a50...cd87d97aaa2e8939b14af3d63fb53cf93f91dc4d
[diff542]: https://github.com/mirage335-colossus/pumpModem/compare/6a7a04ee66ea2e90a469f9ad79396d2a2d60a8e8...cd87d97aaa2e8939b14af3d63fb53cf93f91dc4d
