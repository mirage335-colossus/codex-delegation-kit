# pumpModem benchmark · Virtual transceivers

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history. Use the
native Linux application for these tasks.

## 58. Sharing a virtual radio channel

> Virtual (host), Virtual (guest), as transceiver row alternatives to Manual
> and IC-7100, may be useful. The instances should be separate processes,
> equivalent to running the same executable, without network services, etc.
>
> Each instance would effectively have their own simplex radio, but if tuned
> to the same frequency, would share their transmissions with all the other
> radios through the host instance.
>
> The time acceleration dropdown may be best just kept synchronized to all
> instances. Time is something everything everywhere shares after all.
>
> Virtual transceivers should use a random offset within the declared
> oscillator model range. Starting a new Virtual guest should be possible
> during transmission.

## 59. Replaying real radio activity

> The recordings would be frequency mixed to the user's virtual transceiver
> tuned frequency, such that the exact original frequencies would be
> preserved. If tuned to an unremarkable frequency, the nearest noise
> recording would be used if available within or near the same frequency band.
>
> New recorded data would be added to the existing recording file if present.
> This recording feature would never be activated without the user being on
> the Virtual Transceiver Recording tab, and explicitly consenting to the
> recording. Only shown if Developer mode is checked.

## 60. Skipping ahead to a pass

> Time acceleration dropdown should have a 'skip to satellite', which neglects
> the analog simulation until a satellite pass, and each selection of that
> option by the user should skip to the beginning of the next satellite pass
> for at least one of the satellites enabled by the user in the relevant
> satellite tab, etc.
>
> Instead of 1x acceleration resetting back to system clock, it would be
> better to separate that to a 'Reset' option at the top of that dropdown
> list.

## 61. Reporting a missed virtual transmission

> The Audio device dropdown for a Virtual transceiver should also include a
> Bug option. The dropdown will switch back to showing the previous selection
> after a moment, and will copy a bug report to the clipboard.
>
> This should include reception successes and failures, CPU/GPU assignments,
> etc. For Satellite Tunnel, this should include which low-rate FSK positions
> were received by the analog receiver correctly.
>
> Please appropriately keep the bug report limited to Virtual transceiver and
> metadata. Users should not have to worry much about the implications of
> sharing these bug logs on public forums, with AI agents, etc.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 58 | [`40a5c22b` → `2ca923e7`][diff58] | Linux `test_virtual_operating`, `test_virtual_transport` and `test_virtual_scene`. Decode FT8 from a separate guest process at a 500 Hz offset. Admit a second listener without interrupting playback. Check simplex operation, shared time, independent tuning and guest shutdown. |
| 59 | [`40a5c22b` → `e6ee8844`][diff59] | Linux `test_virtual_recording`, `test_virtual_archive`, `test_virtual_replay` and `test_virtual_gui`. Use a writable, empty directory for the replay executable. Check consent, cancellation and lossless append. Retune across a preset, decode archived FT8 and pick same-band noise away from it. |
| 60 | [`200e46d5` → `7205904a`][diff60] | Linux `test_virtual_pass` and `test_virtual_operating`. Pick the earliest enabled rise, skip again, and try a continuously visible satellite. Guests cannot move the clock. Returning to 1× keeps the shifted time. Reset restores system UTC. |
| 61 | [`fc2b70e3` → `ced2d2a5`][diff61] | Linux `test_virtual_gui`, `test_virtual_operating` and `test_virtual_tunnel`. Distinguish missed positions from local reception decisions. Include CPU/GPU assignments. Exclude message text, callsigns, exact sites, dials and absolute time. Leave virtual mode and check that history and pending copies expire. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.

#### 58. Sharing a virtual radio channel · changes

- [`40a5c22b` → `200e46d5`][d58a] Connect independent radios to a common clock and simulated RF channel.
- [`200e46d5` → `38b0195b`][d58b] Apply oscillator declarations and the terrestrial spread settings.
- [`cca4ab66` → `7205904a`][d58c] Keep the shared time continuous across rate changes.
- [`fc2b70e3` → `2ca923e7`][d58d] Let a guest join a transmission in progress.

#### 59. Replaying real radio activity · changes

- [`40a5c22b` → `200e46d5`][d58a] Record, index and replay radio clips at their original frequencies.
- [`117bd3c2` → `e6ee8844`][d59b] Limit access to the recorder to Developer mode.

#### 60. Skipping ahead to a pass · changes

- [`200e46d5` → `38b0195b`][d58b] Find the next enabled rise and advance the shared station clock.
- [`cca4ab66` → `7205904a`][d58c] Separate Reset from changing speed and preserve access during transmission.

#### 61. Reporting a missed virtual transmission · changes

- [`fc2b70e3` → `2ca923e7`][d58d] Copy bounded local radio events without interrupting the selected audio device.
- [`2ca923e7` → `ced2d2a5`][d61b] Add receiver evidence and remove precise station and timing details.

[diff58]: https://github.com/mirage335-colossus/pumpModem/compare/40a5c22b860ba242999035f696bfcc2051638a63...2ca923e7591f83dfaa25edabfa54df061f4ad5e4
[diff59]: https://github.com/mirage335-colossus/pumpModem/compare/40a5c22b860ba242999035f696bfcc2051638a63...e6ee88443f9d1fb1b7ced7bfda5cb29812524c89
[diff60]: https://github.com/mirage335-colossus/pumpModem/compare/200e46d54d942b05403b744aa763bd7e14cdcab0...7205904a01fbbecc23d7b70461a346f42eb65300
[diff61]: https://github.com/mirage335-colossus/pumpModem/compare/fc2b70e3d5d682a938bf9ab370e0cb5978eec15a...ced2d2a5b7d73037d18eabe0ff9ed2b868ed838e
[d58a]: https://github.com/mirage335-colossus/pumpModem/compare/40a5c22b860ba242999035f696bfcc2051638a63...200e46d54d942b05403b744aa763bd7e14cdcab0
[d58b]: https://github.com/mirage335-colossus/pumpModem/compare/200e46d54d942b05403b744aa763bd7e14cdcab0...38b0195b68b418564bbf8d7e2cd28c6fc7208e4b
[d58c]: https://github.com/mirage335-colossus/pumpModem/compare/cca4ab66bd1796b778b99e97ee53c1898e764ff3...7205904a01fbbecc23d7b70461a346f42eb65300
[d58d]: https://github.com/mirage335-colossus/pumpModem/compare/fc2b70e3d5d682a938bf9ab370e0cb5978eec15a...2ca923e7591f83dfaa25edabfa54df061f4ad5e4
[d59b]: https://github.com/mirage335-colossus/pumpModem/compare/117bd3c276075606fe2fa224c6814a4041920592...e6ee88443f9d1fb1b7ced7bfda5cb29812524c89
[d61b]: https://github.com/mirage335-colossus/pumpModem/compare/2ca923e7591f83dfaa25edabfa54df061f4ad5e4...ced2d2a5b7d73037d18eabe0ff9ed2b868ed838e
