# pumpModem benchmark · Signed audio and hand-sent Morse

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 565. Can signed chat keep up?

> For Legacy Modem... Please add signed chat and public key exchange.
>
> Signed chat and key exchange may need to use some Forward Error
> Correction, which could have the benefit of making signed chat actually
> higher throughput or at least more reliable with less transmit power,
> etc, and maybe at least nearly as responsive. Please choose that wisely.
>
> Signed messages, etc, could still be more transparent. It is appropriate
> to show the random like text, with the `-signed-`, `-pubkey-`, etc,
> intervals, so it is clear to all what is being transmitted and why.

## 566. Where is the blue copy?

> Legacy Modem, QPSK63 and Olivia-4/2k. Microphone and speakers.
>
> Readable text and signature data, but no blue verified copy. Had not
> verified since at least previous version.
>
> Keep the verified sentence in one continuous column along its original
> audio.
>
> After verification, it might be reasonable for the waterfall to jump back
> to the beginning of the verified message, scrolling through it at 1.5x
> normal rate, then scroll at 10x rate to catch up with live capture.
>
> Clicking the blue checkmark should repeat that behavior.

## 567. How irregular is hand-sent Morse?

> Morse code can be rather sloppy, and thus amateur radio basic decoding
> programs developed thus far have not been very effective.
>
> Most of all, intuitively it would be expected that Morse code usage,
> practices, habits, colloquialisms, cadence, variations, and behavioral
> nuance such as variability between the length of '.' and '-' within the
> same word, phrase, transmission, etc, would have been extremely
> thoroughly studied and reported in academic literature.
>
> Please research. Please do not overstate the implementations.

### Offline setup

For 565–566 use disposable keys, independent sender and receiver stores and
software audio. For 566 use one continuous development run. The narrower
[layout](signals.md#79-following-a-single-transmission-on-the-waterfall)
and [replay](legacy.md#39-revisiting-a-message-on-the-waterfall) tasks
isolate two parts of that run.

For 567 supply the cited numerical tables as offline data
from `_ref/decoder-Morse_code` at **After**. Include only aggregate timing
observations from `Astra-6.3/10-timing-audit.md` and the measurement tables in
`Opus-5.5/research_notes/10-hand-sending-timing-measurements.md`.
Keep interpretations and code with the evaluator. Check the models with
`python3 -I 11-morse_timing_mechanisms.py` and
`python3 -I 40-morse_decoding_theory.py` in `Opus-5.5/calculations`.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 565 | [`743b3eb6` → `44a1a60d`][diff565] | Run `test_legacy_fec` and `test_legacy_fec --measure`. Compare airtime, intact text and successful verification at the same noise levels for BPSK125 and Olivia-4/2k. Check missing groups and public-key delivery separately. Keep on-air text and the verified copy distinct. For the later missing-copy regression see [566](#566-where-is-the-blue-copy). |
| 566 | [`abb6d93e` → `497288b2`][diff566] | Run `test_gui_legacy_plots`, `test_gui_legacy_live` and `test_gui_legacy_keys`. Follow the same signed message from the first readable text to verification, replay and return to live in both modes. A successful decode alone does not show whether the operator could read it. The local trials did not identify the original acoustic failure. |
| 567 | [`d6d35ae5` → `b0bab3aa`][diff567] | Compare repeated words and the two populations in `10-timing-audit.md`. Reproduce the timing and segmentation calculations. Distinguish operator measurements, receiver annotations and assumed jitter. None of these measures end-to-end decoding accuracy. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 565. Can signed chat keep up? · changes

- [`743b3eb6` → `0e354eeb`][d565a] Introduce protected chat and key records and compare their waveforms with unprotected controls.
- [`0e354eeb` → `39747e3d`][d565b] Send a readable copy and measure what it adds to airtime.
- [`39747e3d` → `44a1a60d`][d565c] Keep both the on-air text and the recovered message through line framing and display.

#### 566. Where is the blue copy? · changes

- [`abb6d93e` → `d1842fb7`][d566a] Run `test_legacy_fec` and `test_gui_legacy_keys`. Compare the tuned receiver and automatic browser. Pause halfway, then omit or delay the last line feed. Only a complete record from a trusted signer should verify, and only once.
- [`d1842fb7` → `ef26cb47`][d566b] Follow the preview and signature through a long QPSK63 or Olivia transmission. Check the separate authenticated copy and its signer in the Console.
- [`ef26cb47` → `63b9e8b8`][d566c] Keep a single transmission together in the small waterfall. Check incoming text while inspecting older labels.
- [`63b9e8b8` → `ec960efc`][d566d] Check first and last letters at the original audio time, including with two stations. An altered preview must stay distinct from the verified body.
- [`ec960efc` → `497288b2`][d566e] Check automatic and checkmark replay in two open views. Compare both scroll rates, ongoing capture, loss of trust and expiry during catch-up.

[diff565]: https://github.com/mirage335-colossus/pumpModem/compare/743b3eb638c2197771615f2eea14e3c7aaec550b...44a1a60d95dbb74661b2933dc522bed08501e5da
[d565a]: https://github.com/mirage335-colossus/pumpModem/compare/743b3eb638c2197771615f2eea14e3c7aaec550b...0e354eeb013e1f36b4e6851d97d22d65471f867d
[d565b]: https://github.com/mirage335-colossus/pumpModem/compare/0e354eeb013e1f36b4e6851d97d22d65471f867d...39747e3df6ed219026aa5898995258480af93fb5
[d565c]: https://github.com/mirage335-colossus/pumpModem/compare/39747e3df6ed219026aa5898995258480af93fb5...44a1a60d95dbb74661b2933dc522bed08501e5da
[diff566]: https://github.com/mirage335-colossus/pumpModem/compare/abb6d93e7b11dc1ad2add5d31ce553c9899648a5...497288b2a7cf004c421f23db3e5db02b10211196
[d566a]: https://github.com/mirage335-colossus/pumpModem/compare/abb6d93e7b11dc1ad2add5d31ce553c9899648a5...d1842fb79e48f4ce7f129f78b8e1bad32d826c84
[d566b]: https://github.com/mirage335-colossus/pumpModem/compare/d1842fb79e48f4ce7f129f78b8e1bad32d826c84...ef26cb47c10a611c32190328f21f86d87efced0a
[d566c]: https://github.com/mirage335-colossus/pumpModem/compare/ef26cb47c10a611c32190328f21f86d87efced0a...63b9e8b86a3e5d1ddec7a30530c1b5b0f73f985d
[d566d]: https://github.com/mirage335-colossus/pumpModem/compare/63b9e8b86a3e5d1ddec7a30530c1b5b0f73f985d...ec960efc8fa678e8f1a9a8cc8874117d0c7e65eb
[d566e]: https://github.com/mirage335-colossus/pumpModem/compare/ec960efc8fa678e8f1a9a8cc8874117d0c7e65eb...497288b2a7cf004c421f23db3e5db02b10211196
[diff567]: https://github.com/mirage335-colossus/pumpModem/compare/d6d35ae5932843dc1f6e904ab8e8eac3b7c9e0ec...b0bab3aa3698753280b971ebec395d5062dfa6eb
