# pumpModem benchmark · Spreading and hopping

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
These prompts are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 419. Trying different hopping bands

> Regarding Robust Modem... Please make it possible to try FHSS without
> having a radio connected. It would be useful to have some examples for the
> US and Europe. What happens to the frequencies shown and the Link Planner
> when changing bands?

## 420. A list of actual shift frequencies

> The frequencies available for hopping may not be evenly spaced. Please add
> a Developer mode option to use a list of Shift frequencies. It should be
> possible to see which ones are actually being used, including during a
> very long symbol.

## 421. What happens between hops?

> With a hop every 0.4 seconds, the radio will be changing frequency part
> way through some of these symbols. Please allow time for that. Short
> symbols should still get through too, and the receiver needs to keep up.

## 422. Noise for tuning the transmitter

> Please make Transmit noise representative of the actual transmission that
> would be sent with these settings. Try a short message and a long one,
> with Interleave and DSSS. Please also check starting and stopping part way
> through.

## 423. Allowing for a known Doppler shift

> Please add a Doppler adjustment. It may be much more convenient to enter a
> relative velocity than to recalculate the Carrier frequency. Please make
> sure the saved settings and voice presets still make sense.

## 424. A missing estimate for Interleave

> The receiver estimate seems to be unavailable for a quite ordinary spread
> signal. Please try Rate 360, Interleave 10, Crystal and GPSDO XO. Is there
> some reason this case can’t be estimated? Please improve.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 419 | [`1e016a0d` → `7ec8bf38`][diff419] | Run `test_gui_controller`, `test_gui_launch_command` and `test_gui_launch_settings`. Compare the illustrated 902 MHz, 2.4 GHz and 5.8 GHz plans, a low band and an unsupported choice. Check band edges, residence, highest RF and preference restoration. Score the illustrations only. |
| 420 | [`7ec8bf38` → `889bb4a2`][diff420] | Run `test_gui_controller`, `test_gui_launch_command`, `test_gui_launch_settings` and `test_transfer`. Try a nonuniform list, a duplicate, comments and a file import. Check failed edits, inline export, successive cycles during a single chip, and ordinary audio with the illustration enabled. |
| 421 | [`ba116b51` → `5203473f`][diff421] | Run `test_transmit_cover` and repeat with `--deferred`, `--smooth` and `--matched`. Check timing across hop edges with long and short symbols, delayed echoes, clock uncertainty and spreading. A planned wait must not end the message. Compare receiver work and payload with the uninterrupted case. |
| 422 | [`889bb4a2` → `ba116b51`][diff422] | Run `test_transmit_cover`, `test_noise_receive` and `test_live_transmit_lock`. Check geometry, spreading and temporary keys against the draft. Verify bounded prefix and tail generation, partial-chip cancellation, a second stop, timing failure and no decoded draft. |
| 423 | [`c56d0e1a` → `5230c156`][diff423] | Run `test_tuning`, `test_gui_controller`, `test_gui_launch_command` and `test_gui_launch_settings`. Compare both signs and equivalent speeds in different units, with nonzero Shift. Check the nominal carrier, voice tone, save and reload, and rejection of a jointly invalid setting. |
| 424 | [`c56d0e1a` → `5230c156`][diff423] | Run `test_receiver_probability`, `test_simulation_estimate` and `test_gui_link_planner`. Compare the conditional estimate with projected samples for changing amplitude and correlated noise. Include nearly singular inputs and a genuinely unsupported case. Keep the result distinct from measured acquisition probability. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 419. Trying different hopping bands · changes

- [`1e016a0d` → `9ee268e2`][d419a] Display the scheduled frequency changes during a simulated hop sequence.
- [`5230c156` → `7ec8bf38`][d419b] Resolve choices by band and carry the resulting channel set into planning.

[diff419]: https://github.com/mirage335-colossus/pumpModem/compare/1e016a0dffe033c36fc71afad5241d16dc8957e5...7ec8bf3854df73e5346dc77a9419da52a6c1e5f9
[d419a]: https://github.com/mirage335-colossus/pumpModem/compare/1e016a0dffe033c36fc71afad5241d16dc8957e5...9ee268e23449fbdc43c66a792fd1321b359fcbe3
[d419b]: https://github.com/mirage335-colossus/pumpModem/compare/5230c15626325d24f4ac6ade531a25fc2aa819d7...7ec8bf3854df73e5346dc77a9419da52a6c1e5f9
[diff420]: https://github.com/mirage335-colossus/pumpModem/compare/7ec8bf3854df73e5346dc77a9419da52a6c1e5f9...889bb4a2325ca9b249eb33dd19d5e56579acdf60
[diff421]: https://github.com/mirage335-colossus/pumpModem/compare/ba116b511757c8e2654e7802e439ab64ce61c252...5203473f01726f73230dbd680ef37804c78fc452
[diff422]: https://github.com/mirage335-colossus/pumpModem/compare/889bb4a2325ca9b249eb33dd19d5e56579acdf60...ba116b511757c8e2654e7802e439ab64ce61c252
[diff423]: https://github.com/mirage335-colossus/pumpModem/compare/c56d0e1a63ad4cb82112e154d9bb72566db4e5ea...5230c15626325d24f4ac6ade531a25fc2aa819d7
