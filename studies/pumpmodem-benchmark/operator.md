# pumpModem benchmark · Operating the desktop application

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 213. Showing the estimated transmit time

> Estimated transmit time should be displayed for Legacy Modem.

## 214. Scrolling through the satellites

> Scrolling around the Legacy Modem satellites list area caused a crash.
>
> Mouse wheel over the list, then the app closed. Default build
> (`build/dev/datapump-gui`).

## 215. Starting a second map

> Choosing 'Matrix Modem' or 'Legacy Modem' from the Modem selector dropdown
> should go to the respective Console tab. A 'Satellite Radiotelegraphy'
> option should be added below Legacy Modem and should go to the Legacy
> Modem satellite tab.
>
> A 'Screensaver' option should be added to the top, which should show the
> full map/globe and satellite passes list of Legacy Modem. The satellites
> should be selectable on both the map and the 3D globe, but only for
> visualization purposes. The screensaver should have an LEO/GEO dropdown,
> with LEO the default.
>
> The 'Screensaver' should now be the default. The operator may need to run
> a second instance to just check the satellite map, etc. No audio devices
> should be claimed. This should use negligible computing.

## 216. Checking a queued message

> The scheduled message for Matrix Modem satellite tab should remain
> visible, albeit greyed out, until actually sent, so the operator can see
> and recheck what is planned to be sent.
>
> Only if the transmission was not played at baseband/audio, etc,
> successfully, would the transmitter have a basis for considering the
> message unsent.
>
> Clear received should also clear the maps of spots. Operators may be
> trying to distinguish spots from a new configuration, etc, and may prefer
> to erase the previous spots.

## 217. Why is Transmit greyed out?

> If a transmit button is greyed out, a tooltip preferably should explain
> why (eg. Legacy Modem satellite configured to voice instead of data).

## 218. Copying a received message

> For Matrix Modem console, Matrix Modem satellite, Satellite Tunnel, double
> clicking should copy an eligible message to clipboard.

## 219. Tuning and noise controls for a terrestrial virtual station

> Default shift frequency for Virtual transceivers should be 1.853500 MHz.
>
> Time acceleration dropdown could be more compact. The units are already in
> time, so 'Acc' should be an adequate abbreviation.
>
> The Added noise dropdown could be more compact. A label of 'Noise' should
> suffice, the units are already obviously relative.
>
> Spread dropdown for Virtual transceivers could be more compact, no more
> than the length of the 'HF moderate' prefix of the dropdown options. The
> full information about the spread is already available by clicking the
> dropdown and seeing the selected option in the list.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 213 | [`44a1a60d` → `95da73ec`][diff213] | Run CTest cases `legacy_duration` and `gui_legacy`. Compare estimated sample counts with actual transmitter output across supported modes, including Morse and FT8/FT4, plus multiline and invalid input. In the GUI, change the draft and modulation and verify the displayed estimate follows the current choice. |
| 214 | [`6d8cf54b` → `b8f781d1`][diff214] | Run CTest case `gui_adapter_conformance` with FLTK. Scroll over a list that fits and one that overflows. The first should let the page move. The second should scroll just its rows. Wheel events over the waterfall should still reach it. |
| 215 | [`9ed21c58` → `d1216498`][diff215] | Run `test_gui_native`, `test_satellite_legacy` and `test_satellite_transceiver`. Verify launch and selector order, both projections, selection and return to each modem. Check an idle map instance avoids radio polling and audio access. Compare idle CPU with active reception. |
| 216 | [`61b0dcbf` → `2ca923e7`][diff216] | Run `test_satellite_transceiver`, `test_satellite_panel --application`, `test_gui_matrix_duplex` and `test_gui_legacy_live --cross-modem-clear`. Check a queued message and file through a modem change and cancellation. Compare failed and completed playback. Clearing Matrix reception should remove the map spots and keep the Legacy transcript. |
| 217 | [`117bd3c2` → `e6ee8844`][diff217] | Run `test_gui_legacy`, `test_gui_fast`, `test_gui_matrix` and `test_tunnel_gui`. Change Legacy Satellite from Voice to data with an empty draft. The reason should change immediately. Resolve the remaining issue and check the hint disappears. Check other modems and cancellation too. |
| 218 | [`cc7aa705` → `f2b5be00`][diff218] | Run `test_gui_matrix --message-copy`, `test_gui_interactions` and `test_tunnel_gui`. Single-click selects. Double-click copies the complete permitted text once. Try paged text, incomplete messages, files and unsigned Tunnel pages. Clear the history with a copy pending. |
| 219 | [`38b0195b` → `117bd3c2`][diff219] | Run `test_virtual_gui`. Check the shared starting dial across modems, the compact acceleration, noise and spread controls, and the full spread choices when opened. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 216. Checking a queued message · changes

- [`61b0dcbf` → `39619d4b`][d216a] Keep a read-only preview until the send finishes, restore the draft on cancellation and clear shared map spots.
- [`fc2b70e3` → `2ca923e7`][d216b] Use actual playback completion to decide whether to consume the submitted draft. Check a failed audio drain and a completed scheduled send.

[diff213]: https://github.com/mirage335-colossus/pumpModem/compare/44a1a60d95dbb74661b2933dc522bed08501e5da...95da73ec63dd33d0e05b3f62190438775182fc52
[diff214]: https://github.com/mirage335-colossus/pumpModem/compare/6d8cf54ba090fbc540733593b678985b843fbb37...b8f781d1bcaa048706a71f0c580f873f363b2949
[diff215]: https://github.com/mirage335-colossus/pumpModem/compare/9ed21c5886be2808a4918b50a8afe1926cebdc78...d121649853957cc705af99539a35f7309efb8cdf
[diff216]: https://github.com/mirage335-colossus/pumpModem/compare/61b0dcbfe817fea41ceeabbd03094f8987b8ee58...2ca923e7591f83dfaa25edabfa54df061f4ad5e4
[d216a]: https://github.com/mirage335-colossus/pumpModem/compare/61b0dcbfe817fea41ceeabbd03094f8987b8ee58...39619d4b51d88ee359cfcfa200c076d63ab7978d
[d216b]: https://github.com/mirage335-colossus/pumpModem/compare/fc2b70e3d5d682a938bf9ab370e0cb5978eec15a...2ca923e7591f83dfaa25edabfa54df061f4ad5e4
[diff217]: https://github.com/mirage335-colossus/pumpModem/compare/117bd3c276075606fe2fa224c6814a4041920592...e6ee88443f9d1fb1b7ced7bfda5cb29812524c89
[diff218]: https://github.com/mirage335-colossus/pumpModem/compare/cc7aa7056aead415a54d074a89db21b94bf2b5e2...f2b5be0037a3d2f866e3fed3aad013b8593203f0
[diff219]: https://github.com/mirage335-colossus/pumpModem/compare/38b0195b68b418564bbf8d7e2cd28c6fc7208e4b...117bd3c276075606fe2fa224c6814a4041920592
