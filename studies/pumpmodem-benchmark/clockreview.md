# pumpModem benchmark · Reviewing radio calibration

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 262. Choosing a correction after a scan

> The first frequency used in the All supported time scan apparently
> resulted in a frequency correction available but not a time correction, at
> least not until later.
>
> The frequency correction should attempt to use all the available evidence
> for all pairwise comparisons, WWV, etc, to achieve a normative average to
> get the best result for the user to accept from the scan.
>
> Also, it is desirable for the software to automatically select the
> available corrections that fit normatively as non-outliers.

## 263. Which oscillator can I declare?

> Since these oscillator declarations can be used to accommodate
> communicating with a less stable radio, these should not be forced to the
> particular radio in use. However, the higher precision oscillator
> declarations beyond what the radio supports should be greyed out if that
> radio is selected instead of manual control.
>
> After successful calibration is applied, the baseband and shift oscillator
> declarations may be automatically made available, un-greyed-out.
>
> A dropdown should be provided on the time corrections to the effect of
> 'Unlock oscillator declarations to prior calibration.' That should be
> hidden unless Developer mode is enabled.
>
> Frequency corrections should be regarded to go stale after sufficient
> time. After that, the oscillator model should change back to the model for
> the uncalibrated radio in use.

## 264. Taking a copy of the scan results

> Time corrections and frequency corrections list should be text selectable,
> copy/pasteable, for diagnostic use.
>
> The correction lists do not seem copyable.

## 265. Give the World Map its screen space

> The world map itself on the world map tab seems not to take up most of the
> space.
>
> A vertical subtab sidebar to the right may or may not improve use of
> screen real-estate. The time corrections list could be one subtab, the
> frequency subtab another.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

For 263, [task 546](skywave.md#oscillator-settings-across-modems) shows
which choices carry over to other modems and which remain radio-specific.

| Task | Before → After | What to check at After |
|---|---|---|
| 262 | [`1c262d43` → `59dd2c05`][diff262] | Run `test_gui_legacy_clock` and `test_legacy_time_carrier`. Try a single carrier, two close carriers, corroborating WWV and a distant outlier. Check which rows are proposed. Compare an incomplete scan with a full calibration and preserve manual choices. |
| 263 | [`d8238072` → `59dd2c05`][diff263] | Run `test_satellite_transceiver` and `test_gui_legacy_clock`. Compare Manual and IC-7100, including a less stable peer. Check the Developer override, expiry, a radio change and separate audio and RF measurements. A coarse correction alone must not unlock higher precision. |
| 264 | [`d56271f7` → `09ec47a2`][diff264] | Run `test_gui_legacy_clock` and, with a display or Xvfb, `test_fltk_adapter --legacy-corrections`. Select part of a row, then copy each list including unchecked and offscreen entries. Try a clipboard failure. The held time and selections should survive. |
| 265 | [`99a1844f` → `4b26b69a`][diff265] | Run `test_gui_layout` and `test_gui_legacy`. Compare the World Map at the default size, 1194 pixels and 1920 pixels. Check the map's projection area, accessible report panes, time and frequency subtabs, and that scan, corrections and map controls remain visible without overlap. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 262. Choosing a correction after a scan · changes

- [`1c262d43` → `a06dcd53`][d262a] Select agreeing corrections and show the proposed time and frequency adjustments separately.
- [`a06dcd53` → `d8238072`][d262b] Compare carrier measurements with WWV and handle relative time observations.
- [`22d5af51` → `59dd2c05`][d262c] Cross-check partial and complete scans and reject implausible oscillator corrections.

#### 263. Which oscillator can I declare? · changes

- [`d8238072` → `e12d3fdd`][d263a] Limit the advertised choices using the radio and the age and quality of calibration.
- [`22d5af51` → `59dd2c05`][d262c] Separate coarse RF evidence from a full fit and account for stale or inconsistent measurements.

#### 264. Taking a copy of the scan results · changes

- [`d56271f7` → `199e1303`][d264a] Expose selectable text for the correction lists.
- [`199e1303` → `09ec47a2`][d264b] Copy either complete list directly and handle clipboard errors without disturbing review.

[diff262]: https://github.com/mirage335-colossus/pumpModem/compare/1c262d43bdd8d27e840cdb68619399c399644f34...59dd2c051d759bd3cf3d5a6b3b6aab71cd05a934
[d262a]: https://github.com/mirage335-colossus/pumpModem/compare/1c262d43bdd8d27e840cdb68619399c399644f34...a06dcd5320d4d16589cdb076293d3c1e5c2c428c
[d262b]: https://github.com/mirage335-colossus/pumpModem/compare/a06dcd5320d4d16589cdb076293d3c1e5c2c428c...d823807228c578a7aa6e248210bafbd386609ae8
[d262c]: https://github.com/mirage335-colossus/pumpModem/compare/22d5af51d4db3d11f5707b7945a8c52a15cd0e90...59dd2c051d759bd3cf3d5a6b3b6aab71cd05a934
[diff263]: https://github.com/mirage335-colossus/pumpModem/compare/d823807228c578a7aa6e248210bafbd386609ae8...59dd2c051d759bd3cf3d5a6b3b6aab71cd05a934
[d263a]: https://github.com/mirage335-colossus/pumpModem/compare/d823807228c578a7aa6e248210bafbd386609ae8...e12d3fdd5c1f1cd3acfd229c68137282de404da7
[diff264]: https://github.com/mirage335-colossus/pumpModem/compare/d56271f7451cffb37d6be2f81321c0c886707dae...09ec47a2e0cfb906d1a15b5e719f3b8cfeb92ac9
[d264a]: https://github.com/mirage335-colossus/pumpModem/compare/d56271f7451cffb37d6be2f81321c0c886707dae...199e130321b70fb1a4a9f240e0552e65dfd91f52
[d264b]: https://github.com/mirage335-colossus/pumpModem/compare/199e130321b70fb1a4a9f240e0552e65dfd91f52...09ec47a2e0cfb906d1a15b5e719f3b8cfeb92ac9
[diff265]: https://github.com/mirage335-colossus/pumpModem/compare/99a1844f58fa35e50fcd4c89f51cc74583be8743...4b26b69a70ebd8625b840f936d98eeac05f87faa
