# pumpModem benchmark · Satellite Tunnel

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 167. Two hours for a single pass

> For Satellite Tunnel...
>
> For the 100x divider intended for higher sensitivity to be useful, it must
> complete transmission within satellite pass duration. 2hours is well beyond
> what LEO satellites can usually support.
>
> For the 1x divider intended for maximum throughput, it would be best to
> capture more of the 1200bps native throughput to complete transmission of
> substantial file chunks or entire files within a single pass.
>
> Additional 25x and 50x rate dividers also seem possibly useful.
>
> Paging in particular benefits from completing during a single pass.
> Allow short read-only pages, but this should be transparent to the
> operator. If effective encryption is not used, the absence of effective
> signature as well is important for the user to notice.
>
> Default rate divider should be Auto. Auto should prefer the lowest rate,
> highest divider, 100x, if the pass is long enough duration to support that.
> Otherwise, 50x should be used.

## 168. Weak downlinks near the horizon

> Tolerance of missing some of a pass due to ground obstruction, particularly
> missing a portion of the pass at low elevations, would be desirable for
> lower rates.
>
> The downlink receiver on the ground should be using SSB reception, and
> computationally intensive historical search, for the higher sensitivity
> reception used by default.
>
> Please ensure the opportunity for proper sensitive FSK decoding, using both
> energy at frequency positions per the rate, etc, and phase decoding, etc,
> is not missed.

## 169. Maintaining a prediction offline

> Satellite Tunnel should improve and maintain satellite predictions for its
> satellites, and use these improved and maintained satellite predictions,
> for offline continued satellite usability.
>
> Full precision should be used effectively by Satellite Tunnel. The
> predictions files, etc, should be shared between Satellite Tunnel and
> Matrix Modem satellite, etc. All improvements and maintenance of satellite
> predictions should be available throughout Data Pump.
>
> Unnecessary arbitrary limits on the long-term validity of the predictions
> should not be imposed. The predictions should remain valid about as long as
> likely to.

## 170. A quiet digipeater

> Optional low-duty-cycle active probes can be minimally disruptive, using
> just a packet to get the satellite to emit some energy if it is actually
> quiet. Both 12kHz IC-7100 IF and narrower SSB scanning should be supported,
> with simulations to demonstrate usefulness.
>
> These satellites in particular seem to have rather unstable orbits. It
> seems the three day wait is too long. If active probes are enabled, it is
> better to not wait more than three quiet satellite passes before sending
> active probes at least every other pass, until much more plentiful activity
> or Satellite Tunnel message, etc, happens.

## 171. Keeping the Tunnel clock current

> Auto clock, in the case of Satellite Tunnel from HF/LF, is needed to keep
> the predictions derived accurate, based on accurate time.
>
> VLF converter expectation should not be available. Either the IC-7100 will
> be used, or another transceiver will be used, etc. It is part of the
> definition of the transceiver itself, whether VLF is receivable, and this
> is not something for modems to override.
>
> The time signals that have been accessible to the IC-7100 should be useful
> enough already.

## 172. A pass both stations can use

> Satellite Tunnel should use realistic simulated pass durations, including
> usual vegetation obstruction at low elevations, some blocked pass time as a
> result, and simulated pass duration based on coverage area passing by, etc.
>
> Satellite Tunnel map needs map controls... full window map, uplink site,
> downlink site. Self/Other location should be possible to set from all of
> the preset locations, as well latitude/longitude coordinates for each. Self
> position may be overridden, etc, as usual, by GNSS-community.

## 173. Choosing a radio for Satellite Tunnel

> Satellite Tunnel should use the transceiver control row, with the usual
> controls, and, as appropriate, the usual tuner bar. As is the case for
> Matrix Modem satellite and Legacy Modem satellite, IC-7100, not Manual
> control, is the default for Satellite Tunnel.
>
> Live audio should be the default. Satellite Tunnel receiving its own
> transmission should not be the default.
>
> Satellite Tunnel should, uniquely, refuse to transmit if the callsign is
> not set if that is needed to construct an acceptable packet.

## 174. Keeping a failure test running

> Regarding Satellite Tunnel...
>
> Tests complete should enumerate whether any tests failed.
>
> Test to fail should continue until the user stops the test, accumulating
> failures in the log, and not providing diagnostics for the successes. This
> serves the same purpose it does for other modems.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 167 | [`1d8d3063` → `d55b1871`][diff167] | Run `test_tunnel_pass`, `test_tunnel_security`, `test_tunnel_gui` and `test_tunnel_sensitivity`. Check a short page and an authenticated 1× file against their pass budgets. The unsigned public page must be clearly labeled and read-only. Auto should use an earlier feasible 50× pass and prefer 100× when it fits. Lose replies at either edge. |
| 168 | [`d55b1871` → `ec5088e8`][diff168] | Run `test_tunnel_sideband`, `test_tunnel_tracking`, `test_tunnel_pass` and `test_tunnel_simulation`. Compare clean FM and SSB, then weak signals, residual Doppler and missing pass edges. Check delivery once, no page from noise and correct behavior after a tracking reset. |
| 169 | [`ec5088e8` → `adb9bfb1`][diff169] | Run `test_tunnel_maintenance`, `test_tunnel_evolution`, `test_tunnel_sparse` and `test_tunnel_endurance`. Check predictions on later unseen passes, renewal from independent observations, rejection after conflicting evidence, shared withdrawal and reload. Distinguish improvement from simply extending an expiry date. |
| 170 | [`437b39c1` → `adb9bfb1`][diff170] | Run `test_tunnel_probe` and `test_tunnel_probe_sweep` in simulation. Check both receive widths, three quiet passes, prior quiet confirmation, intervening traffic and an operator message. Compare held-out forecasts with and without useful returns. Check bounded airtime and no duplicate attempts. |
| 171 | [`437b39c1` → `d0428632`][diff171] | Run `test_tunnel_time_scan` and `test_tunnel_gui`. Check the recorded WWV signal and simulated WWVB calendar, a discontinuity and handoff to another station. Protect scheduled windows and verify the modem has no separate converter override. |
| 172 | [`adb9bfb1` → `d0428632`][diff172] | Run `test_tunnel_gui` and `test_tunnel_simulation`. Compare a nearby pair and stations on opposite sides of Earth. Check masked pass edges, overlap and selection of the first usable pass. Move each endpoint independently, update Self and clear Other. |
| 173 | [`adb9bfb1` → `d0428632`][diff172] | Run `test_tunnel_gui` and `test_tunnel_radio` using their disconnected and simulated devices. Check normal launch, missing and valid callsigns, echo after switching sources, manual stereo channel choice and modulation changes as rate changes. |
| 174 | [`adb9bfb1` → `d0428632`][diff172] | Run `test_tunnel_gui --all` and `test_tunnel_simulation`. Continue into a second round, then stop. Check distinct trials, failure-only detail and the retained count. Compare with normal completion and ensure cancellation records only measured cases. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 167. Two hours for a single pass · changes

- [`1d8d3063` → `f5f9b089`][d167a] Fit paging and faster file transfers into a pass, preserving their different handling rules.
- [`f5f9b089` → `d55b1871`][d167b] Choose the rate from usable pass time and cover blocked openings and endings.

#### 169. Maintaining a prediction offline · changes

- [`ec5088e8` → `437b39c1`][d169a] Learn from received signals and use checked predictions across passes.
- [`437b39c1` → `f921d718`][d169b] Carry precise published elements and observation history across sessions and modems.
- [`f921d718` → `74d9e770`][d169c] Exercise sparse observations, changing orbits and held-out passes.
- [`74d9e770` → `adb9bfb1`][d169d] Recheck the usable forecast lifetime under intermittent reception.

#### 170. A quiet digipeater · changes

- [`437b39c1` → `448084c6`][d170a] Introduce optional probes and simulated returns through both receive paths.
- [`448084c6` → `f921d718`][d170b] Account for evidence age and previously verified predictions.
- [`74d9e770` → `adb9bfb1`][d169d] Use observed quiet passes, suppress busy slots and measure forecast benefit across a second week.

#### 171. Keeping the Tunnel clock current · changes

- [`437b39c1` → `448084c6`][d170a] Schedule terrestrial time reception around satellite work.
- [`f921d718` → `74d9e770`][d169c] Release the receiver after a complete correction and move on to the next reference.
- [`74422ce4` → `d0428632`][d171c] Unify radio controls and remove the independent VLF override.

#### 172. A pass both stations can use · changes

- [`adb9bfb1` → `74422ce4`][d172a] Account for the two sites and low-elevation obstructions when choosing a pass.
- [`74422ce4` → `d0428632`][d171c] Finish separate station editing, map placement and location updates.

#### 173. Choosing a radio for Satellite Tunnel · changes

- [`adb9bfb1` → `74422ce4`][d172a] Connect the common controls, validate callsigns and make local echo optional.
- [`74422ce4` → `d0428632`][d171c] Finish startup defaults and carry radio and audio settings into the manual path.

#### 174. Keeping a failure test running · changes

- [`adb9bfb1` → `74422ce4`][d172a] Count failures and stop the first version of the test on a miss.
- [`74422ce4` → `d0428632`][d171c] Keep going across failed rounds until Stop and preserve the accumulated results.

[diff167]: https://github.com/mirage335-colossus/pumpModem/compare/1d8d3063456f6745c13bf06836c9094945e1549c...d55b1871f310cf4155351d9fb680b01d4a61a716
[diff168]: https://github.com/mirage335-colossus/pumpModem/compare/d55b1871f310cf4155351d9fb680b01d4a61a716...ec5088e8952092a2ef49f91467ff2094f43243e0
[diff169]: https://github.com/mirage335-colossus/pumpModem/compare/ec5088e8952092a2ef49f91467ff2094f43243e0...adb9bfb1bb63840ddcd5163937124996dda5801e
[diff170]: https://github.com/mirage335-colossus/pumpModem/compare/437b39c12d9447000a442e8ffc896066d3f3c41b...adb9bfb1bb63840ddcd5163937124996dda5801e
[diff171]: https://github.com/mirage335-colossus/pumpModem/compare/437b39c12d9447000a442e8ffc896066d3f3c41b...d0428632244a5b63f628f98040518435778b548c
[diff172]: https://github.com/mirage335-colossus/pumpModem/compare/adb9bfb1bb63840ddcd5163937124996dda5801e...d0428632244a5b63f628f98040518435778b548c
[d167a]: https://github.com/mirage335-colossus/pumpModem/compare/1d8d3063456f6745c13bf06836c9094945e1549c...f5f9b0893a762c0cb33de5e8c974ce6af9dc81ff
[d167b]: https://github.com/mirage335-colossus/pumpModem/compare/f5f9b0893a762c0cb33de5e8c974ce6af9dc81ff...d55b1871f310cf4155351d9fb680b01d4a61a716
[d169a]: https://github.com/mirage335-colossus/pumpModem/compare/ec5088e8952092a2ef49f91467ff2094f43243e0...437b39c12d9447000a442e8ffc896066d3f3c41b
[d169b]: https://github.com/mirage335-colossus/pumpModem/compare/437b39c12d9447000a442e8ffc896066d3f3c41b...f921d718fc56eccfe85454903313e23ce119aad3
[d169c]: https://github.com/mirage335-colossus/pumpModem/compare/f921d718fc56eccfe85454903313e23ce119aad3...74d9e770d8227c22e7f43a746972d445760b939c
[d169d]: https://github.com/mirage335-colossus/pumpModem/compare/74d9e770d8227c22e7f43a746972d445760b939c...adb9bfb1bb63840ddcd5163937124996dda5801e
[d170a]: https://github.com/mirage335-colossus/pumpModem/compare/437b39c12d9447000a442e8ffc896066d3f3c41b...448084c62db955b4260636b283fa4b665b69eff4
[d170b]: https://github.com/mirage335-colossus/pumpModem/compare/448084c62db955b4260636b283fa4b665b69eff4...f921d718fc56eccfe85454903313e23ce119aad3
[d171c]: https://github.com/mirage335-colossus/pumpModem/compare/74422ce4b5b9578f9dbe1052d3094f25879f09c6...d0428632244a5b63f628f98040518435778b548c
[d172a]: https://github.com/mirage335-colossus/pumpModem/compare/adb9bfb1bb63840ddcd5163937124996dda5801e...74422ce4b5b9578f9dbe1052d3094f25879f09c6
