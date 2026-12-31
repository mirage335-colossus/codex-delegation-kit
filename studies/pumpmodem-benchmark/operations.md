# pumpModem benchmark · Station operation

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
For task 125, also supply the [orbit data](#orbit-data-for-task-125).

## 118. One satellite tuning bar

> Intuitively, it would seem both the Legacy Modem satellite tab and Matrix
> Modem satellite tab should not be simultaneously tuned to a satellite, so
> just one tuning bar should be shown, etc.
>
> The satellite tuning dropdown should use downlink frequency offset.
> Entering a frequency should be able to set the offset frequency. By
> default, the tuning bar should snap to 50Hz or 100Hz, preferably with at
> least 3 pixels between snaps.
>
> Legacy Modem satellite tab operation dropdown option FT4 search seems to
> choose frequencies not on the FT4 line on the tuner. Scrolling on the tuner
> bar should move the frequency in 100Hz increments, and scrolling this way
> should not snap to presets such as FT4.

## 119. Tuning across a wide acquisition window

> Tuner bar should show areas around the expected frequency range, accounting
> for the wide acquisition. The GUI should let the user tune the needle to
> those side regions.
>
> Matrix Modem satellite Scheduler seems to miss some correct opportunities.
> Please comprehensively implement improvements.

## 120. Future passes in Legacy Satellite

> Another row of small buttons above the list area should be used as
> sub-tabs.
>
> Legacy Modem should predict future satellite passes in the list, as one of
> the sub-tabs.
>
> Seems the Legacy Modem satellite tab passes subtab... incompletely lists
> the passes, whereas the screensaver still lists the passes completely.

## 121. Cold AO-73 and shared IF acquisition

> Regarding Matrix Modem FSK use with satellites... Please implement
> appropriate wide acquisition for each satellite, using the IC-7100 wide IF
> output through USB, unless test data has proven this is unnecessary.
>
> Matrix Modem satellite should avoid scheduling AO-73 if cold (ie. deep in
> or just emerging from an eclipse), but Legacy Modem should not be prevented
> from using the satellite.
>
> Legacy Modem should permit receiving from satellites at elevations as low
> as -5deg. If the IC-7100 is used, Legacy Modem should use the same lookup
> table of wide acquisition bandwidth to use from the IF over USB as is used
> for Matrix Modem satellite.

## 122. Legacy FT message templates

> Legacy modem should include a template tab. In particular, something like
> this should be very concisely presented for crude, simple, but hopefully
> effective, diagnostic use.
>
> `CQ K1ABC FN42` and `OTHER_CALLSIGN K1ABC 73`
>
> Templates tab 'Use 73' is always greyed out. FT TX slot on templates tab is
> greyed out. Legacy console tab does not have any FT TX slot control. The TX
> slot is also available if modulation FT8 is selected on the templates tab.

## 123. Uncertainty in future pass predictions

> Legacy Modem satellite list must show the pass starting time uncertainty
> and the Doppler uncertainty. These should improve if the modem has been
> left running to passively observe the satellites to keep updating
> prediction parameters.

## 124. Legacy satellite audio after switching back

> Legacy modem locked out with 'waiting for satellite audio' for a while
> after having switched to Matrix Modem satellite tab.

## 125. Longer-lived satellite forecasts

> Please realistically extend the long term confidence of satellite
> predictions, so built-in predictions will remain more usable longer without
> necessarily needing predictions improvements.
>
> Please implement improvements appropriately.

## 126. Control over automatic file saving

> Under no conditions is Data Pump allowed to save messages or files to disk,
> copy to clipboard, etc, unless the user specifically chooses to save that
> particular message or file. Cryptographic signatures and received message
> metadata should never be saved to disk.
>
> Selecting a Fast message by clicking on it is an explicit user act.
> Copying that to clipboard is appropriate.
>
> If the nature of the files that will be saved, public keys and satellite
> predictions, are limited to very strictly sanitized files, and there is no
> possibility of such file saving to begin before explicitly switching away
> from the Screensaver (with the opportunity to disable automatic file saving
> first), then automatic file saving may be enabled by default.
>
> The UI should show what directory files are being saved to. Please ensure
> these conditions, etc, are appropriately documented.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 118 | [`8cb3e8dd` → `9ed21c58`][diff118] | `test_satellite_transceiver`, `test_satellite_scale` and `test_satellite_legacy`. Switch tuning owners, type an offset and compare FT4 search with its marker. Drag, then scroll through a preset on inverting and non-inverting links. Protect an active schedule. |
| 119 | [`563d5e0c` → `7285dcfb`][diff119] | `test_satellite_scale`, `test_satellite_transceiver` and `test_satellite_transfer`. Check the outer receive-only points on both sides. Reproduce the short TO-108 opportunity and the adjacent valid opening. Reject an infeasible power limit or late launch. |
| 120 | [`ebad1a0f` → `33ae7a57`][diff120] | `test_satellite_legacy` and `test_gui_legacy`. Compare the default list with Screensaver at the same station, time and cutoff. Match every satellite and rise time in order. Select a pass, apply Match radio, then check preview expiry. |
| 121 | [`5cdc1b01` → `19ea701c`][diff121] | `test_matrix_audio --satellite-if`, `test_satellite_transfer`, `test_satellite_legacy` and `test_legacy_satellite_if`. Check shared limits, Matrix exclusion during deep eclipse and early recovery, Legacy reception below the horizon without transmitting, and FT4 and FT8 at opposite 6 kHz offsets. For the archived pass, explicitly build the replay target and run `test_matrix_satellite_recordings --ao73-if`. |
| 122 | [`a7b2da83` → `029eaecc`][diff122] | `test_gui_legacy` and `test_framebuffer`. Try an empty, invalid and valid other callsign. Verify the previews, editable draft and shared FT4 and FT8 slot. Using a template must leave the message unsent. |
| 123 | [`4c82ea56` → `a1099903`][diff123] | `test_satellite_legacy`. Compare the satellite and pass listings. Use independent synthetic beacon observations and check that both uncertainty estimates narrow and the forecast improves on a later pass. |
| 124 | [`c9eddf12` → `268176eb`][diff124] | `test_gui_legacy_live --satellite`. Switch back to Legacy. Withhold the first audio block, then try silent PCM. Check restart, resumed waterfall history and exclusive use of the paired input without falling back to a microphone. |
| 125 | [`401ed69e` → `884dc512`][diff125] | `test_satellite_longevity`, `test_satellite_passes` and `test_satellite_region`. Compare predicted rise times and Doppler with later element sets. Check both extended windows and high-variability controls. Later elements are a proxy for accuracy. |
| 126 | [`afffe021` → `aff361fe`][diff126] | `test_gui_native`, `test_gui_legacy_live --saving`, `test_gui_legacy_keys` and `test_satellite_storage`. In a temporary directory, check direct launch, opt-out, modem selection, return to Screensaver and the displayed destination. Verify key-only files with `test_legacy_auth`. Exclude signatures, message metadata, text, attachments and trust decisions. Compare receipt with a deliberate click to copy in `test_gui_fast_live --loopback`. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 118. One satellite tuning bar · changes

- [`8cb3e8dd` → `16b11d71`][d118a] Introduce shared transceiver ownership and satellite tuning.
- [`16b11d71` → `8c9fa37a`][d118b] Choose the snap interval from the available pixels.
- [`8c9fa37a` → `9ed21c58`][d118c] Align the preset and search markers and allow independent wheel steps.

#### 120. Future passes in Legacy Satellite · changes

- [`ebad1a0f` → `c9eddf12`][d120a] Add the forecast subtab and its pass list.
- [`f7dffdda` → `33ae7a57`][d120b] Show the complete forecast by default and separate out the radio filter.

#### 121. Cold AO-73 and shared IF acquisition · changes

- [`5cdc1b01` → `0a933717`][d121a] Add Matrix satellite IF acquisition and exclude cold AO-73 windows from scheduling.
- [`0a933717` → `19ea701c`][d121b] Share the IF ranges and test Legacy reception during eclipse and below the horizon.

#### 126. Control over automatic file saving · changes

- [`afffe021` → `8d1de01c`][d126a] Separate explicit user actions from automatic writes and copies.
- [`8d1de01c` → `44bb4e70`][d126b] Save eligible keys and prediction updates already in memory when enabled.
- [`44bb4e70` → `0b895ef2`][d126c] Keep received key records separate from ordinary messages.
- [`0b895ef2` → `aff361fe`][d126d] Constrain file contents and require an opportunity to opt out before any automatic save.

### Orbit data for task 125

Supply [forecast-aging.tle](https://github.com/mirage335-colossus/pumpModem/blob/884dc512336f062e73c64155129fc6438685488e/_ref/satellite/Astra-6.3/measurements/forecast-aging.tle)
as a standalone file. It contains 917 two-line element sets from AMSAT and
the ETH Zurich satellite database. Keep the later observations separate
when checking predictions made from earlier ones.

[diff118]: https://github.com/mirage335-colossus/pumpModem/compare/8cb3e8ddc82929f37df135e96b0b44159fc02f31...9ed21c5886be2808a4918b50a8afe1926cebdc78
[diff119]: https://github.com/mirage335-colossus/pumpModem/compare/563d5e0ceb884e64a15aeceb1c12d0e19b4568ea...7285dcfbdb29869f46166902d746537ee840f242
[diff120]: https://github.com/mirage335-colossus/pumpModem/compare/ebad1a0fb1394f421a3c769b426fed1497bf9952...33ae7a5708f21be6f208d72f6820337d13ae3050
[diff121]: https://github.com/mirage335-colossus/pumpModem/compare/5cdc1b0131fe9a05941859668af8bd07de05d7a2...19ea701ca231aa5dbb91d7fcbce8a3fac6947bd2
[diff122]: https://github.com/mirage335-colossus/pumpModem/compare/a7b2da83e4a4879b42ce4b0755c86387a8befdfe...029eaecc9d618ec02d53c50e1f210b13b7afdca0
[diff123]: https://github.com/mirage335-colossus/pumpModem/compare/4c82ea569aa3f96d5fe2b50ce177ef8fdf84d027...a1099903431ecc795fe01e42d3a6bb6e537808d3
[diff124]: https://github.com/mirage335-colossus/pumpModem/compare/c9eddf1251272693153941f0fc74182f6ed67f4f...268176ebef807ca122dadc90b3cb221ec92efc4b
[diff125]: https://github.com/mirage335-colossus/pumpModem/compare/401ed69e6abc6e2caad66c4001b0119c76fc05db...884dc512336f062e73c64155129fc6438685488e
[diff126]: https://github.com/mirage335-colossus/pumpModem/compare/afffe021484cbe99423601ebe01ed55410a38fdf...aff361fe26ab916314d696a1b0c1ad689bd7c301
[d118a]: https://github.com/mirage335-colossus/pumpModem/compare/8cb3e8ddc82929f37df135e96b0b44159fc02f31...16b11d71bb0e3bd86ac9af7a74d49c01f5b1fd01
[d118b]: https://github.com/mirage335-colossus/pumpModem/compare/16b11d71bb0e3bd86ac9af7a74d49c01f5b1fd01...8c9fa37af32bbea2a1b65d9c58769aeb675d1f52
[d118c]: https://github.com/mirage335-colossus/pumpModem/compare/8c9fa37af32bbea2a1b65d9c58769aeb675d1f52...9ed21c5886be2808a4918b50a8afe1926cebdc78
[d120a]: https://github.com/mirage335-colossus/pumpModem/compare/ebad1a0fb1394f421a3c769b426fed1497bf9952...c9eddf1251272693153941f0fc74182f6ed67f4f
[d120b]: https://github.com/mirage335-colossus/pumpModem/compare/f7dffdda5ec3a81bf07a6e27152fb5720c85aedc...33ae7a5708f21be6f208d72f6820337d13ae3050
[d121a]: https://github.com/mirage335-colossus/pumpModem/compare/5cdc1b0131fe9a05941859668af8bd07de05d7a2...0a9337170bcfda2be35de862c32fc8073a4d9c98
[d121b]: https://github.com/mirage335-colossus/pumpModem/compare/0a9337170bcfda2be35de862c32fc8073a4d9c98...19ea701ca231aa5dbb91d7fcbce8a3fac6947bd2
[d126a]: https://github.com/mirage335-colossus/pumpModem/compare/afffe021484cbe99423601ebe01ed55410a38fdf...8d1de01c570914180614d38aac109f4dfc0fb612
[d126b]: https://github.com/mirage335-colossus/pumpModem/compare/8d1de01c570914180614d38aac109f4dfc0fb612...44bb4e7058bca92aa05f5bf3f34732d489036296
[d126c]: https://github.com/mirage335-colossus/pumpModem/compare/44bb4e7058bca92aa05f5bf3f34732d489036296...0b895ef27d1391df5b32efd0b6787b13c7f98464
[d126d]: https://github.com/mirage335-colossus/pumpModem/compare/0b895ef27d1391df5b32efd0b6787b13c7f98464...aff361fe26ab916314d696a1b0c1ad689bd7c301
