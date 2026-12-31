# pumpModem benchmark · Calibration and motion

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 82. Reviewing clock corrections from other stations

> It should also be possible to accumulate time/frequency calibration through
> scanning the FT8 frequencies and optionally (if satellite predictions have
> been sufficiently improved by passive observations or have been updated)
> FT4 satellite frequencies.
>
> Although not all of the community is using accurate oscillators and timing,
> many are using at least better than the likes of the ATS Mini V4, and these
> higher quality transmissions will be normatively most in agreement.
>
> This should be presented to the user as separate subtabs with FT8/FT4
> accumulated timing/frequency corrections, normative outliers being
> unselected by default, etc.

## 83. Previewing the FT4 scan

> If Satellite FT4 is checked, the World Map should visualize the satellites
> from which FT4 timing reception, etc, will be attempted automatically.
> Otherwise, that World Map need not show the satellites, orbits, coverage
> areas, etc.

## 84. Distinguishing motion from drift

> If previously identified FT8/FT4 frequencies are all collectively shifting,
> this may provide a doppler measurement, providing a direction vector. That
> might be useful for some navigation situations, as something of a ground
> speed and compass reference.
>
> A button for parked makes sense. However, the tolerance for actual doppler
> speed instead of drift should be at least a factor of 2.25x the amount of
> drift observed while parked.
>
> The drift measured while parked should not require the user to remain
> parked more than three minutes, and should not be measured over less than
> 30 seconds.

## 85. An unsupported radio in the menu

> Unless the ATS Mini V4 is actually yet supported for hardware radio control
> instead of manual control, for now, the implementation should remain, but
> the dropdown option for it should be hidden, at least if Developer mode is
> not enabled, and in that case the dropdown option should still be ATS Mini
> V4 (unsupported).

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 82 | [`76e2b5b9` → `f5de4373`][diff82] | `test_gui_legacy_live --ft-cal-scan`, `test_gui_legacy_clock` and `test_legacy_ftx`. Check separate time and frequency review, agreeing stations, excluded outliers and restoring the previous receiver on Stop. Do not apply a correction or transmit during the scan. |
| 83 | [`b01238f4` → `83629fda`][diff83] | `test_gui_legacy_live --ft-pass-scan`. Preview an eligible orbit from Manual control without taking the radio. Remove expired predictions and turn Satellite FT4 off. Verify the ordinary station map returns. |
| 84 | [`80d5cef2` → `afaa9dff`][diff84] | `test_gui_legacy_ft_motion` and `test_gui_legacy_ft_bearing`. Check parked drift, a common frequency change and confirmed directional motion on diverse bearings. Reject a 29.999 s reference. Retuning must invalidate stale evidence. |
| 85 | [`3e7244cb` → `53c732d2`][diff85] | `test_satellite_transceiver` and `test_gui_legacy_live --ats-guide`. Check both radio selectors, start the manual guide and disable Developer mode. Verify Manual is restored and enabling Developer mode again does not reselect ATS. |

Each range above covers a single solution commit.

[diff82]: https://github.com/mirage335-colossus/pumpModem/compare/76e2b5b9881da613d45840beea7b26bb9490fbe9...f5de4373c7047b6dd6ca60ac9677b1dd3442069e
[diff83]: https://github.com/mirage335-colossus/pumpModem/compare/b01238f4efa4c1e565a5db95daeecdc2e9779a07...83629fda084b29d00ff9ef09d8647a42434fc56c
[diff84]: https://github.com/mirage335-colossus/pumpModem/compare/80d5cef2ec781a90a96dd12697c709880f0b1b17...afaa9dff3920ee6db1407e027fdfba1da4f2a67f
[diff85]: https://github.com/mirage335-colossus/pumpModem/compare/3e7244cb06b03bbcb03a86de1e26011a8a32cbd4...53c732d21442a28cc389dda103f8fb1bb7eaa4e3
