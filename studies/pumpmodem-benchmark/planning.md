# pumpModem benchmark · Matrix planning and processing

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 94. Sharing work across processors

> The specification calls for rebalancing CPU and GPU assignments not only
> between the processors, but also across different strategies, to seek
> maximum completion of assignments.
>
> Is the processing assignment algorithm indeed respecting this need to
> complete assignments as fast as possible, using all available strategies
> which have been experimented with in the Matrix Modem prototype?
>
> The advantage can be merely using another processor on the system. Not all
> computers are the same, and some may have more GPU than CPU or vice versa.

## 95. Choosing a waveform as conditions change

> Waveform profile should be chosen automatically by compatibility with
> declared spread. All of the declared spreads from Fast Modem should be
> available as declared spreads for Matrix Modem.
>
> If the declared spread does not have a plausibly highly compatible FSK
> rate/spacing as an available option, then that should be rejected.
>
> It was hoped to reduce the exponential multiplying of search space with
> rate increases to make 62.5Hz drastically more feasible. To reduce the
> computational intensity of timing search, it would be reasonable to limit
> start times for Matrix Modem to every two seconds.

## 96. A weak link with a disciplined oscillator

> Increasing path loss to 190dB and beyond is apparently rejected, despite
> GPS DO. Spreads other than HF typical are rejected.
>
> Matrix Modem, 1mW TX, 190dB path loss, -174dBm/Hz noise, 3dB reserve, GPSDO
> XO, shift oscillator Baseband clock, 30MHz shift, HF midlatitude moderate,
> Auto waveform.
>
> Please ensure the receiver is not taking advantage of non-diffuse simulated
> spread, and is broadly capable of receiving under all feasible conditions.
>
> Automatic configuration should, for higher sensitivity weak-signal
> reception, as a first priority establish excellent computational ceiling
> margins (eg. DSP workspace), and as a next priority, keep
> Low-Probability-of-Intercept reasonably high as practical, and as a next
> priority, minimize transmit time/energy required.
>
> Please comprehensively improve.

## 97. Trying all HF spreads

> Please add a test suite tab to the Matrix Modem GUI. Please include an
> option to run all of these spreads at as close to 190dB path loss as is
> accepted.
>
> This is the GPSDO HF test suite. I would like to have another test suite
> with otherwise same parameters, for without GPSDO, at the highest path loss
> accepted.
>
> HF IC-7100, HF GPSDO, HF Mediocre (CB / SSB, ATS Mini V4, +/-20ppm), HF
> Free-Running Crystal. 1mW TX, -174dBm/Hz noise, 3dB reserve, 30MHz shift,
> Auto waveform. The ceiling on the worst path loss to simulate if accepted
> should be raised from 190dB to 210dB.

## 98. Why are the other tests queued?

> Starting the HF - All Spreads Test Suite... does not seem to show more than
> about 25% CPU utilization, is mostly showing CPU assignments, and yet, only
> one test seems to run at a time, the others remaining queued.
>
> CPU/GPU assignment indicator graphs, similar to the console tab, are needed
> for the test suites tab. Some of the test suites do not seem to run the
> simulations at full combined constant CPU and GPU utilization, thus at
> least several should run in parallel, until utilization is near saturation.

## 99. Leaving room for live reception

> There is a ~256MiB limit on stored message/file data, etc. The DSP
> Workspace for the Matrix Modem GUI should be a percentage of what is
> available, with that reservation made to merely avoid starving other
> processes on a user's computer system and causing swapping during normal
> real-time reception and user dry run simulations to ensure that is possible
> on their computer system.
>
> A Developer mode GUI dropdown may be appropriate.

## 100. A lunar path and an acoustic path

> For Earth Moon Earth, these are apparently reasonable expectations of
> equivalent path loss, noise figure, etc. Please add the appropriate labeled
> GUI dropdown options and boxed test suite buttons, etc.
>
> 25m transmitting dish, 3m receiving dish. TX power 1.5kW, loss 186dB, noise
> -178dBm/Hz, shift 5.8GHz, oscillator GPSDO OCXO, spread EME focused 6Hz
> 0.5ms. Please add an EME GPSDO hobbyist XO button to the test suites.
>
> Please add an acoustic test suites boxed area. 1W, loss 4.21dB, noise
> -73.5dBm/Hz, crystal, no shift. Acoustic Worst and None are 'all spreads'
> for acoustic. For acoustic, the test suites simulation sensitivity test
> ceiling is, unusually, the 96dB margin, which must be included.
>
> Buttons should be added for 'EME - All Test Suites', 'Acoustic - All Test
> Suites'.

## 101. A rejected UHF preset

> Please add a preset for UHF.
>
> 40W TX, 200dB path loss, -174dBm/Hz noise, 3dB reserve, crystal, IC-7100
> shift oscillator, HF Best, Auto waveform, 450MHz shift.
>
> Seems the IC-7100 oscillator is rejected on account of frequency error at
> 450MHz. If this is feasible at 450MHz, it should not be rejected.
>
> The UHF shift frequency 450MHz seems able to transmit more quickly at
> otherwise the same path loss, etc, as 144MHz. Please improve as
> appropriate.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 94 | [`831c11f1` → `987d4ecc`][diff94] | `test_matrix_assignment` for shared CPU and GPU work, estimated costs and late-device completion. With Vulkan enabled and a device available, explicitly build and run `test_matrix_vulkan_coherent` and verify coherent scoring, hop cases and banked energy scores against the CPU reference. |
| 95 | [`fc725095` → `79a6eec7`][diff95] | `test_matrix_simulation`, `test_matrix_wire_vectors` and `test_gui_matrix`. Check declared spread compatibility, automatic selection and rejection of an incompatible manual profile, plus decode and UTC address coverage at each automatic rate. |
| 96 | [`23956f79` → `f976cd6c`][diff96] | `test_matrix_simulation` and `test_gui_matrix`. Check seven feasible 190 dB XO plans, 191 dB OCXO and rejection below reserve. Compare Auto and manual limits. Rank by processing headroom, then tone dwell as a proxy for interception risk, then airtime and energy. Check DATA and quiet against the [diffuse replays][replay96]. Separately check UTC audio acquisition with `test_matrix_audio --wide-long`. |
| 97 | [`57065331` → `78f17ce2`][diff97] | `test_gui_matrix`. Compare each suite with the Console planner for every spread. Check the next tenth of a dB above each accepted maximum, the 210 dB ceiling, unsupported cases, ordered reports and DATA followed by scored quiet. |
| 98 | [`c58a59a5` → `0238c5e8`][diff98] | `test_gui_matrix`. Queue short and long jobs, constrain memory, then release it before the first job finishes. Check that waiting jobs start promptly, unrelated devices do not block them and activity reflects actual assignments. |
| 99 | [`d28d0de9` → `5b942939`][diff99] | `test_gui_matrix` and `test_matrix_assignment`. Check the 75% default, reduced headroom and the difference between waiting and rejection. With FLTK and a display, explicitly build the adapter test and run `test_fltk_adapter --matrix-workspace-visibility` and check the Developer mode dropdown. |
| 100 | [`befe360e` → `be250751`][diff100] | `test_gui_matrix` and `test_matrix_simulation`. Check both focused lunar suites, both acoustic spreads, the acoustic sensitivity limit and the independent aggregate buttons. Run each eligible case once with the right power, shift and noise. |
| 101 | [`8730cfbb` → `f261b556`][diff101] | `test_gui_matrix`, `test_matrix_simulation --vhf` and `test_matrix_simulation --uhf`. Check the preset and accepted 450 MHz IC-7100 plan at 200 dB, receive capture coverage and decoding under the declared error. Retain the VHF comparison. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 94. Sharing work across processors · changes

- [`831c11f1` → `8eeae53e`][d94a] Introduce measured routing options and test the assignment lanes.
- [`8eeae53e` → `a8a2b118`][d94b] Expand the strategy cost comparisons and rebalancing.
- [`a8a2b118` → `987d4ecc`][d94c] Check late GPU work, accounting and matching score results.

#### 95. Choosing a waveform as conditions change · changes

- [`fc725095` → `0e16b661`][d95a] Choose waveform geometry from the declared spread and add compatible rates.
- [`0e16b661` → `be05d467`][d95b] Keep UTC opening addresses aligned at the changed word durations.
- [`be05d467` → `79a6eec7`][d95c] Select rates automatically without losing spread or timing coverage.

#### 96. A weak link with a disciplined oscillator · changes

- [`23956f79` → `fe0fcc7e`][d96a] Extend long holds and test acquisition on the UTC grid.
- [`fe0fcc7e` → `f976cd6c`][d96b] Use the declared oscillator and spread across the weak-link plans.

#### 97. Trying all HF spreads · changes

- [`57065331` → `c58a59a5`][d97a] Run the spread declarations and check DATA and quiet.
- [`c58a59a5` → `4bd21e32`][d97b] Separate the HF radio and disciplined-clock suites.
- [`0238c5e8` → `78f17ce2`][d97c] Add the other two oscillator families and raise the displayed and tested ceiling.

#### 98. Why are the other tests queued? · changes

- [`c58a59a5` → `4bd21e32`][d97b] Run a batch with resource limits and report its activity.
- [`4bd21e32` → `0238c5e8`][d98b] Reconsider queued jobs when headroom changes during a long simulation.

#### 100. A lunar path and an acoustic path · changes

- [`befe360e` → `082f9e8b`][d100a] Add labeled EME link settings and focused suites.
- [`082f9e8b` → `1be5254e`][d100b] Make the link presets usable from the Console.
- [`9324f687` → `319525c7`][d100c] Run both acoustic spreads through the high-margin sensitivity check.
- [`319525c7` → `be250751`][d100d] Group all runs for each path independently.

#### 101. A rejected UHF preset · changes

- [`8730cfbb` → `d2a7ee21`][d101a] Add UHF link planning and tests at the selected shift frequency.
- [`d2a7ee21` → `f261b556`][d101b] Complete the UHF preset and verify plan acceptance and simulated reception at the frequency error edges.

[diff94]: https://github.com/mirage335-colossus/pumpModem/compare/831c11f1e9b81668ee3fc208b7df96a8e7f831c2...987d4ecc32cb8e013d08fa0a063bb8596d0496be
[diff95]: https://github.com/mirage335-colossus/pumpModem/compare/fc7250959395fb1f612c715226000c91ad753595...79a6eec786fbd8870ed1c5019cc70023c8abe18a
[diff96]: https://github.com/mirage335-colossus/pumpModem/compare/23956f7917682f8a6771d1c87b9310a14f3986b9...f976cd6c5e36031c9dfd6f4a1683eaa00e95f7ea
[replay96]: https://github.com/mirage335-colossus/pumpModem/blob/f976cd6c5e36031c9dfd6f4a1683eaa00e95f7ea/_appraisal/algorithms-matrixModem/detector-ui/long-link-check.md#diffuse-replay-across-spread-declarations
[diff97]: https://github.com/mirage335-colossus/pumpModem/compare/570653316510b21af2b5019a5327fa6d048f85f6...78f17ce2ea3f3daaad7916b3a548373a95a7309e
[diff98]: https://github.com/mirage335-colossus/pumpModem/compare/c58a59a5047af3e8d4454dc241fa47d58c0c8b13...0238c5e8515fe2626562fd72d0ec3b8236d742d4
[diff99]: https://github.com/mirage335-colossus/pumpModem/compare/d28d0de940d143d11a5b72d3f59716a03276d86a...5b94293923c29036e0e4ff6ce8cb527982fbcd42
[diff100]: https://github.com/mirage335-colossus/pumpModem/compare/befe360e064bfd0859721e7c3397198b65dcfbfa...be2507515c0a83052bd5865d00e150f0980145b8
[diff101]: https://github.com/mirage335-colossus/pumpModem/compare/8730cfbb35ab0ecb1ac43f96ffab5bb8adbfcbd7...f261b556fa63fb0a6feffd088eb736642e33d7a6
[d94a]: https://github.com/mirage335-colossus/pumpModem/compare/831c11f1e9b81668ee3fc208b7df96a8e7f831c2...8eeae53e1b3f77220703211ab829d0bf7b303808
[d94b]: https://github.com/mirage335-colossus/pumpModem/compare/8eeae53e1b3f77220703211ab829d0bf7b303808...a8a2b118b30e2b80c9067480a0d8d4bb40fd16ec
[d94c]: https://github.com/mirage335-colossus/pumpModem/compare/a8a2b118b30e2b80c9067480a0d8d4bb40fd16ec...987d4ecc32cb8e013d08fa0a063bb8596d0496be
[d95a]: https://github.com/mirage335-colossus/pumpModem/compare/fc7250959395fb1f612c715226000c91ad753595...0e16b661158b597ead63701379ae6c465a113fa4
[d95b]: https://github.com/mirage335-colossus/pumpModem/compare/0e16b661158b597ead63701379ae6c465a113fa4...be05d46718ce389a5af5946026d5e97a569085b8
[d95c]: https://github.com/mirage335-colossus/pumpModem/compare/be05d46718ce389a5af5946026d5e97a569085b8...79a6eec786fbd8870ed1c5019cc70023c8abe18a
[d96a]: https://github.com/mirage335-colossus/pumpModem/compare/23956f7917682f8a6771d1c87b9310a14f3986b9...fe0fcc7e2e7beb9861778b6fdad25da7baca8c2a
[d96b]: https://github.com/mirage335-colossus/pumpModem/compare/fe0fcc7e2e7beb9861778b6fdad25da7baca8c2a...f976cd6c5e36031c9dfd6f4a1683eaa00e95f7ea
[d97a]: https://github.com/mirage335-colossus/pumpModem/compare/570653316510b21af2b5019a5327fa6d048f85f6...c58a59a5047af3e8d4454dc241fa47d58c0c8b13
[d97b]: https://github.com/mirage335-colossus/pumpModem/compare/c58a59a5047af3e8d4454dc241fa47d58c0c8b13...4bd21e32357792f7cb8e776fb59ddc6b62128c26
[d97c]: https://github.com/mirage335-colossus/pumpModem/compare/0238c5e8515fe2626562fd72d0ec3b8236d742d4...78f17ce2ea3f3daaad7916b3a548373a95a7309e
[d98b]: https://github.com/mirage335-colossus/pumpModem/compare/4bd21e32357792f7cb8e776fb59ddc6b62128c26...0238c5e8515fe2626562fd72d0ec3b8236d742d4
[d100a]: https://github.com/mirage335-colossus/pumpModem/compare/befe360e064bfd0859721e7c3397198b65dcfbfa...082f9e8bed3c982d7249b53b2c120ddcb97bcd3f
[d100b]: https://github.com/mirage335-colossus/pumpModem/compare/082f9e8bed3c982d7249b53b2c120ddcb97bcd3f...1be5254e6fdc29f963e8d69360f2b76f96797cb6
[d100c]: https://github.com/mirage335-colossus/pumpModem/compare/9324f68752952331ca85ee09e51c344385d4d2b1...319525c7c9470792f17a6e8c01090671b31641be
[d100d]: https://github.com/mirage335-colossus/pumpModem/compare/319525c7c9470792f17a6e8c01090671b31641be...be2507515c0a83052bd5865d00e150f0980145b8
[d101a]: https://github.com/mirage335-colossus/pumpModem/compare/8730cfbb35ab0ecb1ac43f96ffab5bb8adbfcbd7...d2a7ee216983302412f7613a0debd3c9a7b9af8a
[d101b]: https://github.com/mirage335-colossus/pumpModem/compare/d2a7ee216983302412f7613a0debd3c9a7b9af8a...f261b556fa63fb0a6feffd088eb736642e33d7a6
