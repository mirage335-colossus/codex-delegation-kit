# pumpModem benchmark · Satellite maps and recovery

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 220. Play the satellite map timeline at the right rate

> Satellite Tunnel satellite map should have the usual horizontal scrollbar.
>
> Whenever the horizontal scroll is released, the map/globe/planetarium/etc
> should progress in realtime. It should be possible to see the rate at
> which satellites will pass across the sky.
>
> In an ordinary simulation, only if the scrollbar is at the position of
> keeping up with the simulation, may it run at a speed other than
> real-time. The point is to be able to browse to some time in the future,
> or to a previous point in the simulation, and see the progression in
> real-time.
>
> If virtual transceivers are used during time acceleration, satellite map
> horizontal scrollbar current time, and rate of progression of time, etc,
> should follow the current virtual time.

## 221. Keep RX quick picks aligned on the full map

> Regarding Matrix Modem satellite...
>
> RX quick pick dropdown should be on the same row and relative position on
> the full window map as it is on the tab view.

## 222. Allow deliberate use of FO-29

> Regarding Matrix Modem satellite...
>
> FO-29 may be unselected by default but should still be possible to use
> (eg. in emergency). The courtesy is there to prevent the more serious
> concern of permanent satellite damage.

## 223. Recovering a satellite

> Please add and comprehensively implement a Modem selection dropdown option
> for Satellite Recovery, as the last option. This feature should be
> Developer mode only. There should be a warning at the top that every
> satellite needing rescue is itself a possibly incomparable untested new
> situation.
>
> This should offer another satellite map, visualizing the current satellite
> predictions, and a list of selectable satellites. Please attempt to
> transmit and receive FT4, including receiving mere FT4 fragments, and
> piecing together what FT4 transmission fragments from separate FT4
> transmissions have overlapping content, etc, that could plausibly belong
> to the same transmitter.
>
> A checkbox should be provided to send one non-repeated occasional random
> frequency FT4 transmission to each of the selected satellites, using a CQ
> generated from my configured callsign and grid. Default approximately 1%
> total across selected satellites. At other times scan across the widest
> plausible frequency range. Amateur HF/VHF/UHF by default, also HF/VHF/UHF
> and Incl. microwave.
>
> Please use simulations, eg. TO-108 with a weakened transmitter.

## 224. Maintaining a recovered prediction

> A degraded satellite may not respond except for many days at a time.
>
> Once a satellite is recovered, there should be an option to continue
> maintaining and improving the satellite predictions for that satellite, to
> give the users time to reimplement, if needed, software, etc, for useful
> communications through that satellite.
>
> Please use simulations, etc, implement improvements, etc.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 220 | [`3f47dce0` → `2ca923e7`][diff220] | Run `test_satellite_panel --maps`, `test_satellite_legacy` and `test_tunnel_gui`. Compare Matrix, Legacy, Screensaver and Tunnel. Hold the cursor still during a drag. Compare a released preview and a return to live time in an ordinary simulation, then with a virtual station clock. Try acceleration, pause and rewind. Check that browsing leaves radio tuning unchanged. |
| 221 | [`0649e938` → `a0560dc9`][diff221] | Run `test_satellite_panel`. At widths of 1194, 1244 and 1920 pixels, compare the RX quick pick and radius relative to the map in both views. The expanded RX controls should fit on one row above the map without overlap. Check that placing RX leaves TX unchanged. |
| 222 | [`9ab94305` → `fc5c30df`][diff222] | Run `test_satellite_panel`. Check FO-29 starts unselected, can be deliberately selected for an eligible Matrix operation, and remains subject to the existing courtesy behavior. |
| 223 | [`2b5a9b13` → `fcc34e72`][diff223] | Run `test_gui_recovery`, `test_gui_recovery_search`, `test_legacy_ft4_recovery` and `test_gui_recovery_simulation`. Check the Developer gate, map, simulated coverage, aggregate duty and cooldown. Combine consistent partial FT4 observations. Reject duplicates, conflicting prefixes, stale evidence and noise. Leave physical devices closed. |
| 224 | [`7246de1b` → `9d7aef66`][diff224] | Run `test_gui_recovery_maintenance`. Enable maintenance for a recovered TO-108 fit, stop and resume. Try another site, receiver and simulation context. Keep the established solution when a challenger is worse or lacks an independent later pass. Accept a confirmed improvement. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 220. Play the satellite map timeline at the right rate · changes

- [`3f47dce0` → `94b203d7`][d220a] Play history and future previews at 1× during an ordinary accelerated simulation. Keep expired observations out of the display.
- [`fc2b70e3` → `2ca923e7`][d220b] Add the Tunnel scrollbar. Follow the actual virtual clock across views, retaining the preview offset until a rewind or return to live time.

[diff220]: https://github.com/mirage335-colossus/pumpModem/compare/3f47dce0aad7e341320f22214e2200fb53276fda...2ca923e7591f83dfaa25edabfa54df061f4ad5e4
[d220a]: https://github.com/mirage335-colossus/pumpModem/compare/3f47dce0aad7e341320f22214e2200fb53276fda...94b203d7b7b97bea3d1245c157122f56377badcf
[d220b]: https://github.com/mirage335-colossus/pumpModem/compare/fc2b70e3d5d682a938bf9ab370e0cb5978eec15a...2ca923e7591f83dfaa25edabfa54df061f4ad5e4
[diff221]: https://github.com/mirage335-colossus/pumpModem/compare/0649e93804deaf344789999df9e99a063bf40a44...a0560dc92abbf144c73667481b720b0f845803e0
[diff222]: https://github.com/mirage335-colossus/pumpModem/compare/9ab94305ad4a9422333114df4534c161f3ba0fdf...fc5c30df03a88a66a8c1fa195ef8edf4b29b82c3
[diff223]: https://github.com/mirage335-colossus/pumpModem/compare/2b5a9b138af4ba7e9a1450747fc5b37c2cd92a8e...fcc34e72ba63faf20c2d5ff108e4b539ab438840
[diff224]: https://github.com/mirage335-colossus/pumpModem/compare/7246de1b9cfa3daf2b4edd20c12d4d10250e0689...9d7aef662083e3e41257e986ed2b8e252f4c4e8a
