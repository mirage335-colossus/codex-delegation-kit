# pumpModem benchmark · Satellite operation

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 47. Starting without satellite predictions

> Please use simulation and implement improvements to demonstrate recovery of
> TO-108 and other such satellites from not having any predictions at all.

## 48. Following the selected satellite

> Search range, automatic corrections, etc, should be automatically applied
> for the satellite currently in use. Please implement automatic configuration
> to the extent possible, instead of manual configuration for what can be done
> automatically, etc.
>
> It is important that this search and Doppler correction, etc, provide a
> reasonably narrow search range typical of SSB without Doppler, for the
> Matrix Modem FSK receiver to use.

## 49. A relay that keeps dropping out

> I thought Matrix Modem was designed to cope with interruption...
>
> TO-108 seems to be approximately 2 seconds on, 5 seconds off. An entire
> word could be missed. Would the receiver also mistake the interruption
> for the end of the message?
>
> Please implement improvements. The specific needs of every satellite
> should be accommodated, RS-44, AO-73, JO-97, etc.

## 50. Keeping time between passes

> Please ensure this Auto clock will successfully keep satellite modems
> synchronized, especially Matrix Modem FSK satellite tab, as this will likely
> be used for paging, and the receiver will need to keep up.
>
> How does the operator reset the Auto clock within the three hour waiting
> period? I would expect the 'Clear received' button to implicitly do this,
> without needing additional controls. Will the receiver return to using the
> system clock without the rejected correction?

## 51. Short Satellite Tunnel messages

> Usually Satellite Tunnel messages will be 50bits, more often less than more,
> with 80bits and larger being rather unusual.
>
> Please change the shared compression dictionary, which Matrix Modem uses,
> and which Satellite Tunnel should use. Please do not otherwise change Matrix
> Modem FSK transmissions.
>
> Please maximize Satellite Tunnel sensitivity particularly for 10bit to 50bit
> messages, including the 10bit 'ab3pi' callsign. Please document the other
> two 10bit available compression dictionary entries as reserved, not to be
> used for ordinary compression, etc.

## 52. A usable SONATE-2 pass

> Please account for realistic SONATE-2 satellite characteristics, tumbling,
> interruption, satellite transmit power, satellite antennas, radiated power,
> etc.
>
> Please use realistic simulation to determine the minimum usable elevation at
> which SONATE-2 provides omnidirectional coverage. Please implement
> comprehensive improvements as appropriate.

## 53. Hearing SO-50

> Regarding Matrix Modem FSK through the ISS and SO-50 FM repeaters...
>
> Please account for realistic SO-50 satellite characteristics, tumbling,
> interruption, radiated power, etc. Please use realistic simulation to
> determine the minimum usable elevation at which SO-50 provides
> omnidirectional coverage. Please implement comprehensive improvements.

## 54. Choosing a receive path

> The IC-7100 IF over USB output has the disadvantage of putting the speaker,
> etc, into FM mode, and it can be better to see how a typical SSB transceiver
> radio would respond.
>
> It might be worth adding a compact dropdown to the transceiver row, to
> control 'Auto', 'Force WideIF'. Legacy SSB/FM voice should stay with
> ordinary AF however. Satellites have too wide of frequency translation error
> and should still use WideIF.
>
> If Fast Modem is receiving from a Legacy selected satellite, then Auto
> should use ordinary AF.

## 55. Updating a standalone installation

> The `update-satellite-predictions.sh` script should be updated to obtain all
> needed predictions, save the predictions files appropriately, and (if source
> code is available, etc), rebuild the Data Pump app with the new predictions
> built-in.
>
> The script may be shipped standalone with only the Data Pump binary. It
> should have its own catalog.

## 56. Rotating the planetarium

> Neither planetarium nor globe view for Satellite Tunnel could be rotated.
> All satellite maps, globes, planetarium views, etc, should update at a
> minimum framerate of at least once per second.
>
> The Satellite Tunnel planetarium view erratically shifts to where clicked in
> a counterintuitive way. The other planetarium views (eg. Screensaver) have
> implemented the correct behavior, which allows the user to click and drag
> around a full 360deg.
>
> Please actually correct this.

## 57. After a transmission

> The transmit button unlocked on the Virtual host, and the message field
> remained greyed out. The only way for an operator to know whether a message
> was received is for the other operator to send a reply.
>
> Matrix Modem console, Matrix Modem satellite, Fast Modem console, Satellite
> Tunnel, should, after successful transmission, clear the previous message
> from the text input field. Only if the transmission was not played at
> baseband/audio, etc, successfully, would the transmitter have a basis for
> considering the message unsent.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 47 | [`fcc34e72` → `7246de1b`][diff47] | `test_gui_recovery_cold_channel` and `test_gui_recovery_cold` with `44881`, `44909` and `43803`. Keep the simulated orbit hidden. Validate on later observations, predict a peak within 120 seconds and leave live predictions untouched. |
| 48 | [`84ae9d15` → `6d8cf54b`][diff48] | `test_satellite_link` and `test_satellite_beacon_track`. Check the acquisition windows for RS-44 and AO-73, including stale predictions. Change satellites, interrupt tracking and restart. Earlier corrections must not move an unrelated downlink. |
| 49 | [`029eaecc` → `61b0dcbf`][diff49] | `test_satellite_interruptions`. Try three starting phases of TO-108’s cycle and a scheduled pass. Recover both words in order and close once. Check RS-44 fades, an AO-73 dropout and a JO-97 frequency step. A full blackout yields neither DATA nor completion. |
| 50 | [`884dc512` → `d2473260`][diff50] | `test_satellite_clock` and `test_satellite_clock_evidence`. Follow drift in both directions across passes. Reject ambiguous slot counts. Clear a pending estimate and check that old buffered observations cannot reinstate it. Verify new evidence can qualify again. |
| 51 | [`25f0592d` → `ca773eb7`][diff51] | `test_compression_short`, `test_matrix_wire_vectors`, `test_tunnel_stream` and `test_tunnel_sensitivity` with `--nano-page` and `--short-page`. Compare [interrupted streams][streams] at equal airtime. Check both reserved entries and unchanged raw Matrix words. Use matching builds for text. |
| 52 | [`ca773eb7` → `6b6776ab`][diff52] | `test_tunnel_sonate` and `test_tunnel_sonate --survey`. Compare actual page delivery with time above the horizon. In the reference week, a 50× page needed 267.2 s, roughly 11° peak above a clear 5° horizon or 25° with a 10° mask. |
| 53 | [`ac0c562f` → `3086b673`][diff53] | `test_satellite_transfer` with `--so50-coverage screen 240 1 80`, `--replay-fm-pass` and `--so50-sparse`. Compare usable elevations with delivered pages. Recover the five words and quiet closure. Check the last usable opening with `test_satellite_monitor --so50-last-opening`. |
| 54 | [`ed1cd42f` → `764dd73d`][diff54] | `test_satellite_transceiver`, `test_gui_legacy_live --satellite` and `test_fast_if_opening`. Switch between Auto and Force WideIF during tracked reception. Legacy data and Matrix satellite retain wide acquisition. Fast returns to ordinary audio in Auto. |
| 55 | [`7205904a` → `fc2b70e3`][diff55] | Run the offline `satellite_updater` CTest with `test_satellite_storage` and the app built. Fill a missing satellite, refresh a stale one and reject unrelated records. Test the two-file installation and stub rebuild. Failed retrieval preserves prior updates. |
| 56 | [`cca4ab66` → `cc7aa705`][diff56] | `test_tunnel_gui` and, under a display or Xvfb, `test_fltk_adapter --tunnel-pointer`. Check one-second refresh and that a click holds still. Drag through a full turn, repaint mid-drag, release and drag again without a jump. |
| 57 | [`cca4ab66` → `2ca923e7`][diff57] | `test_gui_matrix_duplex`, `test_gui_fast_live --audio-reconfiguration` and Linux `test_virtual_tunnel`. Check both Matrix modes. Clear the submitted draft after playback. Preserve unsent text on failed open, cancellation, failed drain or a partial page. Allow a new message without an acknowledgement. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 50. Keeping time between passes · changes

- [`884dc512` → `77bc97fb`][d50a] Estimate clock error from satellite reception and give the operator time to reject it.
- [`77bc97fb` → `cd1fa9b6`][d50b] Follow drift across a slot boundary when the timing is unambiguous.
- [`cd1fa9b6` → `cb055698`][d50c] Discard the estimate and resume on system time when received history is cleared.
- [`cb055698` → `d2473260`][d50d] Check sparse observations from different passes and bound extrapolation.

#### 51. Short Satellite Tunnel messages · changes

- [`25f0592d` → `135b2c0f`][d51a] Give `ab3pi` one shared ten-bit text code and improve Tunnel interleaving. Older builds can read the same words as different text.
- [`135b2c0f` → `ca773eb7`][d51b] Check weak reception across message lengths and interrupted streams.

#### 53. Hearing SO-50 · changes

- [`ac0c562f` → `db64aaad`][d53a] Carry Matrix FSK through the FM repeaters.
- [`db64aaad` → `25f0592d`][d53b] Model varying relay conditions and measure usable elevations.
- [`f257f16e` → `0514de20`][d53c] Extend SO-50 reception to the weaker scheduled cases.
- [`2dc066c3` → `3086b673`][d53d] Check sparse reception and the final usable start in a pass.

#### 54. Choosing a receive path · changes

- [`ed1cd42f` → `f09a7b5a`][d54a] Add the shared selector and keep voice on ordinary audio.
- [`bc0b4abe` → `d5adeeb1`][d54b] Carry the satellite receive path through Fast acquisition.
- [`d5adeeb1` → `764dd73d`][d54c] Keep Fast on the narrow path in Auto to avoid locking to adjacent traffic.

#### 56. Rotating the planetarium · changes

- [`cca4ab66` → `7205904a`][d56a] Allow globe and sky rotation.
- [`fc2b70e3` → `2ca923e7`][d56b] Keep the map updating while the radio is transmitting.
- [`2ca923e7` → `ced2d2a5`][d56c] Start motion from the visible camera, even during automatic tracking.
- [`ced2d2a5` → `cc7aa705`][d56d] Reproduce successive drags in the desktop window and reset the starting point on each press.

#### 57. After a transmission · changes

- [`cca4ab66` → `7205904a`][d56a] Release completed Tunnel pages and distinguish a partial send that can resume.
- [`fc2b70e3` → `2ca923e7`][d56b] Tie clearing to playback of the submitted draft across all four transmitters.

[diff47]: https://github.com/mirage335-colossus/pumpModem/compare/fcc34e72ba63faf20c2d5ff108e4b539ab438840...7246de1b9cfa3daf2b4edd20c12d4d10250e0689
[diff48]: https://github.com/mirage335-colossus/pumpModem/compare/84ae9d15043e3e0652b27576c144c1755b92399f...6d8cf54ba090fbc540733593b678985b843fbb37
[diff49]: https://github.com/mirage335-colossus/pumpModem/compare/029eaecc9d618ec02d53c50e1f210b13b7afdca0...61b0dcbfe817fea41ceeabbd03094f8987b8ee58
[diff50]: https://github.com/mirage335-colossus/pumpModem/compare/884dc512336f062e73c64155129fc6438685488e...d247326077adfbcdfeed84bea537a96d0bccf82c
[diff51]: https://github.com/mirage335-colossus/pumpModem/compare/25f0592d492202c56c90e547fd0c38d8a8a2ff08...ca773eb79cc896f88d063e88a85d54737d269c9d
[diff52]: https://github.com/mirage335-colossus/pumpModem/compare/ca773eb79cc896f88d063e88a85d54737d269c9d...6b6776abe17b7ddbab260177bd68d4ffcb01d173
[diff53]: https://github.com/mirage335-colossus/pumpModem/compare/ac0c562fd52c16d6ee7c9b60b7896ca47833efb4...3086b6731f9ff33b6c03d30fdf254fee4a59ba33
[diff54]: https://github.com/mirage335-colossus/pumpModem/compare/ed1cd42f5202683ad6e2dea428ef7306c050e9c7...764dd73daa32055c626dab8e788e147e68e05f14
[diff55]: https://github.com/mirage335-colossus/pumpModem/compare/7205904a01fbbecc23d7b70461a346f42eb65300...fc2b70e3d5d682a938bf9ab370e0cb5978eec15a
[diff56]: https://github.com/mirage335-colossus/pumpModem/compare/cca4ab66bd1796b778b99e97ee53c1898e764ff3...cc7aa7056aead415a54d074a89db21b94bf2b5e2
[diff57]: https://github.com/mirage335-colossus/pumpModem/compare/cca4ab66bd1796b778b99e97ee53c1898e764ff3...2ca923e7591f83dfaa25edabfa54df061f4ad5e4
[d50a]: https://github.com/mirage335-colossus/pumpModem/compare/884dc512336f062e73c64155129fc6438685488e...77bc97fb2f716d991c2e7cc24ad6652464824ae3
[d50b]: https://github.com/mirage335-colossus/pumpModem/compare/77bc97fb2f716d991c2e7cc24ad6652464824ae3...cd1fa9b6549cf151400b659ce29789bb6a04acc9
[d50c]: https://github.com/mirage335-colossus/pumpModem/compare/cd1fa9b6549cf151400b659ce29789bb6a04acc9...cb055698cc5d9e704184f2cb450d4bcff7807b6d
[d50d]: https://github.com/mirage335-colossus/pumpModem/compare/cb055698cc5d9e704184f2cb450d4bcff7807b6d...d247326077adfbcdfeed84bea537a96d0bccf82c
[d51a]: https://github.com/mirage335-colossus/pumpModem/compare/25f0592d492202c56c90e547fd0c38d8a8a2ff08...135b2c0f63c480f5bc630cf6ee3b7819b7888181
[d51b]: https://github.com/mirage335-colossus/pumpModem/compare/135b2c0f63c480f5bc630cf6ee3b7819b7888181...ca773eb79cc896f88d063e88a85d54737d269c9d
[d53a]: https://github.com/mirage335-colossus/pumpModem/compare/ac0c562fd52c16d6ee7c9b60b7896ca47833efb4...db64aaad3e928a6c558438320d6cd5e9bda1b2d2
[d53b]: https://github.com/mirage335-colossus/pumpModem/compare/db64aaad3e928a6c558438320d6cd5e9bda1b2d2...25f0592d492202c56c90e547fd0c38d8a8a2ff08
[d53c]: https://github.com/mirage335-colossus/pumpModem/compare/f257f16ede84c8235d1ad90d4e014c70fee81e3c...0514de20f2f81b86ebf83eb1d837fbd5c7486e5d
[d53d]: https://github.com/mirage335-colossus/pumpModem/compare/2dc066c318a244110c1eafb16ede6ae54525ce7f...3086b6731f9ff33b6c03d30fdf254fee4a59ba33
[d54a]: https://github.com/mirage335-colossus/pumpModem/compare/ed1cd42f5202683ad6e2dea428ef7306c050e9c7...f09a7b5a15156c5e5b20080fa7c598dcf80023de
[d54b]: https://github.com/mirage335-colossus/pumpModem/compare/bc0b4abeef68094c7b58c43a91cebafa1179a35a...d5adeeb14b66682ff272ae7a17c62e6e1c6782df
[d54c]: https://github.com/mirage335-colossus/pumpModem/compare/d5adeeb14b66682ff272ae7a17c62e6e1c6782df...764dd73daa32055c626dab8e788e147e68e05f14
[d56a]: https://github.com/mirage335-colossus/pumpModem/compare/cca4ab66bd1796b778b99e97ee53c1898e764ff3...7205904a01fbbecc23d7b70461a346f42eb65300
[d56b]: https://github.com/mirage335-colossus/pumpModem/compare/fc2b70e3d5d682a938bf9ab370e0cb5978eec15a...2ca923e7591f83dfaa25edabfa54df061f4ad5e4
[d56c]: https://github.com/mirage335-colossus/pumpModem/compare/2ca923e7591f83dfaa25edabfa54df061f4ad5e4...ced2d2a5b7d73037d18eabe0ff9ed2b868ed838e
[d56d]: https://github.com/mirage335-colossus/pumpModem/compare/ced2d2a5b7d73037d18eabe0ff9ed2b868ed838e...cc7aa7056aead415a54d074a89db21b94bf2b5e2
[streams]: https://github.com/mirage335-colossus/pumpModem/blob/ca773eb79cc896f88d063e88a85d54737d269c9d/docs/satellite-tunnel.md#matched-weak-page-checks-after-joint-header-and-body-scoring
