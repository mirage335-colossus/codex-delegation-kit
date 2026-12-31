# pumpModem benchmark · Bench settings and playback

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 406. What goes out over the air?

> Regarding Robust Modem...
>
> If Live/duplex is not checked, then doppler/delay spread and frequency
> selective amplitude modulation should not be added to the transmission, so
> the receiver will do the appropriate search, but additional adverse
> effects will not be added to a real transmission.
>
> Is that implemented as such? Please make sure these effects can actually
> be tested with Live/duplex, including FHSS.

## 407. DSP workspace on startup

> For triple Robust Modem, please change the default DSP workspace to 75%
> available RAM instead of 50%.

## 408. A mockup of the detector

> Matrix Modem UI mockup? What dropdowns would be available?
>
> The waterfall plot for Matrix Modem should show actual conclusions, with
> phase of found coherently added tones on the side, boxes on found tones.
> During transmission the operator will see what a receiver should expect.
> The full amplitude TX view should still show the noise floor.
>
> Actual transmission is in real-time and of course should not be followed
> by a replay. It is the accelerated simulation which uses the replay.

### Running task 408

Use a disposable copy of the starting tree. The agent can create a standalone
native prototype there. For evaluation, use the build directions in the
After tree at `_appraisal/algorithms-matrixModem/detector-ui/README.md`
with local FLTK and a virtual display. This task precedes the production
[Matrix console](matrixobservations.md#328-seeing-what-matrix-transmits-and-receives) and the [later experiments](detector.md).

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 406 | [`3ea0339d` → `bd2e56f4`][diff406] | Run `test_live_profiles` with `duplex_spread`, `hardware_channel` and `hardware_fhss` using fake audio. Compare outgoing samples with effects set and the channel test off, then at zero and nonzero test settings. Check the receive search, the virtual return, recovery and independence from playback block size. |
| 407 | [`e9f77aea` → `1c58507a`][diff407] | Run `test_runtime` and `test_gui_launch_command`. With fixed available memory, compare a fresh Auto budget with explicit 75%, then switch to 25% and 50% and round-trip the launch settings. Check what the native receiver gets, including after a return to Auto. |
| 408 | [`1cafffd3` → `696b3903`][diff408] | Run CTest in the prototype build and `xvfb-run -a matrix-detector-mockup --check-ui` with the executable on PATH. Compare RX, full TX and modeled TX, including the noise reference. Check replay timing at 3 s and 30 s, seek and change speed. No future decision should appear early. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 406. What goes out over the air? · changes

- [`3ea0339d` → `701c03f5`][d406a] Separate an ordinary transmission from a deliberately impaired test and exercise the virtual return.
- [`701c03f5` → `bd2e56f4`][d406b] Carry the distinction through frequency hops and playback timing.

#### 407. DSP workspace on startup · changes

- [`e9f77aea` → `3b00f5ea`][d407a] Change the runtime default during the GUI transition.
- [`3b00f5ea` → `1c58507a`][d407b] Check the connected C++ receiver and the explicit launch options.

#### 408. A mockup of the detector · changes

- [`1cafffd3` → `549ac580`][d408a] Display the experimental detector’s decisions and history.
- [`ed0628ae` → `eb5fdb9e`][d408b] Compare transmit output with modeled reception and play back a simulation.
- [`eb5fdb9e` → `696b3903`][d408c] Preserve the noise reference in the bright view and correct the replay timeline.

[diff406]: https://github.com/mirage335-colossus/pumpModem/compare/3ea0339de0d57359b1b05fc51e08c980e77c8f9a...bd2e56f4bce343b980c6af33079f468881ff509d
[d406a]: https://github.com/mirage335-colossus/pumpModem/compare/3ea0339de0d57359b1b05fc51e08c980e77c8f9a...701c03f5e2a7fd3b2bf9a126c6abf83fb28b3925
[d406b]: https://github.com/mirage335-colossus/pumpModem/compare/701c03f5e2a7fd3b2bf9a126c6abf83fb28b3925...bd2e56f4bce343b980c6af33079f468881ff509d
[diff407]: https://github.com/mirage335-colossus/pumpModem/compare/e9f77aea261b840bf50938c59ba4a0e3dbf3aa8e...1c58507a5178c7700cd15d0fcdd05a0091c6dba9
[d407a]: https://github.com/mirage335-colossus/pumpModem/compare/e9f77aea261b840bf50938c59ba4a0e3dbf3aa8e...3b00f5ea001e2fb3afc7d38225c3a3f30c406a04
[d407b]: https://github.com/mirage335-colossus/pumpModem/compare/3b00f5ea001e2fb3afc7d38225c3a3f30c406a04...1c58507a5178c7700cd15d0fcdd05a0091c6dba9
[diff408]: https://github.com/mirage335-colossus/pumpModem/compare/1cafffd3d92117689cea8fcbee7a4518646ea78e...696b39035b2f5b384d8dc453a08c631783c2cfe2
[d408a]: https://github.com/mirage335-colossus/pumpModem/compare/1cafffd3d92117689cea8fcbee7a4518646ea78e...549ac5802834671ff7dcd0748098c136921b57cd
[d408b]: https://github.com/mirage335-colossus/pumpModem/compare/ed0628aed3e4cdfcd07db8420bb14e7d7a8d10d3...eb5fdb9e6379cbafed998f9b6739e86c193c003a
[d408c]: https://github.com/mirage335-colossus/pumpModem/compare/eb5fdb9e6379cbafed998f9b6739e86c193c003a...696b39035b2f5b384d8dc453a08c631783c2cfe2
