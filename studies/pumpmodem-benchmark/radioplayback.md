# pumpModem benchmark · Power and playback through satellite relays

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 360. Low, unsteady power on the IC-7100

> Regarding Matrix Modem FSK with the IC-7100... Low transmit power far
> below the radio capabilities and poor amplitude steadiness. Transmitting
> FM, I see ~100% on the Po meter instead of 50%.
>
> Please maximize useful transmitted energy. The adaptive transitions should
> be default in all cases unless a particular radio has been proven better
> off without adaptive transitions.
>
> Apparently keyed phase transitions between tones were removed for
> satellite Matrix Modem FSK, without sensitivity or airtime advantage,
> despite an apparently catastrophic effect on LPI. These phase transitions
> should be brought back in all cases.

## 361. How much FM power gets through?

> Regarding Matrix Modem FSK through FM satellites...
>
> A mere ~0.106dB improvement over conventional sinusoidal FM is very
> surprising. Useful RF power approaching 80% was expected. Please revise
> the conversion of the FSK tones to asymmetric FM appropriately. Please do
> not drastically complicate the receiver.

## 362. The pitch slides, then the sound stops

> Audio output for Virtual transceiver satellite tunnel drifts off every few
> seconds. Pitch slides out of tune and resets.
>
> There are still pauses in the audio, as if Satellite Tunnel is now having
> difficulty keeping up in real-time, at least with Virtual transceivers.
> This is at 1×.
>
> Please comprehensively implement improvements as appropriate.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 360 | [`366989ee` → `6a27b95a`][diff360] | Run `test_matrix_audio --average-power`, `test_matrix_interleave --glide`, `test_matrix_wire_vectors` and `test_satellite_link`. Check the defaults in Console and Satellite with the IC-7100 and an unknown radio. Compare adaptive and fixed transitions at equal filtered peak with keyed phases in both runs. Separately verify keyed phase on repeated tones and across word boundaries, including Doppler correction and AO-7 ramps. The software measurements establish neither radio output nor interception probability. |
| 361 | [`618641c9` → `db64aaad`][diff361] | Run `test_matrix_fm_exciter` and `test_satellite_fm`. Compare wanted sideband power and coherent reception with sinusoidal FM through the same voice filters. Include the lowest tone and complete keyed intervals. Explain the measured limit. The 80% figure is a hypothesis. |
| 362 | [`3dcbe712` → `72cd7979`][diff362] | On Linux run `ctest -R '^(virtual_speaker\|virtual_audio\|virtual_tunnel_gui)$'` with the default 2× GUI pass. Check pitch, stalls, catch-up and skips. Then run `DATAPUMP_TEST_GUI_TUNNEL_1X=1 ctest -V -R '^virtual_tunnel_gui$'` on its own. Require the guest to display the exact scheduled page and the host to finish playback. Through delivery the paced guest must report `speaker=started`, `underruns=0` and `dropped_blocks=0`. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 360. Low, unsteady power on the IC-7100 · changes

- [`366989ee` → `9602649f`][d360a] Adapt tone changes for the measured IC-7100 case and compare useful power.
- [`9602649f` → `6a27b95a`][d360b] Make adaptive transitions the default across radios. Restore keyed phase changes in both Console and Satellite.

#### 362. The pitch slides, then the sound stops · changes

- [`3dcbe712` → `0f8f6b28`][d362a] Stabilize pitch when packets arrive unevenly.
- [`0f8f6b28` → `3c110e6d`][d362b] Keep both stations moving during a search, including just after a skip.
- [`3c110e6d` → `72cd7979`][d362c] At 1×, request 2,400 samples every 50 ms during the two-application pass. Check the speaker counters when the message arrives. The default null sink accepts audio immediately.

[diff360]: https://github.com/mirage335-colossus/pumpModem/compare/366989eeee04febba10f6589fa7f789eb6e7200e...6a27b95adb27829d97bc712540b196609a0d7eb3
[d360a]: https://github.com/mirage335-colossus/pumpModem/compare/366989eeee04febba10f6589fa7f789eb6e7200e...9602649f60421190d770f7054486e81e7b20d9f5
[d360b]: https://github.com/mirage335-colossus/pumpModem/compare/9602649f60421190d770f7054486e81e7b20d9f5...6a27b95adb27829d97bc712540b196609a0d7eb3
[diff361]: https://github.com/mirage335-colossus/pumpModem/compare/618641c92d5a3790e236a92eea1edeb2b694f712...db64aaad3e928a6c558438320d6cd5e9bda1b2d2
[diff362]: https://github.com/mirage335-colossus/pumpModem/compare/3dcbe712bd764bcbab413757ac007014722ff374...72cd797928b8f2d87837dbe881baa528e02449ef
[d362a]: https://github.com/mirage335-colossus/pumpModem/compare/3dcbe712bd764bcbab413757ac007014722ff374...0f8f6b28062cef6236c1edbe8450abd18ca3beca
[d362b]: https://github.com/mirage335-colossus/pumpModem/compare/0f8f6b28062cef6236c1edbe8450abd18ca3beca...3c110e6dd96db4cedd0d0308411a3a10f552463f
[d362c]: https://github.com/mirage335-colossus/pumpModem/compare/3c110e6dd96db4cedd0d0308411a3a10f552463f...72cd797928b8f2d87837dbe881baa528e02449ef
