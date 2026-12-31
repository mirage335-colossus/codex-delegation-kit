# pumpModem benchmark · Legacy signals and display

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 75. Adding the other keyboard modes

> Please add Olivia 8/250, Olivia 16/1000, Olivia 32/1000, Contestia 125/4,
> Contestia 250/8, Contestia 500/16, Contestia 1000/32, Contestia 2000/64.
>
> Please add QPSK-63, QPSK-125.
>
> BPSK and QPSK options should be separate groups, with BPSK being the first
> group and QPSK being the second group. BPSK and QPSK are practically
> different modes.

## 76. Tuning by calling frequency

> Please add the PSK31 calling frequencies, the Olivia MFSK calling
> frequencies, and the Contestia calling frequencies. Please add the time
> signal frequencies.
>
> The Shift oscillator frequencies should be labeled, as are the shift
> oscillator frequencies for Matrix Modem. RF Shift (ie. Custom dial)
> editable field is needed on the console tab as well as the frequencies tab.

## 77. Listening before transmitting

> Please add decoding of the formats that could appear on LowFER frequencies,
> for listen-before-talk purposes to show up on the waterfall.
>
> Please add decoding of CTCSS, DCS, squelch tones, to also show up on the
> waterfall plot. The IC-7100 radio can be assumed for this.

## 78. Reading back Morse practice

> Morse code practice should show a waterfall plot, which should attempt the
> same decoding used by the live waterfall plot.

## 79. Following a single transmission on the waterfall

> A Clear received button for Legacy modem is needed. Waterfall text still
> runs the wrong way, still goes off screen, and still does not have
> scrollbars, etc.
>
> Clear received should clear Received and transmitted text. Text on the
> waterfall really does not get placed well along a long duration
> transmission, at least not with Olivia-4/2k or QPSK63, and the signature
> text of a signed message. Scrolling the waterfall is very, very jumpy.
>
> This was indeed from just one transmission.

## 80. Before sending a distress call

> If someone inputs text with or which would cause an SOS, the SOS prosign,
> MAYDAY, punctuated SOS, into Legacy Modem, the transmit button should
> instead open a full window confirmation dialog.
>
> That confirmation should include multiple checkboxes to confirm specific
> actual emergency conditions, all of which must be met. The popup should
> call out the potential distress transmission, cite relevant laws, and offer
> the buttons Edit message and Transmit now.

## 81. A momentary interruption

> Received text could be brighter, transmitted text could be dimmer. If the
> interruption was strictly momentary, less than 1 second, such as due to
> switching modems, then a thin red line on the waterfall may be appropriate
> to distinguish that.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 75 | [`39747e3d` → `7799280f`][diff75] | `test_legacy_olivia`, `test_legacy_psk`, `test_legacy_discovery` and `test_gui_legacy`. Check the independent FLDigi samples, weak Contestia next to PSK and grouped mode selection. A neighboring PSK signal alone must not produce a Contestia message. |
| 76 | [`44a1a60d` → `7799280f`][diff76] | `test_legacy_frequencies` and `test_gui_legacy`. Try USB and LSB, named presets sharing a dial and a custom frequency. Verify both tabs show the same value, invalid edits fail and receive-only choices leave the transmit settings unchanged. |
| 77 | [`44a1a60d` → `95da73ec`][d75b] | `test_legacy_lowfer` and `test_legacy_tones`. Distinguish QRSS and DFCW, check tone frequency and DCS polarity, and try ambiguous or unrelated audio. Also inspect the waterfall for receive-only observations at the correct frequencies. |
| 78 | [`abb6d93e` → `d1842fb7`][diff78] | `test_gui_legacy_live`, `test_legacy_practice` and `test_gui_legacy_plots`. Key SOS with sidetone off and on. Check the independent audio readout and its position on the plot. Clearing practice or leaving the page must not send any marks over the air. |
| 79 | [`95da73ec` → `ec960efc`][diff79] | `test_gui_legacy_plots`, `test_gui_legacy_live` and `test_gui_legacy`. Follow one signed message from first audio to verification. Check for clipped letters, scattered duplicates or movement while inspecting old rows. Clear both directions without losing a draft or interrupting a send. |
| 80 | [`8e62df4b` → `89b967c4`][diff80] | `test_legacy_sos`, `test_gui_legacy` and `test_gui_legacy_live --morse-sos`. Use the mock radio. Try S.O.S., equivalent Morse groups and ISOSCELES. Check shortcuts, editing, fresh confirmations and that no send begins before review. |
| 81 | [`85c81621` → `d483fa1a`][diff81] | `test_gui_fast`, `test_gui_matrix` and `test_gui_legacy_plots`. Compare 999 ms and 1,000 ms stops. Check one versus five red rows, retained position after scrolling or resizing, text contrast and the first capture after Clear. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 75. Adding the other keyboard modes · changes

- [`39747e3d` → `44a1a60d`][d75a] Extend Olivia and Contestia reception and exercise adjacent signals.
- [`44a1a60d` → `95da73ec`][d75b] Decode the two faster QPSK rates against independent audio.
- [`95da73ec` → `7799280f`][d75c] Separate the mode groups in the selector.

#### 76. Tuning by calling frequency · changes

- [`44a1a60d` → `95da73ec`][d75b] Add calling frequencies, station references and dial calculations.
- [`95da73ec` → `7799280f`][d75c] Label the presets and share custom edits between both tabs.

#### 79. Following a single transmission on the waterfall · changes

- [`95da73ec` → `abb6d93e`][d79a] Add scrollback and keep incoming labels with the moving signal.
- [`abb6d93e` → `ef26cb47`][d79b] Correct scroll direction and wheel steps, then clear both sent and received text.
- [`ef26cb47` → `63b9e8b8`][d79c] Keep a long Olivia transmission together instead of showing fragments.
- [`63b9e8b8` → `ec960efc`][d79d] Place the verified body at the original audio time and keep the last letters visible.

#### 81. A momentary interruption · changes

- [`85c81621` → `345a1199`][d81a] Mark interruptions and distinguish transmitted text from received text.
- [`345a1199` → `d483fa1a`][d81b] Use the elapsed interruption at resume and check both sides of one second.

[diff75]: https://github.com/mirage335-colossus/pumpModem/compare/39747e3df6ed219026aa5898995258480af93fb5...7799280ffcb2b86e2168494c01365955ee345c64
[diff76]: https://github.com/mirage335-colossus/pumpModem/compare/44a1a60d95dbb74661b2933dc522bed08501e5da...7799280ffcb2b86e2168494c01365955ee345c64
[diff78]: https://github.com/mirage335-colossus/pumpModem/compare/abb6d93e7b11dc1ad2add5d31ce553c9899648a5...d1842fb79e48f4ce7f129f78b8e1bad32d826c84
[diff79]: https://github.com/mirage335-colossus/pumpModem/compare/95da73ec63dd33d0e05b3f62190438775182fc52...ec960efc8fa678e8f1a9a8cc8874117d0c7e65eb
[diff80]: https://github.com/mirage335-colossus/pumpModem/compare/8e62df4ba898c6fdf6786de25a199bd294200fba...89b967c4901c37472488c7dfcfa8112026d5c12f
[diff81]: https://github.com/mirage335-colossus/pumpModem/compare/85c81621e26ffa62ea91459f5b6f03e441a585bb...d483fa1a6dd7299876406ebf105f33e9d2132db6
[d75a]: https://github.com/mirage335-colossus/pumpModem/compare/39747e3df6ed219026aa5898995258480af93fb5...44a1a60d95dbb74661b2933dc522bed08501e5da
[d75b]: https://github.com/mirage335-colossus/pumpModem/compare/44a1a60d95dbb74661b2933dc522bed08501e5da...95da73ec63dd33d0e05b3f62190438775182fc52
[d75c]: https://github.com/mirage335-colossus/pumpModem/compare/95da73ec63dd33d0e05b3f62190438775182fc52...7799280ffcb2b86e2168494c01365955ee345c64
[d79a]: https://github.com/mirage335-colossus/pumpModem/compare/95da73ec63dd33d0e05b3f62190438775182fc52...abb6d93e7b11dc1ad2add5d31ce553c9899648a5
[d79b]: https://github.com/mirage335-colossus/pumpModem/compare/abb6d93e7b11dc1ad2add5d31ce553c9899648a5...ef26cb47c10a611c32190328f21f86d87efced0a
[d79c]: https://github.com/mirage335-colossus/pumpModem/compare/ef26cb47c10a611c32190328f21f86d87efced0a...63b9e8b86a3e5d1ddec7a30530c1b5b0f73f985d
[d79d]: https://github.com/mirage335-colossus/pumpModem/compare/63b9e8b86a3e5d1ddec7a30530c1b5b0f73f985d...ec960efc8fa678e8f1a9a8cc8874117d0c7e65eb
[d81a]: https://github.com/mirage335-colossus/pumpModem/compare/85c81621e26ffa62ea91459f5b6f03e441a585bb...345a11995150cd9c25d22a00aa359fd20bbb46b7
[d81b]: https://github.com/mirage335-colossus/pumpModem/compare/345a11995150cd9c25d22a00aa359fd20bbb46b7...d483fa1a6dd7299876406ebf105f33e9d2132db6
