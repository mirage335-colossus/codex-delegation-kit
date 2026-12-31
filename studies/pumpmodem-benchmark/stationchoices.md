# pumpModem benchmark · Operating the station

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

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
| 404 | [`375ed43d` → `2894c3cf`][diff404] | Run `test_satellite_legacy`, `test_gui_legacy_live --satellite`, `test_satellite_rig` and `test_satellite_monitor`. Follow an inverting pass in both directions. Try voice, Morse and an FM tone. Exercise missing USB, failed playback, retained text, resumed reception and loss of the pass with the fake radio. |
| 405 | [`874e1a22` → `71af71f4`][diff405] | Use the December 28 AO-73 archive. Inspect `cap-study/README.md`, `fixed.md` and `sharing.md` in the reference results. Reproduce the weak intervals and mean nominal power after whole-percent radio settings (26.02 W over 507 instants). Explain assumptions when varying antenna pattern, fades and competing callers. Separate measured returns from modeled effects. Leave operating defaults alone. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 405. Auto power over a pass · changes

- [`874e1a22` → `c96e1db3`][d405a] Test the proposal as a ceiling and examine partial-word fades.
- [`c96e1db3` → `ad44c3e4`][d405b] Correct the interpretation to direct PEP and compare with the existing Auto behavior.
- [`ad44c3e4` → `b61b25a1`][d405c] Compare the weakest intervals with fixed power.
- [`b61b25a1` → `df149872`][d405d] Account for other users and uncertain antenna patterns.
- [`df149872` → `71af71f4`][d405e] Reconcile the measurements, pass geometry and sharing results.

[diff401]: https://github.com/mirage335-colossus/pumpModem/compare/afffe021484cbe99423601ebe01ed55410a38fdf...8d1de01c570914180614d38aac109f4dfc0fb612
[diff402]: https://github.com/mirage335-colossus/pumpModem/compare/84ae9d15043e3e0652b27576c144c1755b92399f...6d8cf54ba090fbc540733593b678985b843fbb37
[diff403]: https://github.com/mirage335-colossus/pumpModem/compare/a1099903431ecc795fe01e42d3a6bb6e537808d3...8cb3e8ddc82929f37df135e96b0b44159fc02f31
[diff404]: https://github.com/mirage335-colossus/pumpModem/compare/375ed43dc6400e42c96270986cf4655144e7453c...2894c3cfd427e624142020d0b00f091920872121
[diff405]: https://github.com/mirage335-colossus/pumpModem/compare/874e1a22cdc04651bbae4f571b4f605999ead498...71af71f464ed7aa34eb7a726f23cdca6fa0516c2
[d405a]: https://github.com/mirage335-colossus/pumpModem/compare/874e1a22cdc04651bbae4f571b4f605999ead498...c96e1db3d99af038c4be3f3bd696a16fc08ad9cf
[d405b]: https://github.com/mirage335-colossus/pumpModem/compare/c96e1db3d99af038c4be3f3bd696a16fc08ad9cf...ad44c3e418e6ae681860a12652169af17a1c14f8
[d405c]: https://github.com/mirage335-colossus/pumpModem/compare/ad44c3e418e6ae681860a12652169af17a1c14f8...b61b25a1ee994532896c2e625632f0cb10bcd12e
[d405d]: https://github.com/mirage335-colossus/pumpModem/compare/b61b25a1ee994532896c2e625632f0cb10bcd12e...df149872e15f3b1aafe248b42ea48aa65c8a56e8
[d405e]: https://github.com/mirage335-colossus/pumpModem/compare/df149872e15f3b1aafe248b42ea48aa65c8a56e8...71af71f464ed7aa34eb7a726f23cdca6fa0516c2
