# pumpModem benchmark · Satellite maps and shared predictions

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 284. Did the simulation wait for a pass?

> Run simulation seems to show successful communication without having to
> wait for a satellite path, which suggests that simulation is not at all
> realistic.
>
> Switching back to the Matrix Modem Console tab, etc, should give back
> control (eg. of frequency, etc) to those.

## 285. Seeing tomorrow’s pass without waiting

> Satellite maps and globes should show sunlight.
>
> Satellite tracks are easily calculated. Satellite maps and globes should
> always show horizontal scroll bar, scrolling over the next 24 hours. If a
> simulation in progress has filled in some FT4 spots, these can be shown or
> not on the map according to whether those spots had happened in simulation
> by the time of the horizontal scrollbar (allowing visualization of the
> dots emerging from a satellite pass).
>
> Simulation is slow to generate this future satellite movement, doing so
> alongside computationally intense receiver simulation. This should allow
> visualizing the calculated satellite movement without waiting for
> computationally intense simulation.

## 286. Where to enter the station coordinates

> Regarding Satellite Tunnel...
>
> Full map button should be 'Full Map and Coordinates', and this button
> should be close to the map. Locations should be Uplink (Self), Downlink
> (Other). Self/Other location should be possible to set from all of the
> preset locations, as well as latitude/longitude coordinates for each.
>
> Matrix Modem satellite tab map should also now follow the same improved UI
> scheme.
>
> The lat long coordinates and such go on the full window map, not on the
> console.

## 287. One place for satellite predictions

> A Satellite Predictions dropdown option near the bottom of the list for
> the Modem Selection dropdown, just before the Satellite Recovery option,
> can absorb all the satellite predictions controls - the files, a tab for
> the Matrix Modem satellite predictions controls, a tab for the Satellite
> Tunnel satellite predictions controls (active probes, confirm 3 quiet
> passes, RX scan dropdown).
>
> All the satellite modems - Matrix Modem satellite, Satellite Tunnel,
> Legacy Modem satellite - should use the configuration, management, etc,
> established by this unified Satellite Predictions page, just as all now
> respect the transceiver controls row.

## 288. Listening between Satellite Tunnel transmissions

> Default source for Satellite Tunnel is always Live audio...
>
> As usual, Satellite Tunnel should be listening whenever not transmitting.
> Manual should be selectable, similar to as is the case for Matrix Modem
> satellite, and should cause the receiver to free run in that situation.

## 289. Scanning satellites while other passes are idle

> When Matrix Modem satellite tab is not in the midst of receiving or
> transmitting a possible Matrix Modem transmission - which happens for only
> a central portion of a satellite pass - the remaining satellite pass
> should always be spent scanning for FT4, onboard beacons, etc, to maintain
> predictions.
>
> If multiple satellites are overhead simultaneously, eligible for satellite
> predictions improvement observation, and a Matrix Modem
> transmission/reception window is not in effect, then FT4, onboard beacons,
> etc, should be aggressively scanned for across all eligible satellites.
>
> Saving predictions should save all formats simultaneously. The
> transmission and reception scheduler should always use the latest
> predictions.

## 290. A simpler set of modem controls

> Simple mode. Hides helper carrier, hides Matrix satellite tab, hides
> Tunnel Satellite, hides and defaults Matrix Clock sync, hides Satellite
> Predictions page, hides Developer mode checkbox. Unchecked by default for
> now.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.
See [related map tasks](passpanel.md#related-map-tasks) for the earlier
controls and the final checks across views.

| Task | Before → After | What to check at After |
|---|---|---|
| 284 | [`4571c0d8` → `c875d723`][diff284] | Run `test_satellite_panel`. Try Austin to Sydney, then a nearby station. Check no shared pass, a future pass, cancellation and switching back to Console. Advance the simulated clock and verify the eventual recorded pass without opening an audio device. |
| 285 | [`b8f781d1` → `aa871791`][diff285] | Run `test_satellite_map`, `test_satellite_panel`, `test_satellite_legacy` and `test_satellite_illumination`. Inspect daylight and satellite positions at different times in Matrix and Legacy before running a simulation. Then scrub across a decoded contact and check when its dot appears. |
| 286 | [`74422ce4` → `d0428632`][diff286] | Run `test_satellite_panel --application`, `test_satellite_panel --maps` and `test_tunnel_gui`. In both modems use presets, type coordinates and place the two stations on the map. Check compact maps, stale clicks, dragging and leaving an unapplied edit. |
| 287 | [`74422ce4` → `d0428632`][diff286] | Run `test_satellite_panel --application`, `test_tunnel_gui --all`, `test_satellite_storage` and `test_satellite_legacy`. Change a prediction file and switch among Matrix, Tunnel and Legacy. Check the selected source, forecasts and saved changes in each view. |
| 288 | [`74422ce4` → `d0428632`][diff286] | Run `test_tunnel_gui --all`. Check the initial source, Manual reception, disconnection and retry. Start and stop a test suite, switch to Simulation and visit Predictions. Check audio ownership, resumption of listening and whether probes can start without operator action. |
| 289 | [`884dc512` → `728da848`][diff289] | Run `test_satellite_passive`, `test_satellite_panel --application` and `test_satellite_storage`. Check competing passes, a silent target, a crowded blind sweep and a protected Matrix window. Compare saved predictions and the next scheduled pass. Test the scan schedule separately from long-term accuracy. |
| 290 | [`d0428632` → `3f47dce0`][diff290] | Run `test_satellite_transceiver`, `test_gui_matrix` and `test_tunnel_gui`. Enable the advanced settings first. Enter Simple mode, try stale selections and switch among the remaining modems. Check the Matrix defaults, then leave Simple mode and inspect the restored controls. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 289. Scanning satellites while other passes are idle · changes

- [`884dc512` → `77bc97fb`][d289a] Allocate idle time to passive observation across simultaneous passes.
- [`77bc97fb` → `cd1fa9b6`][d289b] Sweep the passband when predictions go stale and resume after interruptions.
- [`cb055698` → `d2473260`][d289c] Check displaced beacons, intermittent reception and competing search windows.
- [`74422ce4` → `d0428632`][diff286] Connect survey choices to the shared satellite controls.
- [`2698c2e9` → `728da848`][d289e] Save the latest observations for Matrix, Legacy and Tunnel together from the shared page.

[diff284]: https://github.com/mirage335-colossus/pumpModem/compare/4571c0d83b528d9037b292a024455b4da2864f74...c875d723135a5a4e9e9fc54f0618cfffce8c2d7a
[diff285]: https://github.com/mirage335-colossus/pumpModem/compare/b8f781d1bcaa048706a71f0c580f873f363b2949...aa871791f9ce6ebe00e4e04d1fea3aa753141d9c
[diff286]: https://github.com/mirage335-colossus/pumpModem/compare/74422ce4b5b9578f9dbe1052d3094f25879f09c6...d0428632244a5b63f628f98040518435778b548c
[diff289]: https://github.com/mirage335-colossus/pumpModem/compare/884dc512336f062e73c64155129fc6438685488e...728da848f5074e24062f90800d4a00a4fb920421
[d289a]: https://github.com/mirage335-colossus/pumpModem/compare/884dc512336f062e73c64155129fc6438685488e...77bc97fb2f716d991c2e7cc24ad6652464824ae3
[d289b]: https://github.com/mirage335-colossus/pumpModem/compare/77bc97fb2f716d991c2e7cc24ad6652464824ae3...cd1fa9b6549cf151400b659ce29789bb6a04acc9
[d289c]: https://github.com/mirage335-colossus/pumpModem/compare/cb055698cc5d9e704184f2cb450d4bcff7807b6d...d247326077adfbcdfeed84bea537a96d0bccf82c
[d289e]: https://github.com/mirage335-colossus/pumpModem/compare/2698c2e9f9b1044480e8932d1864f19e17ce6b0d...728da848f5074e24062f90800d4a00a4fb920421
[diff290]: https://github.com/mirage335-colossus/pumpModem/compare/d0428632244a5b63f628f98040518435778b548c...3f47dce0aad7e341320f22214e2200fb53276fda
