# pumpModem benchmark · Planning and watching a satellite pass

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 256. How far can the station move?

> Regarding Matrix Modem satellite...
>
> Right clicks on approximately the same area of the map should cycle
> through the radius for Doppler certainty, starting at 5miles (a point) to
> larger radii. This is so a user may choose an area within which not to
> have to update their location.

## 257. Finding the two stations on the map

> Full screen satellite map should have a list of common places, such as
> Austin TX, New York NY, Cedar Park TX, Purcellville VA, Amsterdam, London,
> etc.
>
> Please broadly add many other cities, and group by nation, province, etc.
>
> The locations dropdown should have an editable text field to filter down
> to something typed in.

## 258. The simulated satellites seem silent

> Regarding Matrix Modem satellite...
>
> Listen only should be default if Satellite tab is selected, no reason to
> ignore what is on the air.
>
> A listen only 'Run simulation', 'Transmit noise', equivalent button should
> be available for satellite, to passively listen for FT4, FT8.
>
> Satellite simulation does not seem to show any FT4/FT8 decodes or other
> traffic found, the satellites seem silent in the simulation. Simulation
> should realistically model confirming the satellites.
>
> FT4/FT8 or other QTH decodes should show up as map dots, to illustrate
> coverage achieved.
>
> Despite the supposedly large number of FT4 decodes, I saw only two dots on
> the map.

## 259. Watching an accelerated pass

> Regarding Matrix Modem satellite...
>
> Sim speed dropdown options can be 1x, 10x, 100x, 1000x. The other options
> are merely distracting.
>
> Default simulation speed should be 1000x.
>
> A horizontal scrollbar should be under the map to revisit the simulation
> or return to following the latest from the simulation.
>
> A message above the top right corner of the map should show current UTC
> time and date and the UTC time and date being processed (ie. the time
> being simulated).

## 260. Why does this pass fall short?

> Each satellite in the list should concisely state the uncorrected Doppler
> error due to uncertainty about the satellite predictions.
>
> If a satellite pass is not a fit, but the issue is insufficient
> sensitivity after antenna gain through the path loss, satellite
> transponder transmission power, etc (ie. usually insufficient receiver
> sensitivity through an omnidirectional antenna), the satellite list should
> show a negative number of decibels accounting how much sensitivity/margin
> could not be accommodated by that satellite pass.

## 261. Does satellite FSK need such wide spacing?

> Seems 62.5Hz spacing is getting chosen for the FSK, that seems rather
> wide. Is that necessary, or is the Doppler shift poorly predicted, poorly
> managed, etc?
>
> Narrower spacing at higher rates should give more plausible tone
> positions, which should result in faster transmission speed. Wider spacing
> is usually used as a necessity, and lower rate can increase sensitivity
> with some tradeoffs.
>
> Noise temperature specific to satellites, frequencies, etc, may need much
> better modeling for the Satellite simulation, link planning, etc.
>
> Please improve.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 256 | [`45ecacfd` → `4571c0d8`][diff256] | Run `test_satellite_panel` and `test_satellite_map`. Click repeatedly near the same spot on both maps. Check that the center stays put as the radius wraps and that a new location starts at five miles. Inspect the ring near a pole and the date line. |
| 257 | [`4571c0d8` → `df61ac91`][diff257] | Run `test_satellite_panel`. Choose two different cities, search for `SAO pAu`, change region, try a search with no results and clear the filter. Check the two sites, coordinates, accents and geographic coverage. |
| 258 | [`45ecacfd` → `19735c55`][diff258] | Run `test_satellite_traffic`, `test_satellite_simulation` and `test_satellite_panel`. Compare in-band bursts, actual decodes and distinct grids by relay. Check a weak pass, repeated contacts from one grid and expired evidence. Rewinding should hide contacts that have yet to happen. |
| 259 | [`4571c0d8` → `df61ac91`][diff257] | Run `test_satellite_panel`. Compare all four speeds and the two clocks. Hold the scrollbar while the simulation progresses, revisit a point between updates, then return to the latest frame. Check the site has not moved. |
| 260 | [`ce9bbd92` → `177c5d52`][diff260] | Run `test_satellite_panel`. In the same list, compare a usable pass, a sensitivity deficit, no path and no fit. Check the reported Doppler uncertainty. Change the radio and reserve and verify that the time or deficit updates. |
| 261 | [`19735c55` → `ce9bbd92`][diff261] | Run `test_satellite_link`, `test_satellite_transfer`, `test_satellite_simulation` and `test_matrix_wire_vectors`. Compare the RS-44 cases in `docs/validation.md` at equal reserve. Check airtime, loss on each leg, DATA and closure, including cases where the wider spacing wins. Recheck terrestrial plans. |

### Related map tasks

Score each task at its own **After**. For a check across views, use the
last revision in each sequence.

- **Station positions** [257](#257-finding-the-two-stations-on-the-map) → [286](mapsettings.md#286-where-to-enter-the-station-coordinates) → [237](digipeaters.md#237-share-tunnel-identity-time-and-station-positions).
  Choose two cities, edit coordinates and switch between Tunnel and Matrix
  via Screensaver. Check that Legacy receives Self and its radius. Save in
  Predictions and restart. Only the local station and radius should persist.
- **Map time** [259](#259-watching-an-accelerated-pass) → [285](mapsettings.md#285-seeing-tomorrows-pass-without-waiting) → [220](recovery.md#220-play-the-satellite-map-timeline-at-the-right-rate).
  Scrub a simulated pass, preview tomorrow and release the timeline.
  Compare ordinary 1× playback with an accelerated or paused virtual clock
  in Matrix, Legacy, Screensaver and Tunnel. Check that tuning stays put.

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 257. Finding the two stations on the map · changes

- [`4571c0d8` → `c875d723`][d257a] Place the station and the receiving site independently on the expanded map.
- [`c875d723` → `df61ac91`][d257b] Expand the catalogue and filter the locations by geography and typed text.

#### 258. The simulated satellites seem silent · changes

- [`45ecacfd` → `4571c0d8`][diff256] Process simulated pass traffic with the listener and display decoded reports.
- [`4571c0d8` → `df61ac91`][diff257] Start in Listen only, age the evidence and show only reports available at the selected time.
- [`df61ac91` → `19735c55`][d258c] Explain the difference between opportunities, weak bursts, decodes and unique locations.

#### 259. Watching an accelerated pass · changes

- [`4571c0d8` → `c875d723`][d257a] Limit the speed choices on the satellite tab.
- [`c875d723` → `df61ac91`][d257b] Add the two clocks, accelerated default and a browsable history independent of ongoing processing.

[diff256]: https://github.com/mirage335-colossus/pumpModem/compare/45ecacfd7447e50ae3adaa6ac1f515fb9365cb12...4571c0d83b528d9037b292a024455b4da2864f74
[diff257]: https://github.com/mirage335-colossus/pumpModem/compare/4571c0d83b528d9037b292a024455b4da2864f74...df61ac916cef07666ab0bc1b3fc6f9fc8213da39
[d257a]: https://github.com/mirage335-colossus/pumpModem/compare/4571c0d83b528d9037b292a024455b4da2864f74...c875d723135a5a4e9e9fc54f0618cfffce8c2d7a
[d257b]: https://github.com/mirage335-colossus/pumpModem/compare/c875d723135a5a4e9e9fc54f0618cfffce8c2d7a...df61ac916cef07666ab0bc1b3fc6f9fc8213da39
[diff258]: https://github.com/mirage335-colossus/pumpModem/compare/45ecacfd7447e50ae3adaa6ac1f515fb9365cb12...19735c5513dbd2f6b37fffe8fc9141ebdab06038
[d258c]: https://github.com/mirage335-colossus/pumpModem/compare/df61ac916cef07666ab0bc1b3fc6f9fc8213da39...19735c5513dbd2f6b37fffe8fc9141ebdab06038
[diff260]: https://github.com/mirage335-colossus/pumpModem/compare/ce9bbd92291adef24039bfa424104a897c5f9937...177c5d5241c88cca58ecc3abbf7e054e2faabc7c
[diff261]: https://github.com/mirage335-colossus/pumpModem/compare/19735c5513dbd2f6b37fffe8fc9141ebdab06038...ce9bbd92291adef24039bfa424104a897c5f9937
