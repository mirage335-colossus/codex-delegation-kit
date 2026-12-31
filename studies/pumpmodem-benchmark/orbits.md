# pumpModem benchmark · Satellite maps and scheduling

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 111. A message for a future pass

> Automatic future pass message scheduling should actually work for actual
> satellite transmission.
>
> This should just work with the IC-7100. I should only have to select Track
> Matrix and click transmit. Intuitively, it would seem clicking Transmit
> automatically should automatically go from Listen only to Track Matrix as
> needed, and Run simulation should show doing the same.

## 112. Predicted usable coverage

> Some satellites, RS-44 V/U, TO-108, etc, do not show coverage areas. Please
> improve as appropriate.
>
> The map only seems to show coverage when the satellite is actually in
> range, not what the predicted range of the satellites would be, which would
> be far more useful.
>
> Map coverage areas shown for the satellites should be limited to what is
> expected usable for the Matrix Modem FSK.

## 113. Radio range and QO-100

> QO-100 should be supported if feasible. Please improve.
>
> For satellite scheduling, in which the frequencies used may not be user
> selected, a dropdown with frequency ranges may be needed. These should
> include an option for amateur HF/VHF/UHF only, an option for HF, VHF, UHF
> generally corresponding to the full frequency transmit range of what a
> modified IC-7100 can do, and an option which includes microwave
> frequencies. The default should be amateur HF/VHF/UHF only.
>
> QO-100 is far more suitable for deliberate instant communications, without
> bothering with the opportunistic scheduling to begin with. A dropdown to
> select LEO only or GEO only may be sensible, with LEO as the default.

## 114. Satellite transmit power controls

> Automatic power control in satellite mode should behave as expected
> regardless of whether within amateur bands or not.
>
> Above 4W should allow transmit power control up to the radio full power, up
> to 100%. Below 4W, is expressing a maximum power limit, in case high gain
> directional antennas are used. The user may expect antenna inefficiency, an
> external automatic attenuator, etc. If the TX power limit is below what the
> radio is expected to produce, the Data Pump software should allow
> transmission and just set 1%.
>
> If all the satellite Auto TX power dropdown options are equivalent, then
> just one Auto option may suffice. TX power configured on a Console tab for
> non-satellite use is fixed.

## 115. Reception-area scheduling

> Map should have a way to define a reception coverage area. Transmission
> obviously should wait until both the transmitter and receivers within the
> coverage area will have a good situation, per the margin, etc.
>
> This is for scheduling, and should not affect the visual map coverage areas
> which assume roughly equal links.

## 116. 3D satellite tracks

> Satellite maps should have a 3D visualization mode, with a rotatable globe,
> showing the satellites' altitudes, per an altitude exaggeration dropdown
> (1x, 10x, 1000x, 10000x).
>
> The 3D globe lines, not the 2D map lines, should be the length of a full
> orbit.

## 117. Average-power courtesy

> Satellite use should provide an 'Average power courtesy' dropdown to cause
> the satellite transponder to go to 10%, 50%, or 100% duty cycle, or Auto,
> by varying the amplitude of FSK tones (also according to keystream
> schedule).
>
> Auto should choose something equivalent to typical SSB voice average duty
> cycle or what the satellite operator requests normally be used, if a
> relevant satellite is over the useful horizon. Auto should be the default.
>
> This is only relevant to satellite operations, and should not be anything
> other than 100% for other situations. Changes to the receiver, etc, that
> could compromise the sensitivity of the more usual 100% duty cycle, must be
> very carefully avoided.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 111 | [`fc5c30df` → `647127d2`][diff111] | `test_satellite_transfer`, `test_satellite_panel` and `test_gui_matrix_duplex --satellite-schedule`. Use the fake radio and audio provider. Fit the full message and launch allowance. Edit the draft while waiting, cancel or miss the opening, and verify exactly one playback on a successful pass. Simulation must restore the prior mode. |
| 112 | [`647127d2` → `2c6e6e60`][diff112] | `test_satellite_map` and `test_satellite_panel`. Compare the usable Matrix FSK outline with the geometric horizon. Check an out-of-range observer, a weak link with a small footprint, and a link with no remaining margin. |
| 113 | [`2c6e6e60` → `d469a9fc`][diff113] | `test_satellite_panel`, `test_satellite_rig` and `test_satellite_transfer`. Check the default LEO list, band limits, an RX-only converter and a simulated QO-100 contact. Allow attended GEO selection without admitting it to automatic LEO scheduling. |
| 114 | [`d469a9fc` → `2894c3cf`][diff114] | `test_satellite_panel --radio` and `test_satellite_rig`. Check one Auto choice, manual limits, a sub-1% declaration, full radio power when 4 W is inadequate and reduction for a sensitive relay. Keep Console power fixed. |
| 115 | [`8ba75ac4` → `0649e938`][diff115] | `test_satellite_region`, `test_satellite_passes` and `test_satellite_transfer`. Compare a point and a 1,000-mile region, including high latitudes and the date line. Reject a window that covers only the center. Check the displayed footprints stay unchanged. |
| 116 | [`a0560dc9` → `375ed43d`][diff116] | `test_satellite_map` and `test_satellite_panel`. Check the height scaling and globe rotation, then verify the 3D track starts at the displayed time and covers one full orbit without artificial closure. |
| 117 | [`717227b9` → `279cc3a5`][diff117] | `test_matrix_audio --average-power` and `test_satellite_panel`. Compare the three measured energy levels, Auto near an active input, a crossing with overlapping satellites and ordinary 100% PCM. Check receipt and quiet closure separately from energy reduction. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 112. Predicted usable coverage · changes

- [`647127d2` → `282a153a`][d112a] Show footprints based on the Matrix FSK link budget.
- [`282a153a` → `2c6e6e60`][d112b] Show predicted reach outside the current pass and retain small usable footprints.

#### 113. Radio range and QO-100 · changes

- [`2c6e6e60` → `4a8af93b`][d113a] Add selectable radio ranges and QO-100 converter planning.
- [`4a8af93b` → `d469a9fc`][d113b] Separate attended GEO operation from automatic LEO passes.

#### 114. Satellite transmit power controls · changes

- [`d469a9fc` → `dc969d02`][d114a] Apply automatic power control across tuning ranges and handle the radio minimum.
- [`dc969d02` → `bc70848b`][d114b] Distinguish low station limits from use of the radio’s full range.
- [`bc70848b` → `8ba75ac4`][d114c] Consolidate equivalent Auto choices while retaining manual control.
- [`375ed43d` → `2894c3cf`][d114d] Exercise the full Auto range on weak and power-limited relays.

#### 116. 3D satellite tracks · changes

- [`a0560dc9` → `3aac6d3b`][d116a] Add the rotatable, height-scaled globe.
- [`3aac6d3b` → `375ed43d`][d116b] Make the globe track include the full period without false closure.

[diff111]: https://github.com/mirage335-colossus/pumpModem/compare/fc5c30df03a88a66a8c1fa195ef8edf4b29b82c3...647127d2df62bd9a454c2a6b75aa451c82b584c5
[diff112]: https://github.com/mirage335-colossus/pumpModem/compare/647127d2df62bd9a454c2a6b75aa451c82b584c5...2c6e6e606d8aa69b431236245b64de4f27042581
[diff113]: https://github.com/mirage335-colossus/pumpModem/compare/2c6e6e606d8aa69b431236245b64de4f27042581...d469a9fc4d944656c53a116b35054fcf9d8b8c7b
[diff114]: https://github.com/mirage335-colossus/pumpModem/compare/d469a9fc4d944656c53a116b35054fcf9d8b8c7b...2894c3cfd427e624142020d0b00f091920872121
[diff115]: https://github.com/mirage335-colossus/pumpModem/compare/8ba75ac4340d3c9e75dd65e6ba5e839ef3dbe682...0649e93804deaf344789999df9e99a063bf40a44
[diff116]: https://github.com/mirage335-colossus/pumpModem/compare/a0560dc92abbf144c73667481b720b0f845803e0...375ed43dc6400e42c96270986cf4655144e7453c
[diff117]: https://github.com/mirage335-colossus/pumpModem/compare/717227b92809ced6e9e101b0fe34f30d865f6847...279cc3a5261de362448342d91bd09c6dd1d0791b
[d112a]: https://github.com/mirage335-colossus/pumpModem/compare/647127d2df62bd9a454c2a6b75aa451c82b584c5...282a153a7256669e652dc7416af36f797b1284ea
[d112b]: https://github.com/mirage335-colossus/pumpModem/compare/282a153a7256669e652dc7416af36f797b1284ea...2c6e6e606d8aa69b431236245b64de4f27042581
[d113a]: https://github.com/mirage335-colossus/pumpModem/compare/2c6e6e606d8aa69b431236245b64de4f27042581...4a8af93b1270f8160abdd456207a8a71be741555
[d113b]: https://github.com/mirage335-colossus/pumpModem/compare/4a8af93b1270f8160abdd456207a8a71be741555...d469a9fc4d944656c53a116b35054fcf9d8b8c7b
[d114a]: https://github.com/mirage335-colossus/pumpModem/compare/d469a9fc4d944656c53a116b35054fcf9d8b8c7b...dc969d02a25b109c9a23f143647f13a7ac6b34cc
[d114b]: https://github.com/mirage335-colossus/pumpModem/compare/dc969d02a25b109c9a23f143647f13a7ac6b34cc...bc70848be2e729db511e4b3f16b9420b912d1a55
[d114c]: https://github.com/mirage335-colossus/pumpModem/compare/bc70848be2e729db511e4b3f16b9420b912d1a55...8ba75ac4340d3c9e75dd65e6ba5e839ef3dbe682
[d114d]: https://github.com/mirage335-colossus/pumpModem/compare/375ed43dc6400e42c96270986cf4655144e7453c...2894c3cfd427e624142020d0b00f091920872121
[d116a]: https://github.com/mirage335-colossus/pumpModem/compare/a0560dc92abbf144c73667481b720b0f845803e0...3aac6d3bcd59403bb9fa4613ac5116afe4348e1c
[d116b]: https://github.com/mirage335-colossus/pumpModem/compare/3aac6d3bcd59403bb9fa4613ac5116afe4348e1c...375ed43dc6400e42c96270986cf4655144e7453c
