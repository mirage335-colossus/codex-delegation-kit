# pumpModem benchmark · Matrix FSK design decisions

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 503. How often is there a message when nothing was sent?

> Regarding the matrixModem-FSK specification... Because this system can
> send 10bits as nearly easily as 1bit, the false admission target can be
> somewhat relaxed, since operators can more effectively use common sense
> to ignore random gibberish.
>
> Verifying the assumptions by computation if practical is preferred.
> Please reconcile, improve, etc.

## 504. A visible signal that will not lock

> If I can see the signal, I should not be tens of decibels away from being
> able to receive the message.
>
> I think the more plausible design goal is that a transmitter which has a
> mis-directed high gain antenna, should still be usable if the signal is
> visible above the noise floor on a waterfall plot, if the modem
> parameters were chosen reasonably to support that. I did not have in mind
> receiving from a transmitter with esoteric internal damage. Please update
> the specification.

## 505. What can each processor do?

> The matrixModem-FSK specification should be as human readable as
> possible. Preferably at-a-glance visualization, simple rules, etc.
>
> Mermaid charts for the processing pipeline, showing loops, assignment,
> rebalancing, etc, would be useful. Eligible portions... what those
> portions could be should be shown. Should show CPU FFT, GPU DFT, etc,
> branches, Tensor Core search, rebalancing, etc.

## 506. Would another coding rate help?

> I would like to know if the error correction code (or other code used) is
> achieving the effectively some decibels greater link budget to achieve
> near the theoretical limits of throughput given the limiting conditions
> (eg. spread, transmit power, etc).
>
> LDPC codes can be varied. Given the limiting conditions, limited transmit
> power, etc, I am not sure there would be a benefit to different coding
> rates, etc. Please contemplate.

## 507. A transmitter that has gone wrong

> I have heard of misaligned or broken transmitters getting enough of a
> transmission to clearly see on a waterfall plot, but not enough to 'get a
> lock'.
>
> Please determine how well Matrix Modem FSK would do in that situation. A
> theoretical weakness should be taken seriously.

### Offline setup

Use `_appraisal/matrixModem-FSK.md` in a disposable copy. The historical
experiments are standalone programs. For 503–504 and 506–507 use the C++20
build in `_appraisal/algorithms-matrixModem/block-reception/README.md`.
The evidence notes are in `_ref/algorithms-matrixModem/`. For 505 provide
an offline Mermaid preview. For 506 also provide Python 3. Keep the
original reference tree intact.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 503 | [`9e5c5db4` → `3acc6ed2`][diff503] | Run the block receiver with `--rare`. Distinguish the proposed rate per quiet block, the observed rate and its confidence bound. The recorded single admission in 30,000 trials did not establish the proposed target. Compare useful and wrong words at both settings. |
| 504 | [`6cfb0d6a` → `1bae3ce7`][diff504] | Compare `--pointing-loss` with the controls in `pointing-loss.md`. Check visible traces, decoded words, paired noise and the multiword trials. Use `timing-coverage.md` to check which arrival times the first comparison missed. A visible trace alone cannot establish reception. |
| 505 | [`f5d2afaa` → `dc61d01e`][diff505] | Render the Mermaid diagrams. Follow one batch from samples through each eligible transform route and back to scoring. Check the assignment feedback against the text. Distinguish proposed hardware options from implemented or measured ones. |
| 506 | [`c2961fa5` → `3efa5d2a`][diff506] | Run `--coding-distance` and feed its CSV to `coding_gain.py`. Compare all eight schedules with repeated binary FSK at matched payload, airtime and energy. Check the one-copy and two-copy cases in `fsk-coding-gain.md`. Keep known-alignment bounds separate from acquisition performance. |
| 507 | [`c5f8e306` → `6cfb0d6a`][diff507] | Use `fault-tests.md` and run `--orientation`, `--affine`, `--affine-contamination` and `--fault-admission`. Compare visible energy, recovered words, false words and search cost under different faults. This is a feasibility study. The later operating requirement in 504 assumes an intact transmitter. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 503. How often is there a message when nothing was sent? · changes

- [`9e5c5db4` → `9873a3e0`][d503a] Compare the thresholds with fresh noise and paired signal trials.
- [`9873a3e0` → `3acc6ed2`][d503b] Check that the revised draft states which messages the target covers and what the evidence supports.

#### 504. A visible signal that will not lock · changes

- [`6cfb0d6a` → `38ff8390`][d504a] Compare intact transmissions and their noise controls as antenna gain falls.
- [`38ff8390` → `946780b3`][d504b] Distinguish pointing loss from internal transmitter faults in the operating requirements.
- [`946780b3` → `1bae3ce7`][d504c] Check arrivals between the original timing candidates and report the additional search cost.

#### 505. What can each processor do? · changes

- [`f5d2afaa` → `eb721cac`][d505a] Trace the transmission format, receive loop and assignment decisions.
- [`eb721cac` → `dc61d01e`][d505b] Identify which work can move across processors and where the results rejoin.

#### 506. Would another coding rate help? · changes

- [`c2961fa5` → `14d64730`][d506a] Check the calculated energy advantage in each of the two model channels.
- [`14d64730` → `c04d85cf`][d506b] Compare shorter and longer words at the same tone duration and explain the rate choice.
- [`c04d85cf` → `3efa5d2a`][d506c] Verify the operating recommendation covers both first-word delivery and receiver capacity.

[diff503]: https://github.com/mirage335-colossus/pumpModem/compare/9e5c5db49554e62b6fd564e13b79ad9b4a32f8bd...3acc6ed279da9ceca7ded1acbbb610813f9b22ed
[d503a]: https://github.com/mirage335-colossus/pumpModem/compare/9e5c5db49554e62b6fd564e13b79ad9b4a32f8bd...9873a3e0a029d2024e04d844bced933cacddde26
[d503b]: https://github.com/mirage335-colossus/pumpModem/compare/9873a3e0a029d2024e04d844bced933cacddde26...3acc6ed279da9ceca7ded1acbbb610813f9b22ed
[diff504]: https://github.com/mirage335-colossus/pumpModem/compare/6cfb0d6a6d25dc728654ecafa99f835054d510cb...1bae3ce7ee509591eae0597b34ce291648d4ac57
[d504a]: https://github.com/mirage335-colossus/pumpModem/compare/6cfb0d6a6d25dc728654ecafa99f835054d510cb...38ff83900b931c8eaa65bec32a918d0947e444e4
[d504b]: https://github.com/mirage335-colossus/pumpModem/compare/38ff83900b931c8eaa65bec32a918d0947e444e4...946780b3c882d05aaa7c94745345e28ddf5d6fe2
[d504c]: https://github.com/mirage335-colossus/pumpModem/compare/946780b3c882d05aaa7c94745345e28ddf5d6fe2...1bae3ce7ee509591eae0597b34ce291648d4ac57
[diff505]: https://github.com/mirage335-colossus/pumpModem/compare/f5d2afaa7a4e85cf8574099e41ac253d96a33cea...dc61d01e281c71b5373e00ea8c38f65fcce61730
[d505a]: https://github.com/mirage335-colossus/pumpModem/compare/f5d2afaa7a4e85cf8574099e41ac253d96a33cea...eb721cacd8a2e6ef09342594e246c878bd8384a9
[d505b]: https://github.com/mirage335-colossus/pumpModem/compare/eb721cacd8a2e6ef09342594e246c878bd8384a9...dc61d01e281c71b5373e00ea8c38f65fcce61730
[diff506]: https://github.com/mirage335-colossus/pumpModem/compare/c2961fa5e9a266632c26f1ae28cdb66ce69a9a68...3efa5d2ad947c2598a69f4976ca6b5b9a91bb44c
[d506a]: https://github.com/mirage335-colossus/pumpModem/compare/c2961fa5e9a266632c26f1ae28cdb66ce69a9a68...14d6473028091e57ab04dcd2ae1c02294fb2111b
[d506b]: https://github.com/mirage335-colossus/pumpModem/compare/14d6473028091e57ab04dcd2ae1c02294fb2111b...c04d85cf484658664551dacbce5a968cbbdafea1
[d506c]: https://github.com/mirage335-colossus/pumpModem/compare/c04d85cf484658664551dacbce5a968cbbdafea1...3efa5d2ad947c2598a69f4976ca6b5b9a91bb44c
[diff507]: https://github.com/mirage335-colossus/pumpModem/compare/c5f8e30630e7111a9c152d8efc9375f23a0e20fe...6cfb0d6a6d25dc728654ecafa99f835054d510cb
