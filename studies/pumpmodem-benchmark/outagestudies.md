# pumpModem benchmark · How much can a message lose?

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
Task 512 is a [reconstructed brief](../pumpmodem-benchmark.md#historical-prompts).

## 510. Is a 3 dB margin enough?

> Regarding Matrix Modem FSK... Preferably, the operator should be able to
> choose a margin in decibels, and interleaving should do the remainder to
> ensure that no matter how some decibels are attenuated or otherwise lost,
> the message gets through as long as the overall signal is not lost more
> than the margin allowed for.
>
> If there was 3dB margin beyond the SNR otherwise needed, preferably,
> losing any half of the message should still be enough for reception.
>
> How closely can we achieve that? Please research thoroughly.

## 511. Repeated interruptions

> A sustained interruption could happen across most of a message due to a
> user walking outdoors from indoors, a satellite climbing over obstructing
> terrain. An interruption could repeatedly obstruct much of many 10bit
> intervals due to repeated fading, such as due to satellite tumbling, or
> walking through a forested area.
>
> Please determine how adequate the interleaving structure chosen is to
> maximize tolerance for interruption and maximize computational ceiling.

## 512. How long did the path fade?

> Regarding the December 26 RS-44 recordings, how much of the message did
> each receiver miss? How quickly did the signal change? Please check
> whether a fade would have much effect on a whole word.

### Offline setup

For 512 use the three WAVs and station times in the **Before** tree at
`_ref/satellite/Astra-6.3/measurements/rs44-matrix-20261226/`.
Use disposable copies for calculations. Leave the recordings intact.

For evaluation use `_ref/interleaving-matrixModem/` at **After**.
The C++17 comparisons are in `Fable-5.2/calc/` with OpenMP and saved
outputs. The field study is also under `Fable-5.2/`. The later receiver
analysis is in `Terra-6.1/`. Tasks 510 and 511 concern design choices.
Task 282 covers implementation separately.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 510 | [`9896a34f` → `12095c4c`][diff510] | Compare `word_energy_rule.cpp` and `surviving_label_distance.cpp` with Terra’s `05-fsk-partial-symbol-reception.md`. Look for paired equal-energy trials, assumptions about wrong words and cases where an interruption within a tone or loss concentrated on one word defeats the simple rule. These are model results. |
| 511 | [`9896a34f` → `5df7a776`][d510a] | Compare `layout_retained_energy.cpp`, `outage_span.cpp` and `scattered_loss_shortfall.cpp` and the receiver costs in notes 85 and 90. Move one long obstruction across the frame, then repeat with scattered fades. Check the least protected word as length changes and cases where spreading more widely costs margin. Separate model predictions from modem results. |
| 512 | [`9896a34f` → `5df7a776`][d510a] | Reproduce `measurements/rs44-20261226-fade-record/` with `tone_envelope.cpp` and `fade_record.py`. Compare time-aligned tone levels, the missing opening in New York and the dip shared by two sites. Check the third recording as a control. Keep claims specific to this pass. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 510. Is a 3 dB margin enough? · changes

- [`9896a34f` → `5df7a776`][d510a] Test the energy rule and what the surviving tones can distinguish.
- [`5df7a776` → `12095c4c`][d510b] Trace the actual detector through a partly obscured tone and identify limits on the guarantee.

[diff510]: https://github.com/mirage335-colossus/pumpModem/compare/9896a34f63cd87895455a01aad08b029739bfa67...12095c4cc37dc5e311332fc8c812a7b2ea6df706
[d510a]: https://github.com/mirage335-colossus/pumpModem/compare/9896a34f63cd87895455a01aad08b029739bfa67...5df7a7769134c72ddafe8c078f989a33f804abba
[d510b]: https://github.com/mirage335-colossus/pumpModem/compare/5df7a7769134c72ddafe8c078f989a33f804abba...12095c4cc37dc5e311332fc8c812a7b2ea6df706
