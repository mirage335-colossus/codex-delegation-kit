# pumpModem benchmark · Legacy operation

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 157. Public keys on the air

> Please diligently implement. Intuitive usability is important.
>
> SQIsign-I--v3.0_2026 for Legacy Modem. Amateur Radio Callsign (MANDATORY
> for Legacy Modem signatures). Generate Legacy private/public keyfiles
> ending in `CALLSIGN-YYYY-MM-DD.SQIsign-I--v3.0_2026.key` and
> `CALLSIGN-YYYY-MM-DD.SQIsign-I--v3.0_2026.pub`, nothing to do with the
> keyfiles used by other modems. If there is one private key, the user's
> callsign should be inferred from that short filename.
>
> Transmit signed public key button. Signature checkbox. 'Transmit Signed
> Selected Public Keys' and 'Receive Signed Public Keys'. Signed messages
> should be readable plaintext. An uneditable text box should show the type
> of authentication cipher used if a public key is loaded.
>
> Received signed keys may not override existing keys without permission
> and must not override any key with a private key.
>
> For the web of trust, there should be a tab. A scrollable list of all
> public key files, 'Check all', 'Uncheck all'. By default, the editable
> filter bar field should have `party-*`, greyed out, with the 'Filter'
> checkbox unchecked.
>
> A '!NOT Filter' checkbox and 'Quarantine all' button should be available
> to quarantine all public keyfiles which do not have private keys and which
> match the corresponding filter.
>
> Hovering over an authenticated message in chat or on the waterfall should
> show the public key short filename, copyable to clipboard. A 'quarantine
> public key' button should move that public key and all keys accepted
> through the web of trust exclusively by signature from that public key,
> to a '.quarantine' subdirectory.

## 158. Two open copies of Data Pump

> Keys recently added to the legacy keys directory should be picked up by
> running instances, to support multi-instance use of Data Pump if desired.
>
> Just two Data Pump instances running simultaneously.
>
> If there is one private key, the user's callsign should be inferred from
> that short filename (filling in the text field).

## 159. Previewing a clock adjustment

> Please implement decoding of the time signal, etc, formats, to show up on
> the waterfall. A valid time signal decode can be listed on the map page,
> with a button to hold the latest time, and another button to actually sync
> the system clock to that time (this is so operators can make rational
> considered choices, previewing a time adjustment before accepting it).
>
> The listed time correction should be a +/- milliseconds correction, not an
> absolute number. Please add the time signal frequencies.

## 160. Opening the monitor

> Legacy Monitor should be an option from the modem selection dropdown, which
> should switch back to the chosen modem after a moment of confirmation, and
> have immediately opened the Legacy monitor window.
>
> The order of the modem selection dropdown should be Fast Modem, Matrix
> Modem, Legacy Modem, Legacy Monitor.
>
> Clicking the world map should cause that to go full window until clicked
> again, etc.

## 161. Loopback from the Legacy console

> If Sim / Live tab is live loopback, then the Legacy Modem transmission
> should also transmit a live loopback test, as is the behavior for Fast
> Modem.

## 162. Stations on the world map

> A world map tab would be useful, especially for FT8, FT4, but should also
> accept QTH statements from other radiotelegraphy modes unless disabled by
> checkboxes for FT_, PSK_, Olivia_, Morse, etc.
>
> Please include Olivia 8/250, Olivia 16/1000, Olivia 32/1000, Contestia
> 125/4, Contestia 250/8, Contestia 500/16, Contestia 1000/32, Contestia
> 2000/64 as well.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 157 | [`743b3eb6` → `0e354eeb`][diff157] | Run `test_gui_legacy_keys` and `test_legacy_auth` with temporary stores. Check callsign inference, signed plaintext, approval, replay and duplicate endorsements. Preserve selections across filtering and inversion. Test individual and bulk quarantine. Spare private identities and their aliases. Keep independently trusted keys, then remove the last trusted root and check that dependent keys move too. |
| 158 | [`0e354eeb` → `f9162e48`][diff158] | Run `test_gui_legacy_keys` and `test_legacy_auth` with temporary stores. Try a partial copy, completion, a message immediately after an endorsement and external quarantine. Preserve checked rows and manual callsigns. Also verify inferred callsigns follow directory changes. |
| 159 | [`44a1a60d` → `95da73ec`][diff159] | Run `test_legacy_lf_time` and `test_gui_legacy_clock`. Use the fake setter. Check the signed correction, Hold, Release and confirmation. Try an older observation during a pending request, a denied adjustment, a retune and ended input. Never set the host clock. |
| 160 | [`85c81621` → `345a1199`][diff160] | Run `test_gui_native`, `test_gui_legacy` and `test_gui_legacy_world_map`. Check the monitor opens immediately, the active draft survives and a new explicit choice wins during confirmation. Expand the map, select a point and restore it. |
| 161 | [`85c81621` → `345a1199`][diff160] | Run `test_gui_legacy_live --console-loopback` and `test_gui_legacy`. Verify the simulated microphone stays open through playback, both histories show the message and the selected gain, channel and devices are used. Check cancellation and release. |
| 162 | [`0e354eeb` → `44a1a60d`][diff162] | Run `test_gui_legacy_qth`, `test_gui_legacy_stations` and `test_gui_legacy_world_map`. Check grid and coordinate reports, duplicate suppression and marker selection. Disable Contestia while receiving Olivia. Restore it and check earlier history survives without collecting reports while disabled. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 158. Two open copies of Data Pump · changes

- [`0e354eeb` → `39747e3d`][d158a] Discover complete keys and external trust changes while another instance is running.
- [`abb6d93e` → `d1842fb7`][d158b] Refresh the key list when a message follows an endorsement between directory scans.
- [`eb6e3a75` → `f9162e48`][d158c] Update inferred callsigns across identity and directory changes while preserving manual edits.

#### 162. Stations on the world map · changes

- [`0e354eeb` → `39747e3d`][d158a] Plot received station reports and allow selection by source and location.
- [`39747e3d` → `44a1a60d`][d162b] Recognize the additional keyboard modes and filter Olivia and Contestia independently.

[diff157]: https://github.com/mirage335-colossus/pumpModem/compare/743b3eb638c2197771615f2eea14e3c7aaec550b...0e354eeb013e1f36b4e6851d97d22d65471f867d
[diff158]: https://github.com/mirage335-colossus/pumpModem/compare/0e354eeb013e1f36b4e6851d97d22d65471f867d...f9162e482cf67ab70924b85cd8365d99ba9b5b9b
[diff159]: https://github.com/mirage335-colossus/pumpModem/compare/44a1a60d95dbb74661b2933dc522bed08501e5da...95da73ec63dd33d0e05b3f62190438775182fc52
[diff160]: https://github.com/mirage335-colossus/pumpModem/compare/85c81621e26ffa62ea91459f5b6f03e441a585bb...345a11995150cd9c25d22a00aa359fd20bbb46b7
[diff162]: https://github.com/mirage335-colossus/pumpModem/compare/0e354eeb013e1f36b4e6851d97d22d65471f867d...44a1a60d95dbb74661b2933dc522bed08501e5da
[d158a]: https://github.com/mirage335-colossus/pumpModem/compare/0e354eeb013e1f36b4e6851d97d22d65471f867d...39747e3df6ed219026aa5898995258480af93fb5
[d158b]: https://github.com/mirage335-colossus/pumpModem/compare/abb6d93e7b11dc1ad2add5d31ce553c9899648a5...d1842fb79e48f4ce7f129f78b8e1bad32d826c84
[d158c]: https://github.com/mirage335-colossus/pumpModem/compare/eb6e3a75ca76870c0261bd431341b9cdb51aba07...f9162e482cf67ab70924b85cd8365d99ba9b5b9b
[d162b]: https://github.com/mirage335-colossus/pumpModem/compare/39747e3df6ed219026aa5898995258480af93fb5...44a1a60d95dbb74661b2933dc522bed08501e5da
