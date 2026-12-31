# pumpModem benchmark · Reading the sky and pointing an antenna

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 228. Pointing a directional antenna

> Satellite map views for the Screensaver, Matrix Modem, and Legacy Modem,
> but not the World Map PNT tab, need some additional features.
>
> Compass rose aligned. Map zoomed in on an area 2x the coverage area of the
> satellite, and rotated to N/NE/E/SE/S/SW/W/NW. Dropdown for 2D map, 3D
> globe, should have the N/NE/E/SE/S/SW/W/NW 2D zoomed map options.
>
> Satellite Tunnel full map should have the 2D zoomed map options as well.
>
> This is to help a user manually point a directional antenna, particularly
> at the receiver end.

## 229. Looking up from the station

> Regarding satellite map views for the Screensaver, Matrix Modem and Legacy
> Modem...
>
> Planetarium view. Rotatable. Compass bearings and N/NE/E/SE/S/SW/W/NW on
> the horizon. Shows satellite positions and orbit lines across the sky as
> seen from the ground.
>
> The planetarium view should be first person, as seen from inside a
> planetarium, more like Stellarium, and should show the sun (daytime), the
> moon, and the very most major constellations (nighttime) visible in urban
> lighting such as Orion, the Big Dipper, etc.
>
> The visibly bright planets in the sky are worth labeling by name. The
> planetarium view would waste less space on the ground if the dividing line
> at the horizon was much lower on the screen.
>
> Satellite Tunnel full map should have the usual globe, planetarium, etc,
> views. Please ensure the Satellite Tunnel planetarium view does not
> erratically shift to where clicked, and allows the user to click and drag
> around a full 360deg, as with the other planetarium views (eg.
> Screensaver).

## 230. Relief on the globe

> Since a terrain mesh is already present, it may be helpful to render the
> globe with surface height features. A terrain exaggeration dropdown may be
> appropriate for the Screensaver, but should not take up screen real estate
> elsewhere, etc.
>
> Globe should be anachrome 3D. Subtle, still usable without the color
> filter glasses, but very effectively showing the stereoscopy.
>
> Exaggerated terrain seems to float off the globe when viewed from the
> side, mountain surfaces detached from the earth. Screensaver globe should
> still be computationally efficient.

## 231. Reading the map clock

> Local time shown by the map (if available, etc) should be written as
> YYYY-MM-DD HH:MM:SS TZT in somewhat transparent text having a transparent
> background, on the Map/Globe itself, in high-contrast font, but without
> obscuring the map, in the top-left corner.
>
> White text with a black outline may be appropriate for the clock on
> map/globe, etc.
>
> All satellite maps, globes, planetarium views, etc, should update at a
> minimum framerate of at least once per second. Skipping multiple seconds
> on the clock makes real-time responsiveness harder to see, and makes
> actual time acceleration seem much less certain.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 228 | [`3f47dce0` → `822a5015`][diff228] | Run `test_satellite_map`, `test_satellite_panel --maps`, `test_satellite_legacy` and `test_tunnel_gui`. Check the projection choices in each satellite view. Try all eight bearings across the date line. Verify the bearing at the top and the location selected by clicking on the rotated map. |
| 229 | [`3f47dce0` → `cc7aa705`][diff229] | Run `test_satellite_map`, `test_satellite_panel --maps`, `test_satellite_legacy` and `test_tunnel_gui`. Compare bearings, horizon, tracks and celestial references from the same station by day and night. Check rotation across all four views, including a repaint during a drag. With a display or Xvfb, run `test_fltk_adapter --tunnel-pointer`. |
| 230 | [`3f47dce0` → `94b203d7`][d228a] | Run `test_satellite_map` and `test_satellite_legacy`. Compare relief at 1× and 50×, inspect the limb and stereo separation, and change the sun angle. Check partial repaints against a full image and the placement of the terrain selector. |
| 231 | [`3f47dce0` → `2ca923e7`][diff231] | Run `test_satellite_map`, `test_satellite_panel --maps`, `test_satellite_legacy` and `test_tunnel_gui`. Inspect the local date, time and zone against the map background. Advance the clock one second at a time and compare the displayed time across the satellite views, including the idle Screensaver globe and Tunnel during transmission. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 228. Pointing a directional antenna · changes

- [`3f47dce0` → `94b203d7`][d228a] Add the eight compass orientations and verify geographic selection in a rotated view.
- [`52fa4146` → `822a5015`][d228b] Offer the same projection choices on the expanded Satellite Tunnel map.

#### 229. Looking up from the station · changes

- [`3f47dce0` → `94b203d7`][d228a] Draw the sky from the station with a rotatable horizon, satellite tracks, stars and solar system objects.
- [`52fa4146` → `822a5015`][d228b] Add the globe and planetarium choices to Satellite Tunnel.
- [`cca4ab66` → `7205904a`][d229c] Keep both views moving through a drag, including while a transmission is armed.
- [`fc2b70e3` → `2ca923e7`][d229d] Refresh the sky during transmission as the station clock advances.
- [`2ca923e7` → `ced2d2a5`][d229e] Begin a drag from the displayed view, even when following a satellite.
- [`ced2d2a5` → `cc7aa705`][d229f] Verify repeated desktop drags through a full turn. A click or a new press must leave the view still.

#### 231. Reading the map clock · changes

- [`3f47dce0` → `94b203d7`][d228a] Paint the station clock over the map and follow the selected preview time.
- [`fc2b70e3` → `2ca923e7`][d229d] Refresh the idle Screensaver globe, avoid skipping displayed seconds as polls drift and keep the Tunnel map updating during transmission.

[diff228]: https://github.com/mirage335-colossus/pumpModem/compare/3f47dce0aad7e341320f22214e2200fb53276fda...822a5015dfc71678fa1a7936073fc9e1a843ab55
[d228a]: https://github.com/mirage335-colossus/pumpModem/compare/3f47dce0aad7e341320f22214e2200fb53276fda...94b203d7b7b97bea3d1245c157122f56377badcf
[d228b]: https://github.com/mirage335-colossus/pumpModem/compare/52fa4146343d36b922dd8bf665402b8fb7494c6a...822a5015dfc71678fa1a7936073fc9e1a843ab55
[diff229]: https://github.com/mirage335-colossus/pumpModem/compare/3f47dce0aad7e341320f22214e2200fb53276fda...cc7aa7056aead415a54d074a89db21b94bf2b5e2
[d229c]: https://github.com/mirage335-colossus/pumpModem/compare/cca4ab66bd1796b778b99e97ee53c1898e764ff3...7205904a01fbbecc23d7b70461a346f42eb65300
[d229d]: https://github.com/mirage335-colossus/pumpModem/compare/fc2b70e3d5d682a938bf9ab370e0cb5978eec15a...2ca923e7591f83dfaa25edabfa54df061f4ad5e4
[d229e]: https://github.com/mirage335-colossus/pumpModem/compare/2ca923e7591f83dfaa25edabfa54df061f4ad5e4...ced2d2a5b7d73037d18eabe0ff9ed2b868ed838e
[d229f]: https://github.com/mirage335-colossus/pumpModem/compare/ced2d2a5b7d73037d18eabe0ff9ed2b868ed838e...cc7aa7056aead415a54d074a89db21b94bf2b5e2
[diff231]: https://github.com/mirage335-colossus/pumpModem/compare/3f47dce0aad7e341320f22214e2200fb53276fda...2ca923e7591f83dfaa25edabfa54df061f4ad5e4
