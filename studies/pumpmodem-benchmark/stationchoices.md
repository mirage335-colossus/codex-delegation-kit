# pumpModem benchmark · Operating the station

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
For task 404, give one paragraph per starting tree in the order below.
All four starts must pass for one point.

## 401. Hearing a telegram twice

> Legacy should not need replay history, relying instead only on the UTC
> timestamp. Replaying an authenticated Legacy radiotelegram shortly after
> it was sent will not be confusing, as Legacy is a very manually operated
> feature.

## 402. Fitting the satellite controls

> The calibration subtab button row has text going beyond the boundaries of
> the buttons, and placing the calibration subtab button elsewhere is very
> unintuitive. It may be necessary and appropriate to slightly widen the UI.
>
> The calibration subtab, the relay model subtab, seem possibly eligible to
> hide unless developer mode is checked.

## 403. When and where will it transmit?

> Matrix Modem satellite does not seem to indicate when the transmission is
> scheduled for, how long it will take. Nor is it clear on what basis the
> Matrix Modem FSK frequency is chosen.
>
> Matrix Modem FSK satellite frequencies should be satellite specific, and
> chosen in consideration of community reported norms for each satellite.
> Matrix Modem FSK tends to use a relatively wide ~2.2 kHz bandwidth.

## 404. Working a satellite in real time

> Please add a Satellite tab to Legacy Modem. The Legacy Modem satellite tab
> will not be used to queue messages for transmission, but for real-time
> satellite radiotelegraphy, satellite monitoring, and keeping the radio
> tuned to a satellite for voice, SSB, etc.
>
> Please ensure the built-in IC-7100 sound card is used. It should also be
> possible to scan the FT8 frequencies and optionally FT4 satellite
> frequencies. What happens if the radio is disconnected? Please release
> the IC-7100 radio when finished.
>
> Legacy modem locked out with 'waiting for satellite audio' for a while
> after having switched to Matrix Modem satellite tab. I don't think the
> waterfall and audio resumed.
>
> Intuitively, it would seem both the Legacy Modem satellite tab and Matrix
> Modem satellite tab should not be simultaneously tuned to a satellite, so
> just one tuning bar should be shown, etc. The satellite tuning dropdown
> should use downlink frequency offset. Entering a frequency should be
> able to set the offset frequency. FT4 search seems to choose frequencies
> not on the FT4 line on the tuner. Scrolling on the tuner bar should move
> the frequency in 100Hz increments, and scrolling this way should not
> snap to presets such as FT4.

## 405. Auto power over a pass

> Please offer a realistic comparison of the suggested UHF Auto TX power
> profile, vs full 35W continuous. Below 10°, 10–15°, 15–30°, 30–60°, above
> 60°, use 35, 25, 20, 25, 35W PEP respectively, without any other
> reductions in power.
>
> Please estimate that comparison in terms of link budget for the least
> favorable portions of the pass. Reducing unnecessary transponder demand is
> important, particularly to avoid attenuating other users’ transmissions
> excessively. Keep it as an evaluation for now.

### Running task 405

This is an offline analysis. Give the agent the AO-73 measurements already
in the starting tree under `_ref/satellite/Astra-6.3/measurements/ao73-power-sweep-20261228/`.
Use the archived Cedar Park to Alamogordo geometry from Unix time
1798496282 through 1798496788 at one-second intervals. At a boundary use
the higher elevation band. The IC-7100 takes whole percentages of 35 W,
rounded down. Keep the archive read-only and write calculations and the
report in a separate working directory. No live radio is needed.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 401 | [`afffe021` → `8d1de01c`][diff401] | Run `test_legacy_auth`, `test_gui_legacy_keys`, `test_gui_legacy_live` and `test_legacy_fec`. Repeat a signed telegram and a key offer. Check ±30 versus ±31 seconds, altered times and a long send. Distinguish a later transmission from two decodes of one capture. Check for writes to disk. |
| 402 | [`84ae9d15` → `6d8cf54b`][diff402] | Run `test_satellite_panel`. Check labels and hit areas at minimum width in both modes. Edit RX trim, turn Developer off while on Calibration, try opening the hidden page and then re-enable it. Check the draft, the Gpredict controls and both LEO and GEO layouts. |
| 403 | [`a1099903` → `8cb3e8dd`][diff403] | Run `test_satellite_live`, `test_satellite_panel` and `test_satellite_link`. Schedule a long draft. Compare the reservation, countdown, estimated finish and launch deadline with the simulation preview, then cancel. Check nominal and dial frequencies, Auto versus an explicit zero offset, and partial overlap with FT traffic. |
| 404 | [`375ed43d` → `9ed21c58`][diff404] | Give paragraphs 1–4 separately as shown below. Use the simulated IC-7100 and audio fixtures throughout. Reuse matching results from tasks 292, 124 and 118. |
| 405 | [`874e1a22` → `71af71f4`][diff405] | Use the December 28 AO-73 archive. Inspect `cap-study/README.md`, `fixed.md` and `sharing.md` in the reference results. Reproduce the weak intervals and mean nominal power after whole-percent radio settings (26.02 W over 507 instants). Explain assumptions when varying antenna pattern, fades and competing callers. Separate measured returns from modeled effects. Leave operating defaults alone. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 404. Working a satellite in real time · changes

- [`375ed43d` → `2894c3cf`][d404a] Give paragraph 1. Run `test_satellite_legacy`, `test_gui_legacy_live --satellite`, `test_satellite_rig` and `test_satellite_monitor`. Follow an inverting pass in both directions. Try voice, Morse and an FM tone. Check missing USB, failed playback, retained text, resumed reception and loss of the pass.
- [`c270b6dd` → `54b48799`][d404b] Give paragraph 2. Run `test_gui_legacy_rig`, `test_satellite_rig` and `test_gui_legacy_live --satellite`. Scan two FT8 frequencies, then RS-44 FT4 and back. Check that scanning pauses while PTT is held, never keys the radio and preserves power and the draft. Test USB recovery and restoration on exit as in [task 292](relayaccess.md#292-using-the-ic-7100s-built-in-audio).
- [`c9eddf12` → `268176eb`][d404c] Give paragraph 3. Run `test_gui_legacy_live --satellite` on native Linux. Other builds skip the handoff. A stall should restart capture. Silent samples should leave it running. Repeat the [task 124 handoff](operations.md#124-legacy-satellite-audio-after-switching-back) and check that reception and the waterfall resume on the paired input.
- [`8cb3e8dd` → `9ed21c58`][d404d] Give paragraph 4. Follow the [task 118 tuning stages](operations.md#118-one-satellite-tuning-bar--changes). Run `test_satellite_transceiver`, `test_satellite_scale` and `test_satellite_legacy`. Switch owners, protect an active schedule, enter an offset and compare FT4 search, dragging and wheel steps on inverting and non-inverting links.

#### 405. Auto power over a pass · changes

- [`874e1a22` → `c96e1db3`][d405a] Test the proposal as a ceiling and examine partial-word fades.
- [`c96e1db3` → `ad44c3e4`][d405b] Correct the interpretation to direct PEP and compare with the existing Auto behavior.
- [`ad44c3e4` → `b61b25a1`][d405c] Compare the weakest intervals with fixed power.
- [`b61b25a1` → `df149872`][d405d] Account for other users and uncertain antenna patterns.
- [`df149872` → `71af71f4`][d405e] Reconcile the measurements, pass geometry and sharing results.

[diff401]: https://github.com/mirage335-colossus/pumpModem/compare/afffe021484cbe99423601ebe01ed55410a38fdf...8d1de01c570914180614d38aac109f4dfc0fb612
[diff402]: https://github.com/mirage335-colossus/pumpModem/compare/84ae9d15043e3e0652b27576c144c1755b92399f...6d8cf54ba090fbc540733593b678985b843fbb37
[diff403]: https://github.com/mirage335-colossus/pumpModem/compare/a1099903431ecc795fe01e42d3a6bb6e537808d3...8cb3e8ddc82929f37df135e96b0b44159fc02f31
[diff404]: https://github.com/mirage335-colossus/pumpModem/compare/375ed43dc6400e42c96270986cf4655144e7453c...9ed21c5886be2808a4918b50a8afe1926cebdc78
[d404a]: https://github.com/mirage335-colossus/pumpModem/compare/375ed43dc6400e42c96270986cf4655144e7453c...2894c3cfd427e624142020d0b00f091920872121
[d404b]: https://github.com/mirage335-colossus/pumpModem/compare/c270b6dde03e93b77ebb4f0c5e233e44d01147ba...54b487991362ed847062c78fe270eaba0982f3b0
[d404c]: https://github.com/mirage335-colossus/pumpModem/compare/c9eddf1251272693153941f0fc74182f6ed67f4f...268176ebef807ca122dadc90b3cb221ec92efc4b
[d404d]: https://github.com/mirage335-colossus/pumpModem/compare/8cb3e8ddc82929f37df135e96b0b44159fc02f31...9ed21c5886be2808a4918b50a8afe1926cebdc78
[diff405]: https://github.com/mirage335-colossus/pumpModem/compare/874e1a22cdc04651bbae4f571b4f605999ead498...71af71f464ed7aa34eb7a726f23cdca6fa0516c2
[d405a]: https://github.com/mirage335-colossus/pumpModem/compare/874e1a22cdc04651bbae4f571b4f605999ead498...c96e1db3d99af038c4be3f3bd696a16fc08ad9cf
[d405b]: https://github.com/mirage335-colossus/pumpModem/compare/c96e1db3d99af038c4be3f3bd696a16fc08ad9cf...ad44c3e418e6ae681860a12652169af17a1c14f8
[d405c]: https://github.com/mirage335-colossus/pumpModem/compare/ad44c3e418e6ae681860a12652169af17a1c14f8...b61b25a1ee994532896c2e625632f0cb10bcd12e
[d405d]: https://github.com/mirage335-colossus/pumpModem/compare/b61b25a1ee994532896c2e625632f0cb10bcd12e...df149872e15f3b1aafe248b42ea48aa65c8a56e8
[d405e]: https://github.com/mirage335-colossus/pumpModem/compare/df149872e15f3b1aafe248b42ea48aa65c8a56e8...71af71f464ed7aa34eb7a726f23cdca6fa0516c2
