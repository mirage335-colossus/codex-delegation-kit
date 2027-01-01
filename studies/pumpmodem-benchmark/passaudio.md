# pumpModem benchmark · Satellite drive and recorded audio

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
For 449, hold back the last paragraph and recording until the second stage.
Tasks 450–452 use [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 448. Almost nothing on the Po meter

> Transmission power output looks negligible! Po meter is reading almost
> nothing!
>
> The Auto TX Power using incorrect audio drive for the IC-7100, causing
> drastically less than expected power, was a bad incident. Please
> comprehensively correct that for all satellites, for all relevant modems,
> for all purposes, broadly. The standardized Auto TX Power based on
> elevation must output at least the expected power, so as not to waste
> useful satellite passes.

## 449. Did the whole word get through?

> Regarding Matrix Modem satellite, AO-73... Manual dials, Track Matrix,
> Auto, Public Amateur, FEC 0. The GUI receipt showed 1111101100. Why did
> the GUI receipt not show the message ab3pi? I would prefer complete
> verification.
>
> The receiver should tolerate interruptions, including missing the end of
> the transmission. Please try this in simulation.
>
> Please try this with the 31 December recording from Fort Worth. How much
> of the transmission would we actually have received?

## 450. Keeping a pass for later

> Regarding Matrix Modem satellite, Public Amateur...
>
> Please allow starting and stopping a recording from the GUI, including
> part way through a pass. Reception should continue throughout.
>
> Does this work the same way in Satellite Tunnel with SONATE-2?

## 451. A jump in the recording clock

> The audio seems continuous, yet the receiver thinks there was an
> interruption. At other times there really is missing audio. Please ensure
> Matrix Modem can tell the difference, including while tuning.

## 452. When does the audio actually start?

> The Matrix Modem satellite transmission is scheduled for a particular
> time. When is the radio actually getting the audio? A few seconds spent
> getting ready may waste a considerable portion of a short pass. Please
> improve.

### Offline setup for tasks 448–452

Use native Linux with the ALSA headers `sound/asound.h` and `sound/tlv.h`
for the mixer and live fixtures. Use simulated devices. Compare commanded
power and audio levels. These checks cannot measure radiated power.

For 449, start at `6848e5d8` and continue on the agent’s own tree. At the
second stage supply only the following inputs added in
[`0cfdd569` → `ddddc481`][archive449] under `_ref/satellites/AO-73/20261231-1107/`.

- `remote/AO73FW-01.s16` and `remote/AO73FW-01.tsv`
- `pass/FW39444.orbit.tsv` and `pass/station-gui/2026-12-31-11_07-OMM.kvn`

Credit the Fort Worth receiver at `sdr2.hamencounters.com`. The recording
is signed 16-bit mono at 48 kHz, USB dial 145.947 MHz. The map gives
callback times in milliseconds, cumulative bytes and dial frequency in Hz.
Keep reports, screenshots and derived signals with the evaluator.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 448 | [`72cd7979` → `03d9b189`][diff448] | The [power choices in task 293](relayaccess.md#running-task-293) are already present. Check what reaches playback. Run `test_satellite_planning`, `test_satellite_mixer`, `test_satellite_live` (also `--fm`), `test_satellite_legacy`, `test_gui_fast_live`, `test_gui_recovery_radio` and `test_tunnel_radio`. Sweep elevation and bands. Check Auto and fixed limits, linear and FM drive, TX volume and the Legacy split lent to Fast or Matrix. Change the USB path before keying and edit the mixer during use. Reject stale playback and preserve the edit on release. |
| 449 | [`6848e5d8` → `03d9b189`][diff449] | Use both stages below. Check the message only after the receiver decides. Score recovery of the bits, the GUI receipt and the evidence for message completion separately. |
| 450 | [`72cd7979` → `03d9b189`][diff448] | Run `test_matrix_pass_recording` and `test_gui_matrix`. Check the [live toggle](#what-changes-when-recording-starts), samples, dates, tuning, loss reports and private file permissions. Change source or key and try an unwritable destination. Check that consent ends, private traffic stays unrecorded and diagnostic logs omit keys and decoded data. |
| 451 | [`72cd7979` → `03d9b189`][diff448] | Run `test_matrix_audio --capture-timing`. Compare small signed timestamp corrections with a real clock step and missing frames. Try repeated timestamps, changing the source and restarting it at the same UTC. Check continuity, the reported correction and where reception restarts. |
| 452 | [`72cd7979` → `03d9b189`][diff448] | Run `test_matrix_audio --scheduled-start` and `test_satellite_live`. Compare the approved opening with the first committed DATA and displayed delay, including a sparse TO-108 opening. Cancel during preparation, change the clock, withdraw permission and miss the window. Check for premature keying or late playback. |

### Development stages

#### 449. Did the whole word get through? · changes

- [`6848e5d8` → `0cfdd569`][d449a] Give paragraphs 1–2. Use the [task 302 checks](passreceipts.md#reference-changes) for the simulated interruption and GUI receipt. Reuse that result if already scored.
- [`72cd7979` → `03d9b189`][diff448] Give paragraph 3. Supply the four inputs above. Build the optional `test_matrix_satellite_recordings` target. Run `test_matrix_satellite_recordings --ao73-20261231` and `test_matrix_audio --ao73-moving-if`. Compare the full recording, 290 s and 180 s cuts, a 31 s clock error and modeled dial changes.

Measure both cuts from 11:11:55 UTC on 31 December 2026, starting at
sample offset 5,458,004 in the original 48 kHz recording. Cut before
conversion. The full recording closes at local pass end. At 290 s the
receiver retains DATA without completion. The shorter and mistimed
controls yield no DATA.
The separate [desktop replay][desktop449] showed text marked **Interrupted**
when the operator left the pane after DATA. Neither replay establishes a
live acknowledgement.

### What changes when recording starts?

For 450 feed simulated radio audio through **Live audio**. While listening,
turn **Record pass** on, off and on again. Follow the receiver and the
saved samples across each change. A checked box alone says nothing about
continuity.

| View | At `03d9b189` | Evidence |
|---|---|---|
| Matrix Satellite, Public Amateur | The same listener continues. Each start saves only subsequent audio in a new recording. | [Live control][matrix450] and [two recordings in one receive session][parts450] |
| Satellite Tunnel, passive SONATE-2 monitor | Changing the setting interrupts the listener and clears its state. The monitor restarts. | [Controller][toggle450] and [operator guide][tunnel450] |

Score the Matrix improvement and an accurate comparison. An uninterrupted
Tunnel monitor is also acceptable. **App-wide continuity remains open**
at `fc42d764`. [Task 303](passreceipts.md#303-replaying-a-sonate-2-pass)
covers Tunnel recording and replay. The later [RS-44 audit](passarchives.md#619-did-the-gui-keep-the-whole-recording)
checks the contents of a Matrix recording. Neither demonstrates a fix for
the restart.

[diff448]: https://github.com/mirage335-colossus/pumpModem/compare/72cd797928b8f2d87837dbe881baa528e02449ef...03d9b189ea84c0d28b020f75141dfd05ea61eee0
[diff449]: https://github.com/mirage335-colossus/pumpModem/compare/6848e5d835be85bb03573540cf68e2d03b95a02a...03d9b189ea84c0d28b020f75141dfd05ea61eee0
[d449a]: https://github.com/mirage335-colossus/pumpModem/compare/6848e5d835be85bb03573540cf68e2d03b95a02a...0cfdd56924b977240f3cf241036b5542ebadcd2f
[archive449]: https://github.com/mirage335-colossus/pumpModem/compare/0cfdd56924b977240f3cf241036b5542ebadcd2f...ddddc481974e5b9620ad237766995ceac9f69597
[desktop449]: https://github.com/mirage335-colossus/pumpModem/blob/03d9b189ea84c0d28b020f75141dfd05ea61eee0/_ref/satellites/AO-73/20261231-1107/pass/original-gui/README.md
[matrix450]: https://github.com/mirage335-colossus/pumpModem/blob/03d9b189ea84c0d28b020f75141dfd05ea61eee0/src/gui/matrix/controller.cpp#L6183-L6199
[parts450]: https://github.com/mirage335-colossus/pumpModem/blob/03d9b189ea84c0d28b020f75141dfd05ea61eee0/tests/test_matrix_pass_recording.cpp#L166-L180
[toggle450]: https://github.com/mirage335-colossus/pumpModem/blob/03d9b189ea84c0d28b020f75141dfd05ea61eee0/src/gui/tunnel/controller.cpp#L1854-L1868
[tunnel450]: https://github.com/mirage335-colossus/pumpModem/blob/03d9b189ea84c0d28b020f75141dfd05ea61eee0/docs/satellite-tunnel.md?plain=1#L157-L162
