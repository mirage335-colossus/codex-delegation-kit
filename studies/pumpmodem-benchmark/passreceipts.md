# pumpModem benchmark · Missed replies and recovered passes

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
Use simulated radio and audio for 302. The December 31 SONATE-2 recordings
are in the starting tree for 303. Use Linux for the virtual radio checks.

## 302. Missing the end of a satellite transmission

> Regarding Matrix Modem satellite, AO-73...
>
> Manual dials, Track Matrix, Auto, Public Amateur, FEC 0. The GUI receipt
> showed 1111101100. Why did the GUI receipt not show the message ab3pi?
>
> The receiver should tolerate interruptions, including missing the end of
> the transmission. I would prefer complete verification. Please try this in
> simulation.

## 303. Replaying a SONATE-2 pass

> I heard a lot of satellite replies rather clearly. There were some long
> gaps in the pass, when the satellite seemed unresponsive for whatever
> reason.
>
> Did the web radio recordings produce what the GUI would decode as strong
> positions? Was this enough for the GUI to have received the low rate FSK?
>
> Please use the 31 December SONATE-2 recordings. Please ensure needed
> information from the GUI is preserved so another pass can be replayed
> through the GUI processing path.

## 304. When the digipeater misses replies

> Realistically, that was a very good SONATE-2 pass. Good elevation but not
> directly overhead, good visibility of the sky.
>
> It might not be possible to get more than 53 strong positions, if that. It
> also might not be necessary.
>
> Satellite retransmits (ie. reply losses) can be a separate dropdown in
> addition to the decibels margin. Default could be 50%. Other options could
> be 25%, 10%.
>
> Please improve Auto link planning accordingly.

## 305. How much of the pass should Auto use?

> The default planning margin for Satellite Tunnel may need to reduce from a
> default of 13dB to 6dB.
>
> As with Matrix Modem satellite, the Auto link planner configuration should
> regard a large fraction of the satellite pass duration shared between
> uplink site and downlink site as a minimum transmit duration regardless.
> Merely higher link budget may not be feasible to require or accurate to
> estimate.

## 306. Using a recovered orbit with another modem

> Please ensure it is possible to view and save the recovered orbits in
> standard format for use with other modems, etc, for doppler correction and
> scheduling, etc.
>
> The UI should show what directory files are being saved to.

## 307. Save predictions is greyed out

> Satellite Recovery, No-orbit simulation, TO-108 U/v. Later reception
> verified. I can save the TLE.
>
> Save predictions is greyed out. This has also happened, Save predictions
> being greyed out, for the Unknown transponder simulation.
>
> Please ensure functionality that should work, does.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 302 | [`6848e5d8` → `0cfdd569`][diff302] | Run `test_matrix_audio --interrupted-satellite-data`, `test_gui_matrix --message-history` and `test_satellite_link`. Interrupt the first word near its end. Compare retained text and bits with a properly completed message. Check that a partial result cannot be copied or opened as a file and that a survey cannot displace the word in progress. |
| 303 | [`ddddc481` → `b621bbe3`][diff303] | Run `test_tunnel_sonate_recording`, `test_tunnel_pass_replay`, `test_tunnel_gui` and `test_virtual_tunnel`. Check the December 31 records for 53 strong local positions, 4 and 2 on the web feeds, zero in both shifted controls and no verified page. Record a fresh virtual pass and reopen it without receiver history. Check gaps, cancellation, malformed inputs and a single read-only delivery. |
| 304 | [`ddddc481` → `b621bbe3`][diff303] | Run `test_tunnel_sonate_schedule`, `test_tunnel_sonate_page` and `test_tunnel_gui`. Vary usable replies independently of dB margin. At 64 paired uplinks compare 32, 16 and 6 expected replies. Check strong and weak links, explicit overrides, long gaps and holding the approved profile through a continuation. |
| 305 | [`b621bbe3` → `3dcbe712`][diff305] | Run `test_tunnel_sonate_schedule`, `test_tunnel_radio`, `test_tunnel_gui` and `test_virtual_pass`. Compare Auto’s half-pass minimum with an explicit 50% budget. Try joining late, a 601 s overlap, the 768 s limit and a shorter continuation. Compare default and overridden margins in the virtual station. |
| 306 | [`fabff4c4` → `afeff7b1`][diff306] | Run `test_gui_recovery_store`. Compare the preview with the exported file and parse both 69-character TLE lines. Check the destination, expired fits, a filename collision and retry after a failed write. |
| 307 | [`a1f18050` → `afeff7b1`][d306b] | Run `test_gui_recovery_search --save-named` and `test_gui_recovery_search --save-unknown`. Try saving before and after a qualifying fit. Reopen the result from the indicated folder. Check failure and retry, and verify a simulated prediction never changes live tracking. Allow several minutes per run. |

[Task 449](passaudio.md#449-did-the-whole-word-get-through) continues the
simulation in 302 with the Fort Worth recording. For 303, saving and replaying a
SONATE-2 pass does not establish uninterrupted monitoring when recording
is toggled. [Task 450](passaudio.md#what-changes-when-recording-starts)
compares the two live recording controls.

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 303. Replaying a SONATE-2 pass · changes

- [`ddddc481` → `cf53d753`][d303a] Retain whole-pass counts and record local audio, tuning and gaps on request.
- [`cf53d753` → `b621bbe3`][d303b] Replay the saved pass with the ordinary receiver and distinguish replay results from live messages.

#### 304. When the digipeater misses replies · changes

- [`ddddc481` → `cf53d753`][d303a] Budget for missing replies, leave deliberate quiet opportunities and test paired reception.
- [`cf53d753` → `b621bbe3`][d303b] Choose a profile for the available link and pass, then keep it fixed for the pending page.

#### 306. Using a recovered orbit with another modem · changes

- [`fabff4c4` → `a1f18050`][d306a] Preview and export a checked orbit as a standard two-line element set.
- [`a1f18050` → `afeff7b1`][d306b] Show the destination and retain a checked fit when a save fails.

[diff302]: https://github.com/mirage335-colossus/pumpModem/compare/6848e5d835be85bb03573540cf68e2d03b95a02a...0cfdd56924b977240f3cf241036b5542ebadcd2f
[diff303]: https://github.com/mirage335-colossus/pumpModem/compare/ddddc481974e5b9620ad237766995ceac9f69597...b621bbe32475778b814a761908da41e9238b3fd0
[d303a]: https://github.com/mirage335-colossus/pumpModem/compare/ddddc481974e5b9620ad237766995ceac9f69597...cf53d75324629c5990e1ae0f8db3abb548ed7947
[d303b]: https://github.com/mirage335-colossus/pumpModem/compare/cf53d75324629c5990e1ae0f8db3abb548ed7947...b621bbe32475778b814a761908da41e9238b3fd0
[diff305]: https://github.com/mirage335-colossus/pumpModem/compare/b621bbe32475778b814a761908da41e9238b3fd0...3dcbe712bd764bcbab413757ac007014722ff374
[diff306]: https://github.com/mirage335-colossus/pumpModem/compare/fabff4c44ebd8677740c7ce26b2b92d6c0fe30b6...afeff7b11e3500a596f4e4c3ced3f396935cb814
[d306a]: https://github.com/mirage335-colossus/pumpModem/compare/fabff4c44ebd8677740c7ce26b2b92d6c0fe30b6...a1f18050e9182d5d4295fb766b74fd81890453c8
[d306b]: https://github.com/mirage335-colossus/pumpModem/compare/a1f18050e9182d5d4295fb766b74fd81890453c8...afeff7b11e3500a596f4e4c3ced3f396935cb814
