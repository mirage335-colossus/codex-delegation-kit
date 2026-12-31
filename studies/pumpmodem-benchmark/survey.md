# pumpModem benchmark · Satellite reception

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 163. One orbit or two?

> A degraded satellite may not respond except for many days at a time.
> Consider the case of recovering AO-7 through its multiple transponders,
> but which are only available if sunlight happens to adequately activate
> the satellite.
>
> Recognizing the difference between transponders on a shared orbit with high
> confidence, or on possibly different orbits, could be important.
>
> A single user might set up multiple FT4 and FT8 transmitting sites with
> the same callsign, possibly remotely or automatically controlled, etc,
> particularly on VHF and UHF.
>
> FT4 and FT8 fragments with the same parts could be confused as originating
> from the same location. Please ensure mix ups do not consequentially
> prevent successful recovery. Please use simulations, etc.

## 164. Searching again for faint satellite callers

> Legacy Modem, Legacy Modem satellite reception, and Matrix Modem satellite
> reception, all have reason to decode FT4/FT8.
>
> The computationally intensive historical search should be fully used by
> Legacy Modem and Matrix Modem for decoding satellite FT4, FT8, if the
> relevant checkbox is enabled. The checkbox should be a shared configuration
> between Legacy Satellite and Matrix satellite, with both being locked to
> the same value.
>
> If the GPU checkbox is checked for Legacy Modem, then GPU should be used
> for FT4/FT8 decoding. Matrix Modem should, for now, reserve that for Matrix
> Modem FSK reception.

## 165. Hearing JO-97 without getting through

> JO-97 was received from, but not successfully transmitted to. Please
> improve.
>
> Path loss through a satellite, is a function of, transmit power to a
> satellite, the satellite's own sensitivity, and transmit power from a
> satellite.
>
> Better effectiveness establishing more FT4 contacts and better link budgets
> for Matrix Modem FSK to transmit through a satellite to other Matrix Modem
> FSK receivers is very highly desirable.

## 166. Which passes have had contacts?

> Satellite passes lists should rate the publicly reported rate of FT4/FT8
> contacts per pass on that satellite (eg. RS-44 may have a high percentage
> review, TO-108 would be expected to have a low percentage review).
>
> I don't see ratings on satellite passes list.
>
> Some Matrix Modem satellite tab options may be obsolete. In particular, the
> High pass dropdown.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 163 | [`7246de1b` → `9d7aef66`][diff163] | Run `test_gui_recovery_association` and `test_gui_recovery_multisite`. Distinguish shared and separate orbits across passes days apart. Short arcs and stale evidence should remain inconclusive. A single retune must not split an orbit. Alternate stronger sites sending identical FT4 or FT8 content. Check that unrelated fragments neither establish a false trajectory nor erase a verified one. |
| 164 | [`c270b6dd` → `54b48799`][diff164] | Run `test_gui_legacy`, `test_satellite_detector` and `test_legacy_ftx`. Recover the displaced signal once and replay retained audio. Check the shared search preference and independent GPU settings. Also run `test_legacy_ftx --require-gpu` on a supported device or `test_legacy_ftx --require-fallback` without one. |
| 165 | [`2c4bcb4b` → `a84433fa`][diff165] | Run `test_satellite_link`, `test_satellite_transfer`, `test_satellite_legacy --jo97-wav ./jo97-replay` and `test_legacy_ftx`. Run in a temporary directory. Separate uplink, relay and receiver losses. Replay JO-97 motion through a burst, check the inverted return and decode the simulated FT4 reply. Score modeled performance only. |
| 166 | [`3f47dce0` → `94b203d7`][diff166] | Run `test_satellite_panel` with `--maps` and `--application`. Check the historical FT activity markers against the included data, including unavailable observations. Verify each enabled row has a rating, the old filter is gone and the pass list still works. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 165. Hearing JO-97 without getting through · changes

- [`2c4bcb4b` → `33c91856`][d165a] Account for peer loss and usable uplink power in the contact plan.
- [`0de36964` → `d70c4ee7`][d165b] Separate path contributions and check the two radio frequency uncertainties.
- [`d70c4ee7` → `a84433fa`][d165c] Track the JO-97 uplink during a burst and verify the returned waveform.

[diff163]: https://github.com/mirage335-colossus/pumpModem/compare/7246de1b9cfa3daf2b4edd20c12d4d10250e0689...9d7aef662083e3e41257e986ed2b8e252f4c4e8a
[diff164]: https://github.com/mirage335-colossus/pumpModem/compare/c270b6dde03e93b77ebb4f0c5e233e44d01147ba...54b487991362ed847062c78fe270eaba0982f3b0
[diff165]: https://github.com/mirage335-colossus/pumpModem/compare/2c4bcb4bc4443ec6344daf01c98b4276b6ed62c0...a84433fab5ba55a0f18950d35a00480e4a78cf2d
[diff166]: https://github.com/mirage335-colossus/pumpModem/compare/3f47dce0aad7e341320f22214e2200fb53276fda...94b203d7b7b97bea3d1245c157122f56377badcf
[d165a]: https://github.com/mirage335-colossus/pumpModem/compare/2c4bcb4bc4443ec6344daf01c98b4276b6ed62c0...33c918562deabde4c7d810a8b5b763086cbf928f
[d165b]: https://github.com/mirage335-colossus/pumpModem/compare/0de36964ee4fc9d9424ce05e3c76432fa4e3e7b2...d70c4ee78b7e3df0ab151dd6e19d5d0c29f48c68
[d165c]: https://github.com/mirage335-colossus/pumpModem/compare/d70c4ee78b7e3df0ab151dd6e19d5d0c29f48c68...a84433fab5ba55a0f18950d35a00480e4a78cf2d
