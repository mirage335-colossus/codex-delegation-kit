# pumpModem benchmark · Virtual radio recordings and propagation

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 298. Preserving radio recordings exactly

> For the Virtual transceiver recordings file, some compression may be
> appropriate if useful.
>
> How much lossless compression, and how much fidelity retained from lossy
> compression, can be usefully expected?
>
> Exact FLAC seems very appropriate. Less than exact could be catastrophic
> to realistic expectations from the simulation, especially for
> unanticipated edge cases.
>
> Seems there is no reason to use or support higher than FLAC 3 for this
> purpose. Receivers already run near computational threshold in some
> situations.

## 299. Calibrating the virtual radio signal and background

> For the Virtual transceiver...
>
> For the simulated path loss between instances, instances listening as
> receivers might attenuate transmitting instances to the equivalent of
> being within 2dB of insufficient receiver sensitivity between the receiver
> path loss and margins requested by the user, autoconfiguration, etc.
>
> The default added flat noise should be -60dB, to avoid causing this auto
> sensitivity to fail.

## 300. When a pass fades in and out

> Regarding the Virtual transceiver...
>
> For satellite, it may be necessary to simulate the amount of bounce from
> usable to unusable attenuation during the pass. In addition to
> on-satellite fading, geometric fading should be simulated.
>
> A worst case amount of bounce during the pass should be simulated, while
> being on average above the failure point in terms of receiver sensitivity,
> causing additional interruptions, but which are modeled in the analog
> sense as effects on received downlink transmissions, uplink transmissions
> to the satellite, etc.
>
> Fading, frequency translation errors, etc, should be modeled for each
> satellite based on what is known and has been observed for that satellite
> and how it is used by the software.

## 301. Changing spread on a virtual radio

> If not tuned to a satellite, virtual transceivers should have a spread
> declaration on the transceiver control row, with all the shared spread
> declarations used by Fast Modem, etc. This is hidden if tuned to a
> satellite, specifically to preserve enough screen real estate for the
> satellite tuning bar.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 298 | [`684ad72a` → `200e46d5`][diff298] | Run `ctest -R '^virtual_archive$'`, `ctest -R '^virtual_flac$'` and `ctest -R '^virtual_replay$'`. Compare PCM samples exactly, including a seek across a block boundary. Compare encoded size and replay cost on the included recordings with the measurements linked in `docs/virtual-transceiver.md`. Separate codec timing from full receiver throughput. |
| 299 | [`40a5c22b` → `200e46d5`][d298b] | Run `ctest -R '^virtual_scene$'` and `ctest -R '^virtual_operating$'`. Check the default noise and signal at a known C/N0. Change the receiver margin during a transmission and again before the next one. Check when gain changes and whether added noise depends on the transmitter. |
| 300 | [`684ad72a` → `200e46d5`][diff298] | Run `ctest -R '^virtual_satellite$'` and `ctest -R '^virtual_scene$'`. Follow the two-site RS-44 pass. Check gain over time, inversion, frequency offset and delay. Change the selected spacecraft at one end. Keep the modeled nulls distinct from the measured pass. |
| 301 | [`200e46d5` → `38b0195b`][diff301] | Run `ctest -R '^virtual_gui$'` and `ctest -R '^virtual_scene$'`. Compare each spread with the Fast Modem menu. Check an impulse at None and with spread enabled, including delayed energy. Tune to a satellite and return to the terrestrial link. Check the control and its previous selection. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 298. Preserving radio recordings exactly · changes

- [`684ad72a` → `40a5c22b`][d298a] Compare lossless storage, lossy decoding, and replay cost against the available radio recordings.
- [`40a5c22b` → `200e46d5`][d298b] Implement indexed, bit-exact recording storage and playback with a bounded encoding choice.

#### 300. When a pass fades in and out · changes

- [`684ad72a` → `40a5c22b`][d298a] Compare field observations with an adverse pass, including changes in local obstruction.
- [`40a5c22b` → `200e46d5`][d298b] Apply the two paths and moving antenna pattern to a virtual satellite link.

[diff298]: https://github.com/mirage335-colossus/pumpModem/compare/684ad72a03b1b398ad5d9edd3b8b79600e3daa31...200e46d54d942b05403b744aa763bd7e14cdcab0
[d298a]: https://github.com/mirage335-colossus/pumpModem/compare/684ad72a03b1b398ad5d9edd3b8b79600e3daa31...40a5c22b860ba242999035f696bfcc2051638a63
[d298b]: https://github.com/mirage335-colossus/pumpModem/compare/40a5c22b860ba242999035f696bfcc2051638a63...200e46d54d942b05403b744aa763bd7e14cdcab0
[diff301]: https://github.com/mirage335-colossus/pumpModem/compare/200e46d54d942b05403b744aa763bd7e14cdcab0...38b0195b68b418564bbf8d7e2cd28c6fc7208e4b
