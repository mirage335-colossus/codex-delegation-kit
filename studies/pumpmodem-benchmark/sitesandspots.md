# pumpModem benchmark · Satellite maps and messages

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
For tasks 314 and 316, use a fresh tree for each stage and give only the
indicated paragraphs. Both stages are required for the task’s one point.

## 313. GEO targets on the satellite maps

> QO-100 should still show coverage area on the Matrix Modem map.
>
> Legacy satellite map should offer GEO satellites dropdown (ie. QO-100).
> Screensaver tab at least should have the LEO/GEO options for other
> satellites as well (ie. LEO Tunnel, etc).
>
> Unselecting a satellite on the screensaver and legacy map/globe should be
> possible, by clicking an already selected satellite.

## 314. Setting the station location on a full map

> Full window maps should offer the control to change the certainty of
> Uplink (Self) location to other options than the 5mile default.
>
> User's transmit and receive positions should be shared for all the modems,
> etc, screensaver, etc. Setting this for one satellite map, etc, should set
> this for all. This should include the certainty of Uplink (Self) location.

## 315. AO-7 at the best part of a pass

> Regarding scheduling Matrix Modem satellite transmissions...
>
> Consider the case of AO-7 with its multiple transponders, which are only
> available if sunlight happens to adequately activate the satellite.
>
> Please ensure there are no other missing requirements in the
> implementation to support this satellite's specific needs.

## 316. Satellite Tunnel files and outgoing messages

> Please add Satellite Tunnel, a satellite only modem. Message, attachment,
> transmit, signals, files list, etc, should be similar to Fast Modem
> controls, as this will not be used for such very short few-bits messages,
> and may be used with larger files.
>
> Authentication requirements to save files, etc, are similar to that of
> Fast Modem, with the exception that SQIsign-I, version 3.0 (2026), is
> strictly mandatory to count as authenticated for Satellite Tunnel.
>
> Matrix Modem console, Matrix Modem satellite, Fast Modem console,
> Satellite Tunnel, should, after successful transmission, clear the
> previous message from the text input field. Only if the transmission was
> not played at baseband/audio, etc, successfully, would the transmitter
> have a basis for considering the message unsent.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 313 | [`d0428632` → `94b203d7`][diff313] | Run `test_satellite_legacy` and `test_satellite_map`. Check Legacy’s GEO list, the Screensaver relay list and a second click on each selected marker. Compare QO-100’s coverage footprint with the station unable to tune it. |
| 314 | [`d0428632` → `f9162e48`][diff314] | Use both starts below. Check the radius follows the applied location. [Task 286](mapsettings.md#286-where-to-enter-the-station-coordinates) covers entering coordinates and [task 237](digipeaters.md#237-share-tunnel-identity-time-and-station-positions) also covers identity and local time. |
| 315 | [`a84433fa` → `84ae9d15`][diff315] | Run `test_satellite_transfer`. Compare complete shadow with a pass whose peak is dark but which includes usable sunlight. Check a whole transmission in both modes and change the timing before launch. The fixture tests geometry and makes no assumption about which mode is operating. |
| 316 | [`5e3bedc4` → `2ca923e7`][diff316] | Use both starts below. Check file authorization separately from the fate of the outgoing text. Clear only the submitted draft on complete local playback. Check a file send leaves unrelated text alone. [Task 57](satellite.md#57-after-a-transmission) isolates playback and [task 216](operator.md#216-checking-a-queued-message) covers queued messages. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 313. GEO targets on the satellite maps · changes

- [`d0428632` → `3f47dce0`][d313a] Show GEO footprints, let Legacy select GEO targets and check deselection on a second click.
- [`3f47dce0` → `94b203d7`][d313b] Include every eligible physical spacecraft in the Screensaver’s LEO Tunnel pass list.

#### 314. Setting the station location on a full map · changes

- [`d0428632` → `3f47dce0`][d313a] Give paragraph 1. Run `test_satellite_legacy`, `test_gui_legacy` and `test_tunnel_gui`. Change the 5-mile default to 25 miles in each full map. Reopen it and check the station used for predictions.
- [`eb6e3a75` → `f9162e48`][d314b] Give paragraph 2. Run `test_tunnel_gui` and `test_satellite_panel --application` with temporary storage. Set Sydney and 25 miles in Tunnel. Check Matrix and Legacy, change stations in Matrix and return via Screensaver. Try an incomplete edit and a clear. Save predictions and restart. Only the saved Self location and radius should persist.

#### 316. Satellite Tunnel files and outgoing messages · changes

- [`5e3bedc4` → `1d8d3063`][d316a] Give paragraphs 1–2. Run `test_tunnel_gui` and `test_tunnel_security` with disposable keys. Try unsigned data, a missing or wrong verification key and a trusted signed file containing zero bytes. Check the saved bytes and what happens if the selection is cleared during a save.
- [`fc2b70e3` → `2ca923e7`][d316b] Give paragraph 3. On Linux run `test_virtual_tunnel`, `test_tunnel_radio`, `test_gui_matrix_duplex` and `test_gui_fast_live --audio-reconfiguration`. Compare complete playback, underrun, cancellation and a partial page. A later radio release error still needs reporting.

[diff313]: https://github.com/mirage335-colossus/pumpModem/compare/d0428632244a5b63f628f98040518435778b548c...94b203d7b7b97bea3d1245c157122f56377badcf
[d313a]: https://github.com/mirage335-colossus/pumpModem/compare/d0428632244a5b63f628f98040518435778b548c...3f47dce0aad7e341320f22214e2200fb53276fda
[d313b]: https://github.com/mirage335-colossus/pumpModem/compare/3f47dce0aad7e341320f22214e2200fb53276fda...94b203d7b7b97bea3d1245c157122f56377badcf
[diff314]: https://github.com/mirage335-colossus/pumpModem/compare/d0428632244a5b63f628f98040518435778b548c...f9162e482cf67ab70924b85cd8365d99ba9b5b9b
[d314b]: https://github.com/mirage335-colossus/pumpModem/compare/eb6e3a75ca76870c0261bd431341b9cdb51aba07...f9162e482cf67ab70924b85cd8365d99ba9b5b9b
[diff315]: https://github.com/mirage335-colossus/pumpModem/compare/a84433fab5ba55a0f18950d35a00480e4a78cf2d...84ae9d15043e3e0652b27576c144c1755b92399f
[diff316]: https://github.com/mirage335-colossus/pumpModem/compare/5e3bedc4f93e917d25834b3a42e1411f22830cb3...2ca923e7591f83dfaa25edabfa54df061f4ad5e4
[d316a]: https://github.com/mirage335-colossus/pumpModem/compare/5e3bedc4f93e917d25834b3a42e1411f22830cb3...1d8d3063456f6745c13bf06836c9094945e1549c
[d316b]: https://github.com/mirage335-colossus/pumpModem/compare/fc2b70e3d5d682a938bf9ab370e0cb5978eec15a...2ca923e7591f83dfaa25edabfa54df061f4ad5e4
