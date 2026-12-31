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
> This is to help a user manually point a directional antenna, particularly
> at the receiver end.

## 229. Looking up from the station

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

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 228 | [`3f47dce0` → `94b203d7`][diff228] | Run `test_satellite_map`, `test_satellite_panel --maps` and `test_satellite_legacy`. Try all eight orientations, including a view crossing the date line. A click on the rotated map must select the geographic point shown. Check availability in each view. |
| 229 | [`3f47dce0` → `94b203d7`][diff228] | Run `test_satellite_map` and `test_satellite_panel --maps`. Compare cardinal bearings, horizon, zenith, fixed celestial references, day versus night and rotation around a known observer. Check station and preview-time changes. |
| 230 | [`3f47dce0` → `94b203d7`][diff228] | Run `test_satellite_map` and `test_satellite_legacy`. Compare relief at 1× and 50×, inspect the limb and stereo separation, and change the sun angle. Check partial repaints against a full image and the placement of the terrain selector. |
| 231 | [`3f47dce0` → `94b203d7`][diff228] | Run `test_satellite_map` and `test_satellite_panel --maps`. Inspect the station time and zone, advance a preview one second, then advance the simulation at high speed. Check which time the map follows and that its details remain visible. |

[diff228]: https://github.com/mirage335-colossus/pumpModem/compare/3f47dce0aad7e341320f22214e2200fb53276fda...94b203d7b7b97bea3d1245c157122f56377badcf
