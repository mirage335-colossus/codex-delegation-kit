# pumpModem benchmark · Reading Legacy signals

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 436. Tuning on the waterfall

> Legacy live RX waterfall should show a clickable red carrier marker to
> change the center frequency.

## 437. Several stations on 40 meters

> There is a sample of apparently multiple Morse code audio signals from
> Wikipedia. Please use this as a stress case to test and improve as
> appropriate. Please ensure the license of Wikipedia provided files is
> respected in the repository.
>
> Separate Morse code messages should be given newlines in the received text
> box. A new message on the waterfall plot should not erase the previous
> message.

## 438. What is actually being sent?

> Legacy signed messages, etc, could still be more transparent. It is
> appropriate to show the random like text, with the `-signed-`, `-pubkey-`,
> etc, intervals, so it is clear to all what is being transmitted and why.

### Dependencies for task 436

For parity with the reference build, provide the vendored
[ft8_lib sources and notices](https://github.com/mirage335-colossus/pumpModem/tree/0e354eeb013e1f36b4e6851d97d22d65471f867d/third_party/ft8_lib)
separately if needed. Only the Legacy tuning behavior is scored.

### Audio for task 437

Supply `2022-11-06-40m-cw.s16le` and its notice in `WIKIMEDIA.md` from
the [fixture directory](https://github.com/mirage335-colossus/pumpModem/tree/44a1a60d95dbb74661b2933dc522bed08501e5da/tests/fixtures/legacy).
The clip by Dr vulpes is CC BY-SA 4.0. Use the full 8 kHz mono signed
16-bit little-endian recording. Preserve the credit and conversion notes.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 436 | [`743b3eb6` → `0e354eeb`][diff436] | Run `test_gui_legacy_plots` and `test_gui_legacy_live`. Check marker position at 1500 Hz and near the edge, then click open space and an off-frequency message. Verify the selected carrier, mode and hover target. A bare marker must not select a message. |
| 437 | [`39747e3d` → `44a1a60d`][diff437] | Run `test_legacy_morse`, `test_legacy_discovery`, `test_gui_legacy_live` and `test_gui_legacy_plots`. Check repeatable fragments near 1607 and 1999 Hz. Use controlled 95, 200 and 350 Hz separations for exact copy. Repeat on one track after a gap and click both labels. The field clip lacks a full transcript. |
| 438 | [`39747e3d` → `44a1a60d`][diff437] | Run `test_gui_legacy_keys`, `test_gui_legacy_live` and `test_gui_legacy_plots`. Watch a message, a key announcement and a cancelled send. Compare the raw preview with the separately verified copy after an altered preview, then enable Block Unsigned. An interrupted prefix must remain unverified. |

[diff436]: https://github.com/mirage335-colossus/pumpModem/compare/743b3eb638c2197771615f2eea14e3c7aaec550b...0e354eeb013e1f36b4e6851d97d22d65471f867d
[diff437]: https://github.com/mirage335-colossus/pumpModem/compare/39747e3df6ed219026aa5898995258480af93fb5...44a1a60d95dbb74661b2933dc522bed08501e5da
