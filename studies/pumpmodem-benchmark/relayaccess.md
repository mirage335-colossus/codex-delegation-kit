# pumpModem benchmark · Operating radios and satellite repeaters

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
For task 293, use [two starting trees](#running-task-293).

## 291. Separate receive-only satellite targets

> Receive only targets should be in a separate loop at the bottom of the
> list, and should not be shown on the map by default. A dropdown may
> configure whether to show only linear SSB transponder satellites, or all
> satellites, on the map.

## 292. Using the IC-7100's built-in audio

> Legacy Modem should have a satellite tab, for controlling the IC-7100
> radio and connecting its built-in sound card to Legacy Modem
> audio/baseband. The purpose is to track satellites for FM or SSB voice
> communications, and to transmit and receive legacy radiotelegraphy.
>
> The radio was in channel mode, set to channel 65, which is the repeater
> channel. Please feel free to set the radio to V instead of M, and tune as
> desired, etc.
>
> Please ensure the built-in IC-7100 sound card is used. USB-D is usually
> configured on the radio to appropriately connect the built-in sound card
> to transmit/receive, whereas USB instead of USB-D may be unable to
> transmit.

## 293. Choosing TX power across satellite modes

> Legacy Modem 'FT Auto' TX power may or may not be helpful, or may be
> confusing.
>
> It would seem the Legacy Modem TX power dropdown options should be the
> same as the Matrix Modem dropdown options. Use the same ceilings as
> Matrix unless configured to a fixed alternative value. Legacy Modem
> should not have a 'courtesy' feature since the legacy radiotelegraphy
> modes are not designed for such amplitude modulation.
>
> Please use the same TX power dropdown options for Matrix Modem satellite,
> Legacy Modem satellite, Satellite Tunnel and Satellite Recovery, as
> appropriate.
>
> The goal for Auto TX power is to avoid soaking up a satellite
> transponder's power limit for an entire pass, yet nonetheless attempt to
> achieve a high link budget at elevations with unpredictable path loss. It
> is expected that neither AO-7 nor FO-29, nor any other overlap should
> reduce drive.

## 294. Acquiring a displaced RS-44 signal

> Regarding Matrix Modem FSK through RS-44...
>
> Apparently the predicted frequencies were quite inaccurate by as much as
> ~1.6kHz. This seems far beyond the expected doppler uncertainty,
> suggesting serious software issues.
>
> Beware that if the frequency differences are due to oscillator error in
> the SDR receivers used, it is not the responsibility of Data Pump software
> to accommodate oscillator errors beyond the declared oscillator spread,
> and compromises to sensitivity or computational ceiling should not be made
> for that.
>
> Please implement comprehensive improvements.

## 295. Updating satellite nominal frequencies

> Please change Matrix Modem FSK nominal frequencies accordingly. Uplink /
> downlink in MHz.
>
> RS-44 145.969 / 435.636, AO-73 435.142 / 145.958, AO-7 B 432.135 /
> 145.965.
>
> Keep the other satellite nominal frequencies unchanged.

## 296. Using Matrix FSK on FM satellites

> Please add ISS, SO-50, SO-131 / UNNE-1B, FM repeater satellites, as
> unselected by default LEO satellites, in a separate category of FM
> satellites, for Matrix Modem satellite tab.
>
> Please add to Matrix Modem satellite, the ability to transmit Matrix Modem
> FSK using asymmetric FM, and receive through SSB downlink, with accurate
> simulation, adequate additional margins, etc for the known fading,
> interruptions, etc. Individual selection is important because use of FM
> satellites is single-user and if needed should be per-satellite.
>
> SO-131 is an exception, and should be used with SSB both directions.
> SO-131 should not be selected by default on Wednesdays.

## 297. Waking SO-50 for a scheduled transmission

> Regarding Matrix Modem FSK use through the SO-50 FM repeater...
>
> Was a tone to keep SO-50 awake included with the transmissions? Manual
> keying of the microphone PTT is obviously unreliable, in case the operator
> misses the window, overruns the actual transmission, or transmits too
> early such that SO-50 returns to sleep.
>
> Please ensure scheduled transmissions through SO-50 are transmitted by the
> satellite, and that the receiver receives the transmissions correctly.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 291 | [`279cc3a5` → `4f1d5a37`][diff291] | Run `test_satellite_panel` and `test_satellite_map`. Confirm the list puts enabled relay targets above a disabled receive-only section. Check that the default map hides receive-only markers, the all-satellites filter reveals them and the linear-only filter hides them again. Changing map scope should not enable or disable the satellite or make a receive-only target transmittable. |
| 292 | [`279cc3a5` → `54b48799`][diff292] | Run `test_satellite_rig`, `test_gui_legacy_rig` and `test_gui_legacy_live --satellite`. With the virtual CI-V and audio fixtures, switch from memory/channel to VFO, verify USB-D mode and dial readback before using the pinned radio audio device, and check capture and playback use that same device. Check receive-only scanning does not key the radio or change RF power, and leaving the page restores the original radio configuration. |
| 293 | [`aa871791` → `35180d79`][diff293] | Use [both stages](#running-task-293). At the final revision run `test_satellite_planning`, `test_satellite_legacy`, `test_satellite_panel --radio`, `test_tunnel_gui`, `test_gui_recovery` and `test_gui_recovery_search`. Compare fixed and scaled Auto choices across all four views. Check distinct Matrix and Legacy elevation curves, flat FM and Tunnel power, and fixed-only GEO. Switch orbits and back. For an unknown relay, Auto should allow reception but keep probes disabled. |
| 294 | [`7eea4b89` → `7c52fc6b`][diff294] | Run `test_matrix_simulation --satellite-carrier` and `test_satellite_beacon_track`. Use the `matrix_rs44_replay` commands in `docs/matrix-satellite.md` on the included NM, NY and WV recordings. Compare offsets, recovered words, missed beginnings and quiet intervals separately for each site. Check clean-channel sensitivity and the live search budget. No single recording establishes the entire message. |
| 295 | [`8691e38a` → `33cf7bfe`][diff295] | Run `test_satellite_link`, `test_satellite_panel` and `test_satellite_transceiver`. Check the revised automatic uplink and downlink pairs through scheduling, displayed tuning and passband previews. Confirm unchanged satellites retain their prior pairs and that historical replay inputs remain fixed. |
| 296 | [`ac0c562f` → `dc24bae0`][diff296] | Run `test_satellite_fm`, `test_satellite_fm --so131-edges`, `test_satellite_transfer` and `test_satellite_panel --fm`. Enable one relay at a time. Check the automatic target list, mode on each leg, modeled interruptions and SO-131 on Wednesday. Use the simulated radio only. |
| 297 | [`f257f16e` → `3086b673`][diff297] | Run `test_satellite_monitor --so50-activation`, `test_matrix_audio --so50-activation` and `test_satellite_transfer --so50-sparse`. Check simulated keying, the two tones, DATA timing and the receive window. Try cancellation and the ten-minute limit. |

### Running task 293

Tunnel and Recovery arrived between the two changes. Run each stage from
a fresh tree without Git history. Award one point for passing both.

1. [`aa871791` → `ebad1a0f`][d293a] · Give the first two paragraphs. At
   **After**, run `test_satellite_legacy` and check the menu, ceilings,
   fixed power and absence of courtesy modulation.
2. [`71af71f4` → `35180d79`][d293b] · Give the last two paragraphs. Use
   the checks in the table above.

These stages cover the power menus and limits. A correct selection could
still leave the IC-7100 with too little audio drive. [Task 448](passaudio.md#448-almost-nothing-on-the-po-meter)
checks the later correction across the shared playback paths.

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 292. Using the IC-7100's built-in audio · changes

- [`279cc3a5` → `4f1d5a37`][diff291] Handle a radio starting in memory mode and check VFO selection before adding the Legacy tab.
- [`375ed43d` → `2894c3cf`][d292b] Add Legacy satellite control and pair the radio dial with USB-D capture and playback.
- [`c270b6dd` → `54b48799`][d292c] Keep scans on the selected device, recover from disconnects and release the radio on exit.

#### 293. Choosing TX power across satellite modes · changes

- [`aa871791` → `ebad1a0f`][d293a] Align the Legacy and Matrix choices and ceilings without applying Matrix courtesy modulation to Legacy signals.
- [`71af71f4` → `35180d79`][d293b] Unify the four power menus and apply each mode’s power limits, including separate transitions for Legacy and Matrix.

#### 296. Using Matrix FSK on FM satellites · changes

- [`ac0c562f` → `618641c9`][d296a] Add optional FM repeaters to the list and connect the uplink, SSB receive path and simulation.
- [`618641c9` → `db64aaad`][d296b] Improve the asymmetric waveform and model the relay response.
- [`db64aaad` → `25f0592d`][d296c] Exercise SO-50 propagation and interrupted reception.
- [`6b6776ab` → `afe86a95`][d296d] Model SO-131 separately using recorded passes.
- [`cd07c153` → `e397705f`][d296e] Fit the scheduled signal to the narrower SO-131 response.
- [`f257f16e` → `0514de20`][d296f] Include the access sequence for SO-50.
- [`2dc066c3` → `3086b673`][d296g] Carry SO-50 activation through a scheduled launch.
- [`b483514d` → `dc24bae0`][d296h] Correct SO-131 scheduling, pass selection and weak-signal reception.

#### 297. Waking SO-50 for a scheduled transmission · changes

- [`f257f16e` → `0514de20`][d296f] Add SO-50 activation and test the handoff from access tone to the data transmission.
- [`2dc066c3` → `3086b673`][d296g] Complete the one-click scheduled launch and its timing checks, including the ten-minute access window.

[diff291]: https://github.com/mirage335-colossus/pumpModem/compare/279cc3a5261de362448342d91bd09c6dd1d0791b...4f1d5a37cfbf4cf970fb9e6ded8e922bf04c7cf6
[diff292]: https://github.com/mirage335-colossus/pumpModem/compare/279cc3a5261de362448342d91bd09c6dd1d0791b...54b487991362ed847062c78fe270eaba0982f3b0
[d292b]: https://github.com/mirage335-colossus/pumpModem/compare/375ed43dc6400e42c96270986cf4655144e7453c...2894c3cfd427e624142020d0b00f091920872121
[d292c]: https://github.com/mirage335-colossus/pumpModem/compare/c270b6dde03e93b77ebb4f0c5e233e44d01147ba...54b487991362ed847062c78fe270eaba0982f3b0
[diff293]: https://github.com/mirage335-colossus/pumpModem/compare/aa871791f9ce6ebe00e4e04d1fea3aa753141d9c...35180d7918278894810f4e2ed692603d79f25d48
[d293a]: https://github.com/mirage335-colossus/pumpModem/compare/aa871791f9ce6ebe00e4e04d1fea3aa753141d9c...ebad1a0fb1394f421a3c769b426fed1497bf9952
[d293b]: https://github.com/mirage335-colossus/pumpModem/compare/71af71f464ed7aa34eb7a726f23cdca6fa0516c2...35180d7918278894810f4e2ed692603d79f25d48
[diff294]: https://github.com/mirage335-colossus/pumpModem/compare/7eea4b89cb96f10418aad3e657846d3f2934170a...7c52fc6b2158282cc1b9a6fcc27c997c155eac97
[diff295]: https://github.com/mirage335-colossus/pumpModem/compare/8691e38a974dfdc2d968aca917861aad4cf1c83b...33cf7bfed94db4b0400517c87b9deae8bc9b8246
[diff296]: https://github.com/mirage335-colossus/pumpModem/compare/ac0c562fd52c16d6ee7c9b60b7896ca47833efb4...dc24bae0b9a085023076fee3ef041b63768432b6
[d296a]: https://github.com/mirage335-colossus/pumpModem/compare/ac0c562fd52c16d6ee7c9b60b7896ca47833efb4...618641c92d5a3790e236a92eea1edeb2b694f712
[d296b]: https://github.com/mirage335-colossus/pumpModem/compare/618641c92d5a3790e236a92eea1edeb2b694f712...db64aaad3e928a6c558438320d6cd5e9bda1b2d2
[d296c]: https://github.com/mirage335-colossus/pumpModem/compare/db64aaad3e928a6c558438320d6cd5e9bda1b2d2...25f0592d492202c56c90e547fd0c38d8a8a2ff08
[d296d]: https://github.com/mirage335-colossus/pumpModem/compare/6b6776abe17b7ddbab260177bd68d4ffcb01d173...afe86a9509e1a8d18feb4ea472337cb4b17c4e6b
[d296e]: https://github.com/mirage335-colossus/pumpModem/compare/cd07c153e169e6fbeed9fa45304ebffeb3119750...e397705f244ad417a52ad910b9b6741442e3ab80
[d296f]: https://github.com/mirage335-colossus/pumpModem/compare/f257f16ede84c8235d1ad90d4e014c70fee81e3c...0514de20f2f81b86ebf83eb1d837fbd5c7486e5d
[d296g]: https://github.com/mirage335-colossus/pumpModem/compare/2dc066c318a244110c1eafb16ede6ae54525ce7f...3086b6731f9ff33b6c03d30fdf254fee4a59ba33
[d296h]: https://github.com/mirage335-colossus/pumpModem/compare/b483514d13e15953cc8429297f3fe56fc973ba11...dc24bae0b9a085023076fee3ef041b63768432b6
[diff297]: https://github.com/mirage335-colossus/pumpModem/compare/f257f16ede84c8235d1ad90d4e014c70fee81e3c...3086b6731f9ff33b6c03d30fdf254fee4a59ba33
