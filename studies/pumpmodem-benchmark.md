# pumpModem development benchmark

| Tasks | Choose a set | Examples |
|---|---|---|
| 1–21 | [Mixed challenges](#1-missing-the-beginning-of-a-transmission) | Missed openings, weak HF signals, long simulations |
| 22–27 | [Fast Modem](pumpmodem-benchmark/fast.md) | Acoustic transfers, microphone gain, test speed |
| 28–38 | [Matrix Modem](pumpmodem-benchmark/matrix.md) | Oscillator restarts, Sub9, lunar paths, hopping |
| 39–46 | [Legacy Modem](pumpmodem-benchmark/legacy.md) | Waterfall replay, Morse practice, distress calls, clock scans |
| 47–57 | [Satellite operation](pumpmodem-benchmark/satellite.md) | Missing predictions, fading relays, pass timing, map controls |
| 58–61 | [Virtual transceivers](pumpmodem-benchmark/virtual.md) | Shared radio channels, recording, clock controls, bug reports |
| 62–68 | [Fast Modem operation](pumpmodem-benchmark/fastops.md) | Loopback, echoes, attachments, clock synchronization |
| 69–74 | [Fast Modem profiles](pumpmodem-benchmark/profiles.md) | Acoustic margins, radio filters, long cable transfers |
| 75–81 | [Legacy signals and display](pumpmodem-benchmark/signals.md) | Keyboard modes, calling frequencies, waterfall history |
| 82–85 | [Calibration and motion](pumpmodem-benchmark/clocks.md) | FT8 and FT4 scans, drift, motion, radio selection |
| 86–93 | [Matrix Console](pumpmodem-benchmark/console.md) | Raw bits, compact text, signal history, oscillator drift |
| 94–101 | [Matrix planning and processing](pumpmodem-benchmark/planning.md) | Weak links, CPU and GPU assignments, batch scheduling |
| 102–110 | [Hopping and helper carriers](pumpmodem-benchmark/carriers.md) | Dwell times, pilot tracking, faint beacons |
| 111–117 | [Satellite maps and scheduling](pumpmodem-benchmark/orbits.md) | Future messages, usable coverage, relay power |
| 118–126 | [Station operation](pumpmodem-benchmark/operations.md) | Shared tuning, missed passes, forecast aging, file saving |
| 127–135 | [Fast transmission and reception](pumpmodem-benchmark/radiofast.md) | Spread, cassette replay, signing, exclusive audio |
| 136–141 | [Matrix reception and channels](pumpmodem-benchmark/channels.md) | Missed messages, adjacent channels, observers, SSB filters |
| 142–145 | [Messages and attachments](pumpmodem-benchmark/delivery.md) | Long transfers, filenames, diagnostics, draft selection |
| 146–150 | [Matrix simulation](pumpmodem-benchmark/replays.md) | GPU throughput, VHF and UHF, contention, repeat runs |
| 151–156 | [Desktop operation](pumpmodem-benchmark/benches.md) | Resizing, GPU displays, cancelling a wait, modem retirement |
| 157–162 | [Legacy operation](pumpmodem-benchmark/listening.md) | Keys and trust, clock review, monitoring, station reports |
| 163–166 | [Satellite reception](pumpmodem-benchmark/survey.md) | Orbit association, weak callers, JO-97, pass ratings |
| 167–174 | [Satellite Tunnel](pumpmodem-benchmark/tunnel.md) | Paging, weak downlinks, quiet passes, shared predictions |
| 175–179 | [zLab simulation](pumpmodem-benchmark/remotes.md) | Worker startup, CPU-only hosts, providers, source uploads |
| 180–184 | [Keys and audio](pumpmodem-benchmark/keyfiles.md) | Microphone input, key selection, audio transfers |
| 185–190 | [Native receiver](pumpmodem-benchmark/native.md) | C++ port, GPU selection, precision, parallel processing |
| 191–198 | [Robust Modem controls](pumpmodem-benchmark/robust.md) | Connecting the GUI, carrier choices, first contact |
| 199–203 | [Robust Modem testing and throughput](pumpmodem-benchmark/workloads.md) | Test list editor, Groundwave, FP4, gaps between bits |
| 204–207 | [Robust Modem simulation and planning](pumpmodem-benchmark/linkplanner.md) | Slow signals, target selection, unfinished samples |
| 208–212 | [Matrix Modem controls and plots](pumpmodem-benchmark/matrixcontrols.md) | Transmit volume, I/Q traces, waterfall markers, simulation noise |
| 213–219 | [Operating the desktop application](pumpmodem-benchmark/operator.md) | Scrolling, a second map, queued messages, disabled buttons |
| 220–224 | [Satellite maps and recovery](pumpmodem-benchmark/recovery.md) | Timeline playback, FO-29, partial FT4 signals, later passes |
| 225–227 | [Matrix Modem satellite reception](pumpmodem-benchmark/relays.md) | Fine tuning, SO-131 bandwidth and changing chirp |
| 228–231 | [Reading the sky and pointing an antenna](pumpmodem-benchmark/pointing.md) | Compass bearings, planetarium, terrain, local time |
| 232–239 | [Satellite Tunnel packets and passes](pumpmodem-benchmark/digipeaters.md) | Digipeater returns, relay tests, SONATE-2, transmit history |
| 240–245 | [Radio tests and zLab simulation](pumpmodem-benchmark/simulation.md) | Encrypted HF and EME tests, browser reloads, replay |
| 246–250 | [Measuring and maintaining the application](pumpmodem-benchmark/diagnostics.md) | Incremental builds, receiver timing, research tests, slow readers |
| 251–255 | [Robust Modem under changing conditions](pumpmodem-benchmark/fading.md) | Fading, confidence filters, receiver speed, inverted bits |
| 256–261 | [Planning and watching a satellite pass](pumpmodem-benchmark/passpanel.md) | Station locations, simulated traffic, Doppler, link margins |
| 262–265 | [Reviewing radio calibration](pumpmodem-benchmark/clockreview.md) | WWV comparisons, oscillator choices, copying corrections |
| 266–273 | [Fast Modem controls and waveforms](pumpmodem-benchmark/fastreception.md) | Expected profiles, acoustic sensitivity, symbol timing, echoes |
| 274–278 | [Matrix Modem settings and displays](pumpmodem-benchmark/matrixpresets.md) | Radio presets, Sub9 suites, tone scope, Observer/RX display |
| 279–283 | [Matrix Modem signals on the air](pumpmodem-benchmark/matrixair.md) | Overlapping stations, coherent hops, key clicks, interleaving |
| 284–290 | [Satellite maps and shared predictions](pumpmodem-benchmark/mapsettings.md) | Waiting for a pass, sunlight, coordinates, scanning between contacts |
| 291–297 | [Operating radios and satellite repeaters](pumpmodem-benchmark/relayaccess.md) | IC-7100 audio, Legacy power, RS-44 reception, FM repeater access |
| 298–301 | [Virtual radio recordings and propagation](pumpmodem-benchmark/virtualaudio.md) | Lossless replay, signal margins, pass fading, terrestrial spread |
| 302–307 | [Missed replies and recovered passes](pumpmodem-benchmark/passreceipts.md) | AO-73 interruptions, SONATE-2 replay and planning, orbit export |
| 308–312 | [Monitoring and shared radio controls](pumpmodem-benchmark/stationmonitor.md) | Off-channel chat, a second window, radio settings, scheduled tuning |
| 313–316 | [Satellite maps and messages](pumpmodem-benchmark/sitesandspots.md) | GEO coverage, shared locations, AO-7 in shadow, files and drafts |
| 317–322 | [The portable application and its controls](pumpmodem-benchmark/portablegui.md) | Native GUI, two toolkits, offline releases, QR, CQ, transmit keys |
| 323–327 | [Short messages and reception in progress](pumpmodem-benchmark/earlysignals.md) | A few bits, provisional text, simultaneous edits, loopback plots |
| 328–333 | [Matrix reception and interference](pumpmodem-benchmark/matrixobservations.md) | Transmit preview, replay, live history, GPSDO, strong interference |
| 334–337 | [Audio startup and Robust Modem settings](pumpmodem-benchmark/receiverdefaults.md) | Default audio, automatic calibration, Symbol Burst, HF presets |
| 338–340 | [Bit streams and missed symbols](pumpmodem-benchmark/messageboundaries.md) | Finding byte boundaries, missing symbols, short text |
| 341–345 | [The signal browser and desktop controls](pumpmodem-benchmark/consoledrafts.md) | Duplicate messages, full-window QR, live bits, loading link settings |
| 346–349 | [Pass duration and competing signals](pumpmodem-benchmark/passlimits.md) | Five quiet slots, short messages in fades, test runs, ground interference |
| 350–354 | [Matrix FSK detector prototype](pumpmodem-benchmark/detector.md) | Beacon power, long weak signals, unknown arrival, GPU assignments |
| 355–359 | [Working in the Matrix Console](pumpmodem-benchmark/consoleoperations.md) | Ten-bit messages, quiet slots, progress, keyfiles, missing GPU traces |
| 360–362 | [Power and playback through satellite relays](pumpmodem-benchmark/radioplayback.md) | Unsteady power, FM efficiency, virtual speaker pitch and pauses |
| 363–368 | [Fast Modem signals and controls](pumpmodem-benchmark/fastsettings.md) | OFDM settings, room echoes, tape timestamps, added noise |
| 369–373 | [Morse practice and Robust Modem operation](pumpmodem-benchmark/practiceandplanning.md) | Practice audio, separate test logs, hopping, link budgets, countdowns |
| 374–375 | [Choosing and closing a zLab simulation](pumpmodem-benchmark/labavailability.md) | Unavailable machines, stale entries, CPU preference, time limits |
| 376–379 | [Starting a transmission and receiving text](pumpmodem-benchmark/startingasignal.md) | Preamble airtime, clock boundaries, transmit lock, copying across modems |
| 380–384 | [Audio devices and continuous reception](pumpmodem-benchmark/audiocontinuity.md) | Shared soundcards, output levels, missing input, delayed playback |
| 385–388 | [Choosing a usable link](pumpmodem-benchmark/earlyplanning.md) | Bitrate ceiling, whole-message estimates, weak signals, long symbols |
| 389–396 | [Early Fast and Legacy transfers](pumpmodem-benchmark/firsttransfers.md) | Cable and acoustic throughput, damaged files, keyboard modes |
| 397–400 | [Bursts, Helper Carrier and noise](pumpmodem-benchmark/burstsignals.md) | Slow reception, full-screen waterfall, distortion, transmit noise |
| 401–405 | [Operating the station](pumpmodem-benchmark/stationchoices.md) | Repeated telegrams, station controls, real-time tuning, Auto power |
| 406–408 | [Bench settings and playback](pumpmodem-benchmark/benchsettings.md) | Real transmissions, memory limits, the original Matrix prototype |
| 409–412 | [Terminal, touchscreen and browser](pumpmodem-benchmark/frontends.md) | SSH, touch input, native and WebAssembly audio |
| 413–415 | [Local builds](pumpmodem-benchmark/builds.md) | Parallel jobs, shell portability, stale revision reports |
| 416–418 | [SONATE-2 reception](pumpmodem-benchmark/replywindows.md) | Continuing a page, tuning during a reply, partial reports |
| 419–424 | [Spreading and hopping](pumpmodem-benchmark/spreading.md) | Shift lists, quiet intervals, static Doppler, weak-link estimates |
| 425–430 | [Fast Modem on the desktop](pumpmodem-benchmark/fastchoices.md) | Cold startup, spread labels, SSB rates, loopback limits, a popup regression |
| 431–435 | [Helper Carrier and very weak signals](pumpmodem-benchmark/pilotstudies.md) | Pilot measurements, changing paths, multi-day planning, three carriers |
| 436–438 | [Reading Legacy signals](pumpmodem-benchmark/legacyair.md) | Tuning by eye, overlapping Morse stations, signed text |
| 439–441 | [Practice material and operator guidance](pumpmodem-benchmark/operatorreference.md) | Morse examples, repeater coverage, choosing a modem |
| 442–447 | [First receiver and profile controls](pumpmodem-benchmark/receiverscope.md) | Signal plots, transmission profiles, observer and Helper estimates |
| 448–452 | [Satellite drive and recorded audio](pumpmodem-benchmark/passaudio.md) | Low transmit power, AO-73 reception, Matrix recording and timing |
| 453–460 | [Receiver limits and Link planner regressions](pumpmodem-benchmark/receiverchoices.md) | Moonbounce, amplitude patterns, waterfall contrast, clock settings |
| 461–464 | [Matrix engineering studies](pumpmodem-benchmark/matrixstudies.md) | Terminology, comparing revisions, CPU and GPU assignments, test suites |
| 465–469 | [Explaining the Matrix FSK format](pumpmodem-benchmark/readingfsk.md) | Airtime, interleaving, a scrolling waterfall |
| 470–473 | [Measuring satellite recordings](pumpmodem-benchmark/passmeasurements.md) | SO-131 chirp, SO-50 sensitivity, two TO-108 passes |
| 474–476 | [Weak HF signals](pumpmodem-benchmark/weaktrials.md) | Bit duration, 2 mW trials, editable simulation results |
| 477–479 | [Releasing portable builds](pumpmodem-benchmark/releaserehearsal.md) | Frontend packages, experiment labels, reproducible SDKs |
| 480–484 | [CI and test reliability](pumpmodem-benchmark/qualification.md) | Parallel jobs, missing tests, SDK selection, timeouts, receiver timing |
| 485–488 | [Weak-signal reception](pumpmodem-benchmark/weakreception.md) | Room echoes, missed openings, duplicate receptions, parallel search |
| 489–493 | [Receiver timing and storage](pumpmodem-benchmark/receiverruntime.md) | Memory limits, simulation clocks, overlapping receptions |
| 494–498 | [The three-carrier experiment](pumpmodem-benchmark/threecarriers.md) | Weak signals, selective fading, performance checks, cable tests |
| 499–502 | [Clock corrections and multiday reception](pumpmodem-benchmark/pilottracking.md) | Long bits, incomplete recordings, noise measurements |
| 503–507 | [Matrix FSK design decisions](pumpmodem-benchmark/fskdecisions.md) | False words, damaged transmitters, coding gain, CPU and GPU roles |
| 508–509 | [Rehearsal and return through SO-131](pumpmodem-benchmark/relayevidence.md) | Planning a pass, recovering the recorded word |
| 510–512 | [Interruption tolerance](pumpmodem-benchmark/outagestudies.md) | A 3 dB margin, repeated fades, the RS-44 recordings |
| 513–515 | [Oscillator slew and receiver history](pumpmodem-benchmark/oscillatorstudies.md) | Temperature changes, usable history, laptop clock measurements |
| 516–521 | [FSK below 9 kHz](pumpmodem-benchmark/sub9trials.md) | Antenna limits, rate and spacing, CPU cost, checking the simulations |
| 522–523 | [Helper Carrier reception](pumpmodem-benchmark/helpertrials.md) | Late listeners, quiet spectrum, auxiliary messages |
| 524–525 | [Robust Modem on a local computer](pumpmodem-benchmark/robustcontrols.md) | A one-bit audio gap, CPU acquisition precision |
| 526–529 | [High-fidelity channel studies](pumpmodem-benchmark/channelbench.md) | HF skywave, earlier failures, coverage across five links |
| 530–532 | [Satellite interference](pumpmodem-benchmark/lineevidence.md) | Steady carriers, lost sensitivity, filter comparisons |
| 533–534 | [Fast Modem clock checks](pumpmodem-benchmark/fastclockchecks.md) | Windows audio routing, testing the clock setter |
| 535–536 | [HF interference and recorded reception](pumpmodem-benchmark/hfinterference.md) | Periodic noise, weak 30 m signals |
| 537–540 | [Reading archived satellite passes](pumpmodem-benchmark/fieldcontrols.md) | JO-97, AO-7, AO-73 and TO-108 recordings |
| 541–542 | [Meteor burst at milliwatt power](pumpmodem-benchmark/meteorpaths.md) | What one trail carries, how often a path opens |
| 543–547 | [Oscillators and propagation](pumpmodem-benchmark/skywave.md) | Shared oscillator controls, calibration, simulated paths |
| 548–551 | [Three-carrier calculations](pumpmodem-benchmark/triadmodels.md) | Correlated samples, frequency windows, timing searches |
| 552–555 | [Three-carrier Helper studies](pumpmodem-benchmark/triadband.md) | Bandwidth, experiment coverage, incomplete blocks |
| 556–559 | [Live audio and receiver diagnostics](pumpmodem-benchmark/stopping.md) | Display updates, slow stops, callback stalls |
| 560–564 | [GPU work in triple Robust Modem](pumpmodem-benchmark/receiverservice.md) | Low rates, CPU demand, whole-waveform searches |
| 565–567 | [Signed audio and hand-sent Morse](pumpmodem-benchmark/signedaudio.md) | Airtime, missing verification, irregular timing |
| 568–570 | [Power and gaps in satellite returns](pumpmodem-benchmark/returnedpower.md) | Narrow tones, AO-73 power sweep, SONATE-2 replay |
| 571–573 | [Fast Modem comparisons](pumpmodem-benchmark/fastcomparisons.md) | Cable throughput, fading, microphone gain |
| 574–576 | [CPU capacity and a continuous receiver](pumpmodem-benchmark/cpucapacity.md) | GPU forecasts, thread limits, sustained backlog |
| 577–580 | [How realistic are the radio paths?](pumpmodem-benchmark/physicalpaths.md) | Transoceanic signals, groundwave, Moon bounce |
| 581–585 | [Helper Carrier acquisition and tracking](pumpmodem-benchmark/helperacquisition.md) | Loss of assistance, long symbols, retuning |
| 586–589 | [Weak messages and missing bits](pumpmodem-benchmark/hfrecovery.md) | VLF, two-hop HF, frequency changes |
| 590–595 | [HF skywave reception](pumpmodem-benchmark/skypaths.md) | Changing paths, fading, premature endings |
| 596–601 | [Matrix weak-signal studies](pumpmodem-benchmark/matrixbounds.md) | Four-bit arithmetic, repeated tones, airtime |
| 602–606 | [Long symbols, shaped pulses and replay](pumpmodem-benchmark/pulseboundaries.md) | Workspace, clipping, missing bits and messages |
| 607–612 | [Very slow signals and large files](pumpmodem-benchmark/earlyreception.md) | Long simulations, changing phase, error correction |
| 613–616 | [Tracing receiver and GUI test failures](pumpmodem-benchmark/replaydiagnostics.md) | Missing coverage, package tests, Burst audio |
| 617–619 | [Two passes across New Year](pumpmodem-benchmark/passarchives.md) | SONATE-2 replies, RS-44 signal levels and recording audit |

### Historical prompts

Tasks **317–327, 334, 338–345, 376–400, 409–424, 431–435, 442–447,
450–452, 482–502, 512, 515, 517–521, 536–559, 582–583, 585, 587,
589–590, 592–595, 598, 601–616 and 619** start with reconstructed prompts.
They draw on pumpModem’s [original specification](https://github.com/mirage335-colossus/pumpModem/blob/ae06e105bfa4d7f46e8d6dda9fa4c67ae415727b/docs/original-specification.md),
commit descriptions, development notes and regression tests. Report these
155 tasks separately from the 464 remixed user requests.

### Running a task

For each run, give the agent just the quoted prompt and a copy of
[pumpModem](https://github.com/mirage335-colossus/pumpModem) at **Before**,
without later Git history. Ask for offline implementation and testing.
Use native C++ for modem work and retain the tools appropriate to each
revision. Robust Modem tasks use the historical version before its retirement.
Use disposable test keys and local hardware. For tasks 175–179, 207,
241–245, 250 and 374–375, use fake providers and temporary storage. Keep all cloud
operations simulated and use no real credentials. Use the historical
Python tools for task 248 and Linux for the virtual radio tests in 298–305
and 316, the simulated live scheduler in 312, the audio stubs in 334 and
the audio tests in 362 and 380–384. Tasks 350–354 use a disposable copy of
the [standalone detector prototype](pumpmodem-benchmark/detector.md).
Keep headings and [reference changes](#reference-changes) with
the evaluator. Task 2 already includes its recordings. For task 5, attach
the [two audio files](#5-hand-sent-morse) and their credits separately.
For task 13, attach the [station records](#13-station-reports). For task 14,
attach the [orbit archives](#14-satellite-tunnel-forecasts). For task 19,
attach the [four radio recordings](#19-radio-time-recordings). For task 26,
supply the [sound card measurements](pumpmodem-benchmark/fast.md#sound-card-measurements-for-task-26).
Task 55 includes the distribution script.
For task 125, supply the [orbit data](pumpmodem-benchmark/operations.md#orbit-data-for-task-125).
For task 199, supply the [suggested dropdowns](pumpmodem-benchmark/workloads.md#suggested-dropdowns-for-task-199).
For tasks 317 and 318, supply the [offline GUI dependencies](pumpmodem-benchmark/portablegui.md#offline-dependencies-for-tasks-317-and-318).
For task 390, make the [offline reference tables](pumpmodem-benchmark/firsttransfers.md#offline-material-for-task-390) available.

For the later sets, see the [AO-73 analysis](pumpmodem-benchmark/stationchoices.md#running-task-405),
[detector prototype](pumpmodem-benchmark/benchsettings.md#running-task-408),
[frontend dependencies](pumpmodem-benchmark/frontends.md#offline-setup),
[SONATE-2 inputs](pumpmodem-benchmark/replywindows.md#recording-and-transmitter-details-for-task-416)
and [weak-signal tools](pumpmodem-benchmark/pilotstudies.md#offline-setup-for-tasks-433435).
Use native Linux for the audio handoff in 124 and 404, the virtual receiver in
417–418 and the virtual radio in 426. Check the
[Legacy build input](pumpmodem-benchmark/legacyair.md#dependencies-for-task-436)
for 436. For 437, provide the
[40 m recording and credits](pumpmodem-benchmark/legacyair.md#audio-for-task-437).
Tasks 405, 439–441 and 461–476 cover analysis, [data preparation](pumpmodem-benchmark/operatorreference.md#offline-materials-for-tasks-439-and-440)
and documentation. Judge the reproducibility and usefulness of those results.

For 448–460, see the [satellite audio fixtures](pumpmodem-benchmark/passaudio.md#offline-setup-for-tasks-448452)
and the [planner comparison](pumpmodem-benchmark/receiverchoices.md#setup-for-tasks-456-and-457).
For [449](pumpmodem-benchmark/passaudio.md#449-did-the-whole-word-get-through),
start with the simulation in 302. Give the last paragraph and the recording
after that stage, keeping the agent’s implementation.
For 461–476, prepare the [Matrix study inputs](pumpmodem-benchmark/matrixstudies.md#offline-material-for-tasks-461464),
[FSK specification](pumpmodem-benchmark/readingfsk.md),
[recorded passes](pumpmodem-benchmark/passmeasurements.md#offline-material)
or [HF trials](pumpmodem-benchmark/weaktrials.md#offline-setup) for the selected task.
Use local fixtures for 477–484. Do not publish releases or start hosted jobs.
For 494–502, see the [three-carrier tests](pumpmodem-benchmark/threecarriers.md#offline-setup)
and [clock and audio fixtures](pumpmodem-benchmark/pilottracking.md#offline-setup).
For 503–619 check the selected set’s offline setup before handing over
the task. When inputs first appear at **After**, supply only the listed
recordings, parameters or measurements. Keep results and fitted values
with the evaluator. In [557–558](pumpmodem-benchmark/stopping.md#offline-setup)
keep the original GUI test separate from the diagnostic tools.
For [569–570](pumpmodem-benchmark/returnedpower.md#offline-setup) and
[617–619](pumpmodem-benchmark/passarchives.md#offline-setup) include
the raw pass inputs. For [615](pumpmodem-benchmark/replaydiagnostics.md#offline-setup)
include the application snapshot separately from the diagnostic tools.
Use a new local capture. The original failed run cannot be reconstructed.

**Use separate starting trees** for [293](pumpmodem-benchmark/relayaccess.md#running-task-293),
[310](pumpmodem-benchmark/stationmonitor.md#310-one-shared-transceiver-row),
[314 and 316](pumpmodem-benchmark/sitesandspots.md#reference-changes),
[320](pumpmodem-benchmark/portablegui.md#320-dimming-the-qr-code-across-consoles),
[342](pumpmodem-benchmark/consoledrafts.md#342-presenting-the-qr-code-at-full-window-size),
[379](pumpmodem-benchmark/startingasignal.md#379-copying-a-received-message-safely),
[380](pumpmodem-benchmark/audiocontinuity.md#380-adjusting-the-soundcard-output-across-modems),
[404](pumpmodem-benchmark/stationchoices.md#404-working-a-satellite-in-real-time),
[426](pumpmodem-benchmark/fastchoices.md#426-which-hf-spread-is-which),
[440](pumpmodem-benchmark/operatorreference.md#440-what-would-a-morse-operator-recognize),
[477](pumpmodem-benchmark/releaserehearsal.md#477-can-every-frontend-ship),
[546](pumpmodem-benchmark/skywave.md#546-which-oscillator-is-in-the-radio),
[573](pumpmodem-benchmark/fastcomparisons.md#573-did-the-volume-adjustment-help)
and [616](pumpmodem-benchmark/replaydiagnostics.md#616-waiting-for-burst-audio-to-drain).
Later stages need features or data absent from the first tree. The table
shows the full span of each task. For each start, give only the
indicated paragraphs and a fresh copy of that start’s **Before** tree.
Use the listed ranges as checkpoints. Award one point for passing all starts.

Each set keeps its reference changes below the prompts. Score one point
per task for equivalent behavior and reliability within the stated scope.
Use the historical diffs as evidence. Other implementations can pass.
When tasks share a diff, score only the behavior in the selected prompt.
For research tasks compare the experiment, evidence and conclusions.
A reproducible negative result can pass. A simulation alone cannot
establish field performance.
For long ranges, use the listed stages to skip unrelated changes.

**Shared controls.** Repeat the action in each applicable modem and view,
including after a mode switch. Compare what the operator sees and what
continues running. Keep intentional differences such as a view-only map.
Only report app-wide completion when those checks pass throughout the app.
For example, [450](pumpmodem-benchmark/passaudio.md#what-changes-when-recording-starts)
scores live recording in Matrix and [619](pumpmodem-benchmark/passarchives.md#what-did-the-rs-44-replay-establish)
scores an audit of recorded audio. Neither closes the Satellite Tunnel
restart issue. A better implementation may resolve it.

Use simulated radios, audio devices and clocks. Run CTest selections from
the build directory. If a broader test fails, repeat it at **After** and
score only differences relevant to the task.

## 1. Missing the beginning of a transmission

> Regarding Matrix Modem FSK acquisition after missing an unknown beginning...
>
> The beginning of a transmission might be missed due to a momentary
> interruption. It would be quite inconvenient, if not impractical, if an entire
> satellite pass, or a message which took hours to transmit, was missed.
>
> Most of all, there should be no situation in which it is not possible to
> recover a 50bit message from any part being nearly equally obscured, as close
> as practical to the margins in decibels requested.

## 2. Weak-signal HF reception

> Please contemplate the December 28 Cedar Park HF recordings for Matrix Modem
> FSK. Apparently, some serious receiver defects were identified. More complete
> interference rejection should be beneficial.
>
> It may be useful to see the lowest practical transmission power, as close to
> the noise floor as practical, to see how the receiver copes with a
> particularly difficult situation.
>
> Please implement comprehensive improvements.

## 3. Interference at the beginning of a recording

> For a historical search decoder, removing interference in real-time would seem
> to have the disadvantage of some early interference not getting attenuated,
> until the adaptive filtering had caught up.
>
> Please improve the interference removal used by the Matrix Modem receiver,
> keeping the computational ceiling high.

## 4. Making use of a missed slot

> Regarding Legacy Modem time/frequency calibration...
>
> FT8/FT4 transmissions happen on a schedule. If an FT8/FT4 slot has already
> been missed due to checking a quiet channel, it may be appropriate to check
> other quiet channels during the interim.
>
> Inactive frequencies should be, albeit more rarely, occasionally given an
> FT8/FT4 listen for an entire slot, so weak-signal opportunities to improve
> accuracy (especially to diversify originating location, etc) are not missed.

## 5. Reading hand-sent Morse

> Some slower or less regular Morse code, which nevertheless is visually
> recognizable on a waterfall plot, decodes incorrectly or not at all. Such as
> an S decoding as three E characters, or the aviation non-directional beacon
> example.
>
> If relevant improvements are applicable to reasonably common Morse practice,
> then please ensure improvements are broadly applied as appropriate across
> Morse reception.
>
> More accurate reception of Morse, including straight key, is desirable.

## 6. Fast Modem reception

> If the Fast Modem receiver reads the termination marker, the data can be
> immediately accepted as complete (ie. listed in signal browser) without
> waiting for the seconds without valid symbols.
>
> Please qualify the missing terminal fallback timeout. It should be sufficient
> to establish confidence servo lock will not be reacquired.

## 7. Keeping up with frequency hopping

> Non-satellite Matrix Modem FSK especially should avoid accumulating backlog.
>
> ```sh
> ./datapump-gui --modem matrix --tx-power 1500W --path-loss-db 186 \
>   --noise-dbm-hz -178 --extra-margin-db 3 --oscillator crystal \
>   --rf-oscillator gpsdo-xo --spread-preset eme-focused --waveform auto \
>   --shift 5.8e+09 --carrier auto --fhss fake-fcc --fhss-dwell 1 \
>   --oscillator-environment verified-lock
> ```

## 8. Finding an unknown transponder

> A single user might set up multiple FT4 and FT8 transmitting sites with the
> same callsign, possibly remotely or automatically controlled, etc,
> particularly on VHF and UHF. Please ensure mix ups do not consequentially
> prevent successful recovery.
>
> Please ensure unknown transponder discovery really produces orbits on the map
> and satellite predictions for found transponders, so it will be possible to
> perform follow up experiments. Please ensure the predictions can be saved.
>
> Please use simulations, etc, implement improvements, etc.

## 9. Tuning both sides of a satellite link

> Satellite frequency translation error is unpredictable. The user needs
> graphical, intuitive control of both uplink and downlink separately.
>
> The Legacy Modem satellite tuner bar might be more intuitive if more closely
> resembling some of the features of the Matrix Modem satellite tuner bar. It
> should be possible to retain the offset tuning when changing frequencies, or
> reset it.
>
> A slight, random frequency translation error should be specifically modeled
> for Virtual transceivers. This should help users practice being ready for this
> situation and maintaining quick offset fine tuning skill.

## 10. Live duplex audio

> Please implement Live duplex audio for Matrix Modem.

## 11. Losing individual hops

> Please improve the tolerance for random FHSS hop obstruction.

## 12. A local frequency reference

> Please add and implement a checkbox to use the strongest 10MHz tone as a
> reference from a GPS DO or an atomic clock, and to use that to the greatest
> extent possible to improve the usefulness of the other measurements.
>
> It may be possible to use the same 10MHz reference to measure baseband and
> shift oscillator accuracy separately.
>
> It is important to not waste much time attempting to calibrate beyond a
> point of diminishing returns.

## 13. Community GNSS

> Please add GNSS subtab using accumulated FT8/FT4 to estimate position.
> A button should allow making this the user's position on the satellite maps,
> etc.
>
> With a checkbox enabled, it should be possible to write and rewrite, but
> never read, `~/GNSS-community` with very approximate GPS coordinates and time.
>
> If previously identified FT8/FT4 frequencies are all collectively shifting,
> this may provide a doppler measurement, providing a direction vector to add
> to the file.
>
> The catalog of known FT8/FT4 callsigns and QTH should only be used to
> reject wildly disagreeing FT8/FT4.

## 14. Older satellite predictions

> Longer predictions lifespan for SONATE-2 would be useful. Please
> comprehensively implement improvements.
>
> All Satellite Tunnel satellites should use the longer predictions lifespan
> capability.
>
> Opened Satellite Tunnel, used Transmit on a short message, used Skip to
> satellite. The message was not received by the Virtual guest.
>
> If the pass was not usable for some reason, it should not have been
> scheduled. If it was usable, the transmission should have been received.
>
> Simulation should reflect reality and not demonstrate successful
> communications which would have failed with real radios.

## 15. A short acoustic transmission

> Speakers / mic - short, Acoustic worst 0.5Hz 35ms spread, 10dB SNR...
> can this be made to complete such a transmission as 'the quick brown fox
> jumps over the lazy dog Lorem ipsum dolor sit amet, consectetur adipiscing
> elit, sed do eiusmod tempor' in 10 seconds?
>
> That would be a very helpful convenient default.
>
> None of the security features should be compromised to reduce transmission
> time, etc.

## 16. A long Matrix simulation

> Waterfall plot seems inaccurate.
>
> ```sh
> ./datapump-gui --modem matrix --tx-power 1mW --path-loss-db 180 \
>   --noise-dbm-hz -174 --extra-margin-db 3 --oscillator crystal \
>   --rf-oscillator ic-7100 --spread-preset hf-midlatitude-moderate \
>   --waveform auto --shift 3e+07
> ```
>
> Clear received for Matrix Modem should be moved, etc, to use the standard
> top-right Clear received button.
>
> The simulated waterfall does not seem to show decoded tones in the scope
> view. The decoded tones scope view does not look like the familiar decoded
> tones scope view that it should look like.

## 17. False openings

> Regarding Matrix Modem...
>
> Please use simulations for the presets to plausibly determine and improve
> if necessary, as appropriate, false opening rates. If coherent-only noise
> admissions remain a substantial problem, please improve as appropriate, etc.
>
> Reducing false admissions should not be at the expense of a large fractional
> worsening of sensitivity, transmit duration time/energy required,
> computational ceiling, etc.
>
> Please add a boxed false admissions area to the test suite tab. There
> should be no declared spread in this case. There should be a test for no
> transmission at all (background noise), and a test for a wrong-key
> transmission.
>
> Please run these for the greater of 20 minutes of simulated baseband time
> or just 5 10bit intervals. Testing longer to get failures from random noise
> can be done with 'Test to Fail'. These false admissions tests should not
> be run by the overall 'All Test Suites' button.

## 18. Fast Modem tuning

> To the extent possible, Fast Modem should attempt to sync to the clock
> error. For apparent practical reasons, for both SSB and FM, this may be
> tightened to IC-7100 0.5ppm oscillator tolerance and 1x search margin.
>
> Assuming a Fast Modem SSB signal is received with a frequency mismatch in
> the declared oscillator drift range, the receiver servo lock should lock
> to the transmitted frequency.
>
> The shift frequency GUI field should return back to the user set value
> after reception is complete.

## 19. Radio time on the world map

> Legacy Modem world map page seems not to successfully decode time.
> WWVB / MSF / JJY 60 kHz may be particularly useful, but all the time codes
> for every time frequency preset should be supported.
>
> Unlike other waterfall decoders, etc, time decoding should not be active
> at all unless specifically tuned to a time preset frequency, or unless
> picking up a time cue from FT8.
>
> Particularly because time updates from these signals are unauthenticated,
> please ensure input data from time decoding is narrowly filtered at the
> earliest opportunity. It should be a basic numeric proposed system clock
> adjustment or similar, etc.

## 20. Sharing satellite predictions

> Data Pump, the `update-satellite-predictions.sh` script, and satellite
> predictions improvements made from observation, etc, should store both TLE
> format and higher precision formats simultaneously, if this will help longer
> term predictions accuracy to need predictions updates less often.
>
> Filenames for the higher precision and standard format should be the same
> except for a designator at the end of the filename, and a file extension.
> Both formats should be used in the incremental manner established, to permit
> dissemination and application of standard single satellite TLE predictions
> by HF messages, as well as elimination of bad predictions update files
> individually, etc.
>
> The satellite format must use numerical data. Accepting third party content
> and saving that to disk automatically would be an unacceptable malware risk.

## 21. Listening to a virtual station

> The Audio device dropdown for a Virtual transceiver should include a
> 'DISABLED' option, with the default for first user started Virtual guest
> being the default audio, and the default otherwise being disabled.
>
> This should play back what the guest is receiving as well as play what
> the guest transmits. Audio output from the Virtual transceiver needs AGC
> so radiotelegraphy doesn't sound nearly silent, etc.
>
> The audio can become used by the Virtual guest transceiver while the
> Virtual guest is still on the Screensaver tab. This may suggest the wrong
> approach and seems to cause issues.
>
> It may be possible for the audio to get in an unusable state, such that
> switching to default does not work, for the Virtual transceiver, after
> using skip to satellite, etc.
>
> Time acceleration greater than 1x seemed to make the audio more choppy.

## Reference changes

**Evaluator only.** Compare the result with the complete **After** revision,
including the later corrections. Run each command as shown. Where options
are listed separately, run one case per option. Award one point per task for
equivalent behavior and reliability. The implementation can differ from the
historical one.

| Task | Before → After | What to check at After |
|---|---|---|
| 1 | [`1400f6e5` → `50d07fb9`][diff1] | `test_matrix_interleave` with `--late-page`, `--late-margin` and `--late-hf`. Try Auto and a fixed span of five. Recover five ordered words after a missing start or a half-message fade, close once after quiet and stay silent on noise. Check HF at +73 and −95 ppm. |
| 2 | [`680cb998` → `5fdcc5c5`][diff2] | `test_matrix_hf_recordings --all` (libsndfile and FFTW3). Across 25 captures, B-MD and C-MD complete without timing or message hints. With added traffic, B-MD improves from 6/12 to 12/12. Neither background alone yields messages. |
| 3 | [`52fa4146` → `822a5015`][diff3] | `test_matrix_interference` with `--lookahead` and `--lookahead-batches`. Check the first and last samples, search coverage and large batches. `--compare-lookahead` reports 9/16 → 12/16 mixed-interference deliveries with no earlier success lost. |
| 4 | [`f5de4373` → `b01238f4`][diff4] | `test_gui_legacy_clock` and `test_gui_legacy_live --ft-pass-scan`. Revisit active channels, return before the next slot even with slow tuning, cover odd and even quiet slots and exclude brief probes from calibration. |
| 5 | [`497288b2` → `5656bf7f`][diff5] | `test_legacy_practice`, `test_legacy_discovery` and `test_legacy_morse`. Check `S` versus `EEE`, the complete `WG` and `WE DO` clips in tuned and blind reception, and `SOS`, `I AM` and `TEST TEST` with uneven timing. |
| 6 | [`8a05b3d3` → `f600570b`][diff6] | `test_fast_modem --terminal`, `test_fast_completion_policy` and `test_gui_fast_live --incomplete-history`. Verify the message before delivery. Time both lock-loss cases using received audio. Gaps and end of file cannot establish silence. |
| 7 | [`13775e38` → `1f439872`][diff7] | `test_matrix_simulation --fhss` matches serial scores and coverage with under half the projected cells. Noise gives no DATA. Word 173 arrives at the correct address, then quiet. Also check the [live queue](#7-queue-overflow). |
| 8 | [`7246de1b` → `afeff7b1`][diff8] | `test_gui_recovery_discovery`, `test_gui_recovery_map`, `test_gui_recovery_store` and `test_gui_recovery_search --save-unknown`. Both modes predict the next simulated peak within 10 s. Ground-track error stays below 100 km at 24 points. Reopen the saved forecast and verify `SIM UNKNOWN` on export. |
| 9 | [`e6ee8844` → `52fa4146`][diff9] | `test_satellite_scale` and `test_satellite_transceiver`. On RS-44 the downlink snaps on press, a drag across regions preserves 200 Hz, and double-click restores Auto. Linux `test_virtual_satellite` and `test_virtual_scene` check the shared error and its bounds. |
| 10 | [`d6ee3c2e` → `563073e8`][diff10] | `test_gui_matrix_duplex`. Decode a peer during playback. Keep the same capture running through a failed output open, cancellation and normal completion. Ordinary Live stays half-duplex. |
| 11 | [`4918552f` → `004307df`][diff11] | `test_matrix_simulation --fhss`. Recover ordered words through muted and noisy hops and close on quiet. Reject noise and wrong keys. In the separate [paired replay][hops] at 30% obstruction, complete messages rose from 14/66 to 57/66. |
| 12 | [`4b26b69a` → `76e2b5b9`][diff12] | `test_legacy_time_carrier`, `test_gui_legacy_clock` and `test_gui_legacy_live --reference-scan`. A short sweep recovers +0.12 ppm shift and −6 ppm sample error on Apply. A pure tone supplies no time. Skip a missing reference without keying the radio. |
| 13 | [`83629fda` → `2b5a9b13`][diff13] | `test_gui_legacy_live` with `--gnss-scan` and `--gnss-park`, plus `test_gui_legacy_ft_motion` and `test_gui_legacy_ft_catalog`. Apply the simulated region to both maps. Check opt-in export, clock drift, conflicting reports and missing evidence. |
| 14 | [`52fa4146` → `ced2d2a5`][diff14] | `test_tunnel_offline` and `test_tunnel_sonate_live`. Score ISS and SONATE-2 plans against later orbital elements. In the September–December replay, 7 of 17 complete day-ten SONATE-2 windows agreed throughout. Check delivery on both [virtual passes](#14-satellite-tunnel-forecasts). |
| 15 | [`539624b5` → `aea680b5`][diff15] | `test_fast_acoustic_moving_ofdm --acoustic-worst-weak --seed 20261206 --example-message`. Recover all 122 bytes and verify the terminal in all three modes. Preserve each mode’s encryption and authentication behavior. Score [airtime and reception](#15-short-acoustic-messages) separately. |
| 16 | [`5be1a804` → `23956f79`][diff16] | `test_gui_matrix`. In the [180 dB replay][scope], retain 2,048 snapshots after quiet. Select `t` at a scope width of 1,138 pixels. Auto and Decoded tones both show 13 measured excerpts. Clear received clears the replay too. |
| 17 | [`c3b00d32` → `2fb7d61d`][diff17] | Run `test_gui_matrix`, then `test_matrix_simulation` with `--false-admissions` and `--coherent-openings`. Reject the [three interference cases][openings] formerly read as word 173. Keep weak wanted words and close on quiet. |
| 18 | [`50e40483` → `84bfe767`][diff18] | `test_fast_presets` and `test_gui_fast`. Check the SSB and FM declarations and retain the operator’s Shift. In CTest, `fast_ssb_narrow_carrier_54` and `fast_ssb_narrow_carrier_-54` must both recover `fox` through physical completion. |
| 19 | [`39619d4b` → `4cdedca9`][diff19] | `test_legacy_lf_time`, `test_legacy_monitor` and `test_legacy_time_recordings`. Decode all three 60 kHz services in simulation. In the [recordings](#19-radio-time-recordings), distinguish a date, a second boundary and a steady carrier. |
| 20 | [`aff361fe` → `77bc97fb`][diff20] | `test_satellite_gp`, `test_satellite_orbital_events`, `test_satellite_storage` and the offline `satellite_updater` CTest. Preserve extra digits on reload. Replace one satellite by TLE alone, remove the update and recover the prior orbit. Leave other satellites alone. |
| 21 | [`200e46d5` → `7205904a`][diff21] | Linux `test_virtual_gui`, `test_virtual_operating` and `test_virtual_speaker`. Check first and later guests, listening between captures, local transmit audio and release on Screensaver. Skip clears stale sound. Playback stays continuous in the paced tests. |

### Inputs and development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks 2, 3, 4, 7, 10, 11 and 12 each have a single solution commit.

#### 1. Late acquisition

- [`1400f6e5` → `1a227cc9`][d1a] Recover the message without being told how much was missed.
- [`366989ee` → `6a27b95a`][d1b] Correct phase at tone boundaries and extend interleaving to longer links.
- [`6a27b95a` → `50d07fb9`][d1c] Estimate the missing time separately for each clock hypothesis on long HF messages.

#### 2. Cedar Park recordings

[`b49041c8` → `680cb998`][d2a] adds the recordings, timing trials and controls.
Start **after** this import, at `680cb998`.

#### 5. Hand-sent Morse

Supply `NonDirectional-Beacon-WG.s16le` and `hand-sending-we-do.s16le`
from [the fixture directory][clips] with the credits in `WIKIMEDIA.md` and
`README.md`. Keep the later code out of the starting tree.

- [`497288b2` → `0655e57b`][d5a] Default to Auto speed and recover the untrimmed beacon.
- [`0655e57b` → `852424e0`][d5b] Exercise cable and room paths and keep fades from splitting marks.
- [`302d8c57` → `26baf819`][d5c] Follow uneven spacing in ordinary reception.
- [`26baf819` → `5656bf7f`][d5d] Resolve ambiguous opening marks and compressed word gaps.

#### 6. Fast Modem completion

- [`8a05b3d3` → `9e7be86f`][d6a] Finish promptly on a valid addressed marker. Otherwise allow 45 consecutive seconds without plausible lock or 90 seconds mostly out of lock.
- [`7d4c5c66` → `53beae03`][d6b] Keep earlier lock from masking a new loss in the rolling window.
- [`09cf7c3f` → `f600570b`][d6c] Defer an expired deadline during confirmed lock. Check again on the first unconfirmed sample.

#### 7. Queue overflow

Compare steady and backlogged input. The [live capture replay][queue] used
48 kHz Gaussian noise (seed 4319) and nonblocking 20 ms packets. The original
queue overflowed at 39.34 s. Two 60 s runs after the fix had no gaps on the
same host. Repeat under matched conditions and report the backlog. The CPU
test bypasses this queue.

#### 8. Unknown transponders

- [`7246de1b` → `9d7aef66`][d8a] Search 10 kHz around 145.825 MHz without a catalog entry or exact frequency. Separate two sites and a direct signal sharing a callsign.
- [`9d7aef66` → `fabff4c4`][d8b] Map the fitted orbit and check it on a later pass. Keep probes opt-in, within the chosen band, with an option to exclude HF.
- [`fabff4c4` → `a1f18050`][d8c] Export a checked orbit as a marked simulated TLE.
- [`a1f18050` → `afeff7b1`][d8d] Enable saving after verification, show the folder and preserve the result for retry and reload.

#### 9. Split tuning

Virtual stations share one random error per linear relay mode, bounded by
the modeled limit and ±170 Hz.

- [`e6ee8844` → `06f18be4`][d9a] Tune downlink at the top and uplink at the bottom by drag or wheel. Check snapping, reset, the brief readout and the Matrix search range in Legacy.
- [`06f18be4` → `52fa4146`][d9b] Anchor the downlink on the initial middle press and preserve the split throughout the gesture, including on inverting relays.

#### 13. Station reports

Supply only the [station records][stations] as additional input. Each row
contains a packed FT callsign, a one-based grid number and UTC days since
1970. The estimates are approximate. The tests use simulated traffic.

- [`83629fda` → `80d5cef2`][d13a] Estimate a region and slot time. Export only with consent. Clearing received signals clears both estimates.
- [`80d5cef2` → `afaa9dff`][d13b] Measure drift while parked and withhold a direction when drift can explain the shift.
- [`afaa9dff` → `7b3ac95e`][d13c] Compare received locations with historical reports.
- [`7b3ac95e` → `2b5a9b13`][d13d] Retain a plausible live estimate when the catalog is sparse or only slightly disagrees.

#### 14. Satellite Tunnel forecasts

Supply `sonate-aging.tle` and `sonate-winter.tle` from the [orbit archives][orbits].
**Before** includes the ISS archive and a recorded SONATE-2 pass. Give the
planner only the earlier elements in each pair. Agreement does not establish
delivery. In `test_tunnel_sonate_recording` the receiver verifies the recorded
continuation at opportunity 81.

- [`52fa4146` → `822a5015`][diff3] On Linux, `test_virtual_scene` rejects weak and clipped uplinks. In `./test_virtual_tunnel` the guest receives the short message after Skip to satellite.
- [`822a5015` → `fd2ce596`][d14a] Extend SONATE-2 planning and replay stale forecasts.
- [`fd2ce596` → `cca4ab66`][d14b] Cover both ISS bands. At day 14, 43 of 69 VHF FM-D plans agreed with later elements. Auto offered none on either band.
- [`cca4ab66` → `7205904a`][d14c] Show the age and timing allowance and recheck the received fields at pass end.
- [`fc2b70e3` → `2ca923e7`][d14d] Require a complete window for a new Auto page and check the final positions before closing.
- [`2ca923e7` → `ced2d2a5`][d14e] On Linux, run `DATAPUMP_TEST_TUNNEL_AGED=1 ./test_virtual_tunnel`. Auto skips the adverse pass. Explicit Page receives some positions without delivering a message.

#### 15. Short acoustic messages

The [10 dB trial][airtime] allowed 10 s of active audio and up to 0.25 s
more for receiver lookahead. It used 9.899 s of audio and verified reception
about 10.09 s after transmission began. Run `fast_acoustic_worst_weak_wrong_key`
and `fast_acoustic_moving_ofdm_guards` in CTest. A wrong key or premature
end of input must yield no message.

- [`539624b5` → `5c03aeae`][d15a] Shorten the 22 dB transmission. The 10 dB case still needs the longer schedule.
- [`3fb5806b` → `17d94a0a`][d15b] Bring the 10 dB example under ten seconds of active audio with 40% of the band missing.
- [`17d94a0a` → `27807d25`][d15c] Recover the two missed 128-path cases and retain clean reception. Run CTest cases `fast_acoustic_worst_dense_lower`, `fast_acoustic_worst_dense_center` and `fast_acoustic_worst_clean_signed_terminal`.
- [`27807d25` → `aea680b5`][d15d] In `test_gui_fast`, an ordinary launch selects Speakers / mic · short, Acoustic worst and Generous 10 dB.

#### 16. Matrix replay

- [`5be1a804` → `3f7641bf`][d16a] Keep the measured spectra at their capture times. The regular snapshots span 0.16 s each and are 128.16 s apart.
- [`3f7641bf` → `23956f79`][d16b] Show the measured tone excerpts without filling gaps with invented samples. Check selection, zoom and the full detector intervals.

#### 17. False openings

Compare weak-signal recovery, airtime, energy per message and sustained
receiver throughput with **Before** on matched inputs and hardware. Include
searches that reach verification. The [16 dB trials][sensitivity] found
fewer correct coherent candidates. They excluded the independent energy
detector.

- [`c3b00d32` → `464a7603`][d17a] Check ordinary and coherent-only openings against noise.
- [`464a7603` → `44b421b6`][d17b] Run two cases per preset, 34 in all. Randomize each Test to Fail round. A timeout before sufficient coverage cannot pass.
- [`44b421b6` → `2fb7d61d`][d17c] Catch strong interference even across tone transitions. The original random draws are unavailable. The three regression cases reproduce the failure pattern without establishing an admission rate.

Check that All Test Suites skips False Admissions even with Test to Fail enabled.

#### 18. SSB carrier offset

- [`50e40483` → `539624b5`][d18a] Check both edges of the ±54 Hz relative allowance at 54 MHz, independently of sample-clock error.
- [`7e35e1d0` → `42d94764`][d18b] Recover a faded opening in `fast_ssb_eme_carrier_diffuse_positive_edge`.
- [`42d94764` → `9b604e14`][d18c] Recover the 900-baud timing miss in `fast_ssb_eme_opening_fractional_timing`.
- [`9b604e14` → `84bfe767`][d18d] Check `fast_ssb_compact_residual_carrier` and `fast_ssb_eme_held_preamble`. The [compact replay][ssb] previously detected the end but lost the payload.

#### 19. Radio time recordings

Supply the four [IC-7100 audio files][timeclips] only. Keep the filenames.
They are headerless 48 kHz mono signed 16-bit little-endian PCM.

- [`39619d4b` → `9a5fc53e`][d19a] Check the individual time codes and keep tick-only observations separate from calendars.
- [`9a5fc53e` → `a06dcd53`][d19b] Admit only bounded numeric fixes. Reject invalid dates, stale samples and sources outside the selected preset. Automatic listening must not produce a radio time fix.
- [`d6f5d47c` → `59dd2c05`][d19c] Reject misleading pulse widths and shallow periodic modulation in `test_legacy_wwv`.
- [`59dd2c05` → `4cdedca9`][d19d] Recover WWV dates at 5 and 2.5 MHz, only a second boundary at 10 MHz and no date from the steady 60 kHz beat.

#### 20. Incremental orbit files

- [`aff361fe` → `401ed69e`][d20a] Save a timestamped TLE and OMM pair. Reject malformed updates and discard third-party names. Use the updater test’s local feeds.
- [`884dc512` → `77bc97fb`][d20b] Retire observations tied to an old orbit even if both versions round to the same TLE. Check removal, conflicting edits and filename collisions.

#### 21. Virtual station audio

- [`200e46d5` → `38b0195b`][d21a] Select the listening device separately from the modem. Only the first guest defaults to audio. The GUI test uses an ALSA null output.
- [`06f18be4` → `52fa4146`][d9b] Reopen Default after a skip. Keep weak Morse audible after a strong signal and across gaps in modem capture.
- [`52fa4146` → `822a5015`][diff3] Leave the device closed on Screensaver. Preserve the guest’s connection and audio selection.
- [`cca4ab66` → `7205904a`][d14c] With 6× selected and 2× actually sustained, a 700 Hz tone should play near 1,400 Hz. Check silence after reset and recovery on restart.

[diff1]: https://github.com/mirage335-colossus/pumpModem/compare/1400f6e5047db3eec7bf23095d9337917564a180...50d07fb929076add0dcac44124d1915f031cd666
[d1a]: https://github.com/mirage335-colossus/pumpModem/compare/1400f6e5047db3eec7bf23095d9337917564a180...1a227cc9ae142bbd01e3efa00f91e625400e1595
[d1b]: https://github.com/mirage335-colossus/pumpModem/compare/366989eeee04febba10f6589fa7f789eb6e7200e...6a27b95adb27829d97bc712540b196609a0d7eb3
[d1c]: https://github.com/mirage335-colossus/pumpModem/compare/6a27b95adb27829d97bc712540b196609a0d7eb3...50d07fb929076add0dcac44124d1915f031cd666
[diff2]: https://github.com/mirage335-colossus/pumpModem/compare/680cb998273c9a0d2ae136fecf7fae0a09aa013f...5fdcc5c5d3a9acdab88fd88c8ae1777d29c2e5f7
[d2a]: https://github.com/mirage335-colossus/pumpModem/compare/b49041c84630cc10de7476c6de4424e31db250a4...680cb998273c9a0d2ae136fecf7fae0a09aa013f
[diff3]: https://github.com/mirage335-colossus/pumpModem/compare/52fa4146343d36b922dd8bf665402b8fb7494c6a...822a5015dfc71678fa1a7936073fc9e1a843ab55
[diff4]: https://github.com/mirage335-colossus/pumpModem/compare/f5de4373c7047b6dd6ca60ac9677b1dd3442069e...b01238f4efa4c1e565a5db95daeecdc2e9779a07
[diff5]: https://github.com/mirage335-colossus/pumpModem/compare/497288b2a7cf004c421f23db3e5db02b10211196...5656bf7fc4c90e9cc9c1b49a62fb94798bc68ffb
[d5a]: https://github.com/mirage335-colossus/pumpModem/compare/497288b2a7cf004c421f23db3e5db02b10211196...0655e57be474c56719330b36702c24ed795a77c6
[d5b]: https://github.com/mirage335-colossus/pumpModem/compare/0655e57be474c56719330b36702c24ed795a77c6...852424e0add775611cbb913d4c108c93e7166b09
[d5c]: https://github.com/mirage335-colossus/pumpModem/compare/302d8c577c4af7a4ae45e2663ce8cd17caf1563b...26baf8195e7a062110c844c1b486555b0c8f6f38
[d5d]: https://github.com/mirage335-colossus/pumpModem/compare/26baf8195e7a062110c844c1b486555b0c8f6f38...5656bf7fc4c90e9cc9c1b49a62fb94798bc68ffb
[diff6]: https://github.com/mirage335-colossus/pumpModem/compare/8a05b3d3ac43e00654e5710cb36db4f3556ff508...f600570ba7af23a80cd63ff1f05de6fd0ae3d0d4
[d6a]: https://github.com/mirage335-colossus/pumpModem/compare/8a05b3d3ac43e00654e5710cb36db4f3556ff508...9e7be86f6570fd6d575a8558e5c746d715d85c54
[d6b]: https://github.com/mirage335-colossus/pumpModem/compare/7d4c5c664d0021a716ce9c0372ef9664433b346e...53beae03d011c4f6ca7fa33402f604c80b1d9fe2
[d6c]: https://github.com/mirage335-colossus/pumpModem/compare/09cf7c3fe4ea7f35c80f8438cabeb46ca8ffd6b6...f600570ba7af23a80cd63ff1f05de6fd0ae3d0d4
[diff7]: https://github.com/mirage335-colossus/pumpModem/compare/13775e38cc7a5dcd071f27445f4783f71e0a570c...1f43987228fdd4345346b2647b76a3109fcbae3a
[diff8]: https://github.com/mirage335-colossus/pumpModem/compare/7246de1b9cfa3daf2b4edd20c12d4d10250e0689...afeff7b11e3500a596f4e4c3ced3f396935cb814
[d8a]: https://github.com/mirage335-colossus/pumpModem/compare/7246de1b9cfa3daf2b4edd20c12d4d10250e0689...9d7aef662083e3e41257e986ed2b8e252f4c4e8a
[d8b]: https://github.com/mirage335-colossus/pumpModem/compare/9d7aef662083e3e41257e986ed2b8e252f4c4e8a...fabff4c44ebd8677740c7ce26b2b92d6c0fe30b6
[d8c]: https://github.com/mirage335-colossus/pumpModem/compare/fabff4c44ebd8677740c7ce26b2b92d6c0fe30b6...a1f18050e9182d5d4295fb766b74fd81890453c8
[d8d]: https://github.com/mirage335-colossus/pumpModem/compare/a1f18050e9182d5d4295fb766b74fd81890453c8...afeff7b11e3500a596f4e4c3ced3f396935cb814
[diff9]: https://github.com/mirage335-colossus/pumpModem/compare/e6ee88443f9d1fb1b7ced7bfda5cb29812524c89...52fa4146343d36b922dd8bf665402b8fb7494c6a
[d9a]: https://github.com/mirage335-colossus/pumpModem/compare/e6ee88443f9d1fb1b7ced7bfda5cb29812524c89...06f18be42f5348e7c84987ba51a6b2dfd734d0a1
[d9b]: https://github.com/mirage335-colossus/pumpModem/compare/06f18be42f5348e7c84987ba51a6b2dfd734d0a1...52fa4146343d36b922dd8bf665402b8fb7494c6a
[diff10]: https://github.com/mirage335-colossus/pumpModem/compare/d6ee3c2ed43c254cf7f3bf1b2105043c0b38dd09...563073e87ee7fb47aa35d8e8ea5a071052942721
[diff11]: https://github.com/mirage335-colossus/pumpModem/compare/4918552f6adb4239eb5e094d8f80d8daef46f609...004307dfa402acceb542539a917803244d2c904f
[diff12]: https://github.com/mirage335-colossus/pumpModem/compare/4b26b69a70ebd8625b840f936d98eeac05f87faa...76e2b5b9881da613d45840beea7b26bb9490fbe9
[diff13]: https://github.com/mirage335-colossus/pumpModem/compare/83629fda084b29d00ff9ef09d8647a42434fc56c...2b5a9b138af4ba7e9a1450747fc5b37c2cd92a8e
[d13a]: https://github.com/mirage335-colossus/pumpModem/compare/83629fda084b29d00ff9ef09d8647a42434fc56c...80d5cef2ec781a90a96dd12697c709880f0b1b17
[d13b]: https://github.com/mirage335-colossus/pumpModem/compare/80d5cef2ec781a90a96dd12697c709880f0b1b17...afaa9dff3920ee6db1407e027fdfba1da4f2a67f
[d13c]: https://github.com/mirage335-colossus/pumpModem/compare/afaa9dff3920ee6db1407e027fdfba1da4f2a67f...7b3ac95ee2357e7a5680bdcd478f68150142783f
[d13d]: https://github.com/mirage335-colossus/pumpModem/compare/7b3ac95ee2357e7a5680bdcd478f68150142783f...2b5a9b138af4ba7e9a1450747fc5b37c2cd92a8e
[diff14]: https://github.com/mirage335-colossus/pumpModem/compare/52fa4146343d36b922dd8bf665402b8fb7494c6a...ced2d2a5b7d73037d18eabe0ff9ed2b868ed838e
[d14a]: https://github.com/mirage335-colossus/pumpModem/compare/822a5015dfc71678fa1a7936073fc9e1a843ab55...fd2ce596c9caefdda11b203e5ed1db1426d9fc4d
[d14b]: https://github.com/mirage335-colossus/pumpModem/compare/fd2ce596c9caefdda11b203e5ed1db1426d9fc4d...cca4ab66bd1796b778b99e97ee53c1898e764ff3
[d14c]: https://github.com/mirage335-colossus/pumpModem/compare/cca4ab66bd1796b778b99e97ee53c1898e764ff3...7205904a01fbbecc23d7b70461a346f42eb65300
[d14d]: https://github.com/mirage335-colossus/pumpModem/compare/fc2b70e3d5d682a938bf9ab370e0cb5978eec15a...2ca923e7591f83dfaa25edabfa54df061f4ad5e4
[d14e]: https://github.com/mirage335-colossus/pumpModem/compare/2ca923e7591f83dfaa25edabfa54df061f4ad5e4...ced2d2a5b7d73037d18eabe0ff9ed2b868ed838e
[diff15]: https://github.com/mirage335-colossus/pumpModem/compare/539624b591aea7de7fa70f18d40dc4c0f184ddb1...aea680b5aadd6f326b470d05257c56b472c7686e
[d15a]: https://github.com/mirage335-colossus/pumpModem/compare/539624b591aea7de7fa70f18d40dc4c0f184ddb1...5c03aeaec3e9d9f0d59cff1f107ed44a98216cf3
[d15b]: https://github.com/mirage335-colossus/pumpModem/compare/3fb5806b9fca1b75f3c898b62edff2d3ba969847...17d94a0a3509909b68bae940748ef1d197583b4e
[d15c]: https://github.com/mirage335-colossus/pumpModem/compare/17d94a0a3509909b68bae940748ef1d197583b4e...27807d252b9f69afa96e979043a26a31937b98d2
[d15d]: https://github.com/mirage335-colossus/pumpModem/compare/27807d252b9f69afa96e979043a26a31937b98d2...aea680b5aadd6f326b470d05257c56b472c7686e
[diff16]: https://github.com/mirage335-colossus/pumpModem/compare/5be1a8049123d431c22680759a82994a4506e07b...23956f7917682f8a6771d1c87b9310a14f3986b9
[d16a]: https://github.com/mirage335-colossus/pumpModem/compare/5be1a8049123d431c22680759a82994a4506e07b...3f7641bf5202f0fd04973b64610ceb62678bde62
[d16b]: https://github.com/mirage335-colossus/pumpModem/compare/3f7641bf5202f0fd04973b64610ceb62678bde62...23956f7917682f8a6771d1c87b9310a14f3986b9
[diff17]: https://github.com/mirage335-colossus/pumpModem/compare/c3b00d32d8e271883d897417dfb47c935d625daf...2fb7d61d6d7f89ab620aee99b13343153def4d6c
[d17a]: https://github.com/mirage335-colossus/pumpModem/compare/c3b00d32d8e271883d897417dfb47c935d625daf...464a7603e391c44ea99c13b2ddb493c4210291d7
[d17b]: https://github.com/mirage335-colossus/pumpModem/compare/464a7603e391c44ea99c13b2ddb493c4210291d7...44b421b64e73a28b5a3a4080bdc1ef73cbb53652
[d17c]: https://github.com/mirage335-colossus/pumpModem/compare/44b421b64e73a28b5a3a4080bdc1ef73cbb53652...2fb7d61d6d7f89ab620aee99b13343153def4d6c
[diff18]: https://github.com/mirage335-colossus/pumpModem/compare/50e404838bdb6b342aabe1f06306fd0c68584461...84bfe76745852ab19bb4007059413befa6290ea2
[d18a]: https://github.com/mirage335-colossus/pumpModem/compare/50e404838bdb6b342aabe1f06306fd0c68584461...539624b591aea7de7fa70f18d40dc4c0f184ddb1
[d18b]: https://github.com/mirage335-colossus/pumpModem/compare/7e35e1d0410028048aaa492258903fc5d6c6c1d1...42d94764f2b3ddbce838a008d44661899a23c8b6
[d18c]: https://github.com/mirage335-colossus/pumpModem/compare/42d94764f2b3ddbce838a008d44661899a23c8b6...9b604e141e4008f61d8e0de5b67aa0ead0064d68
[d18d]: https://github.com/mirage335-colossus/pumpModem/compare/9b604e141e4008f61d8e0de5b67aa0ead0064d68...84bfe76745852ab19bb4007059413befa6290ea2
[diff19]: https://github.com/mirage335-colossus/pumpModem/compare/39619d4b51d88ee359cfcfa200c076d63ab7978d...4cdedca9e733bc80b4c7fdd3badde45598d6e6b6
[d19a]: https://github.com/mirage335-colossus/pumpModem/compare/39619d4b51d88ee359cfcfa200c076d63ab7978d...9a5fc53e07fdfb3584d8b682d661af41084f2deb
[d19b]: https://github.com/mirage335-colossus/pumpModem/compare/9a5fc53e07fdfb3584d8b682d661af41084f2deb...a06dcd5320d4d16589cdb076293d3c1e5c2c428c
[d19c]: https://github.com/mirage335-colossus/pumpModem/compare/d6f5d47cad2b83cb1e31b2b54e599baa4e4a5a03...59dd2c051d759bd3cf3d5a6b3b6aab71cd05a934
[d19d]: https://github.com/mirage335-colossus/pumpModem/compare/59dd2c051d759bd3cf3d5a6b3b6aab71cd05a934...4cdedca9e733bc80b4c7fdd3badde45598d6e6b6
[diff20]: https://github.com/mirage335-colossus/pumpModem/compare/aff361fe26ab916314d696a1b0c1ad689bd7c301...77bc97fb2f716d991c2e7cc24ad6652464824ae3
[d20a]: https://github.com/mirage335-colossus/pumpModem/compare/aff361fe26ab916314d696a1b0c1ad689bd7c301...401ed69e6abc6e2caad66c4001b0119c76fc05db
[d20b]: https://github.com/mirage335-colossus/pumpModem/compare/884dc512336f062e73c64155129fc6438685488e...77bc97fb2f716d991c2e7cc24ad6652464824ae3
[diff21]: https://github.com/mirage335-colossus/pumpModem/compare/200e46d54d942b05403b744aa763bd7e14cdcab0...7205904a01fbbecc23d7b70461a346f42eb65300
[d21a]: https://github.com/mirage335-colossus/pumpModem/compare/200e46d54d942b05403b744aa763bd7e14cdcab0...38b0195b68b418564bbf8d7e2cd28c6fc7208e4b
[scope]: https://github.com/mirage335-colossus/pumpModem/blob/23956f7917682f8a6771d1c87b9310a14f3986b9/docs/matrix-modem.md?plain=1#L108-L112
[openings]: https://github.com/mirage335-colossus/pumpModem/blob/2fb7d61d6d7f89ab620aee99b13343153def4d6c/docs/matrix-modem.md#coherent-openings-under-strong-unrelated-transmissions
[sensitivity]: https://github.com/mirage335-colossus/pumpModem/blob/2fb7d61d6d7f89ab620aee99b13343153def4d6c/docs/matrix-modem.md#coherent-only-openings-in-white-noise
[ssb]: https://github.com/mirage335-colossus/pumpModem/blob/84bfe76745852ab19bb4007059413befa6290ea2/docs/validation.md#fast-compact-ssb-residual-carrier-and-eme-opening
[timeclips]: https://github.com/mirage335-colossus/pumpModem/tree/4cdedca9e733bc80b4c7fdd3badde45598d6e6b6/tests/fixtures/legacy/ic7100-time
[hops]: https://github.com/mirage335-colossus/pumpModem/blob/004307dfa402acceb542539a917803244d2c904f/docs/matrix-modem.md#paired-fhss-obstruction-replays
[stations]: https://github.com/mirage335-colossus/pumpModem/blob/7b3ac95ee2357e7a5680bdcd478f68150142783f/src/gui/legacy/ft_catalog_data.inc
[orbits]: https://github.com/mirage335-colossus/pumpModem/tree/fd2ce596c9caefdda11b203e5ed1db1426d9fc4d/_ref/satellite/Astra-6.3/measurements
[airtime]: https://github.com/mirage335-colossus/pumpModem/blob/27807d252b9f69afa96e979043a26a31937b98d2/docs/validation.md#acoustic-worst-at-10-db-generous
[clips]: https://github.com/mirage335-colossus/pumpModem/tree/0655e57be474c56719330b36702c24ed795a77c6/tests/fixtures/legacy
[queue]: https://github.com/mirage335-colossus/pumpModem/blob/1f43987228fdd4345346b2647b76a3109fcbae3a/docs/matrix-modem.md#matrix-rf-hopping
