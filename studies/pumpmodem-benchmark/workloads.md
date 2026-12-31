# pumpModem benchmark · Robust Modem testing and throughput

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
For task 199, also supply the [suggested dropdowns](#suggested-dropdowns-for-task-199).
For tasks 200–201, use the Python environment listed in that revision’s
`.github/workflows/triad-abbreviated.yml`.

## 199. Editing the list of test cases

> Please create an editor, using standalone HTML/JavaScript, providing
> editable dropdowns, and able to add/remove blocks from the list, for the
> _tests-RobustModem list.
>
> End-user tools should be easily found by the end users. The usual options
> in the blocks should be dropdowns. Editing in overrides is expected to
> almost never get used. Please reconcile the items from the original list
> with the suggested dropdown values where possible.
>
> I don't need to see the block 'numbering' though, and it would help to
> rearrange the blocks, maybe by drag and drop.

## 200. Can this computer receive in real time?

> Please add to the computationally efficient Robust Modem abbreviated test
> suite, to use the same approach to testing, to test the configurations in
> `_tests-RobustModem.md`. These tests will change sometimes, as this list
> is manually edited, and the updated list should always be used.
>
> Please ensure the manually specified tests are distinguished from other
> usual abbreviated testing, performance regression testing, which is only
> looking for a degradation.
>
> Please ensure all-threads CPU throughput estimation covers complete
> receiver work. Please prominently document how to plausibly estimate from
> brief simulation, etc, the margins for CPU ceiling and DSP workspace
> capacity.
>
> CPU processing time should be reported ONLY in terms of sustained after
> preparation seconds the computer used its CPU threads at high utilization,
> for processing time per second of received baseband. By that metric, 1
> second per second would have no obvious margin, whereas 0.1 seconds per
> second would suggest a 90% margin. Please actually measure that in
> simulation.

## 201. Resolving the Groundwave Helper search

> Please resolve the Groundwave Helper search. Intuitively, this seems like
> one of the most forgiving tests.

## 202. Getting useful work onto the GPU

> Please properly implement effective use of the FP4 tensor core processing
> capability, etc, for triple Robust Modem. GPU processing should always
> prefer the fastest arithmetic precision for number crunching.
>
> The lower rate 3.6 Hz case could still involve a huge frequency and timing
> search, which could still benefit from GPU. Such choices should attempt to
> maximize processing ceiling, etc, and should not be arbitrary.
>
> Please determine how far the implementation is from full utilization of
> the very fast FP4 hardware. Maybe doing some computation on the GPU could
> avoid PCI-E bandwidth issues.

## 203. Filling transmission gaps

> Why does the simulated transmission seem to show interruptions during
> transmission on the waterfall plot?
>
> Without breaking or removing the sophisticated triple Robust Modem
> receiver search capabilities which have been developed to indeed receive
> bits under deleterious conditions (eg. ionospheric)... Please eliminate
> the gaps, retain useful state between slots, etc.
>
> Please avoid longer messages being entirely lost, a waste of transmitter
> time, due to not receiving the first bit.
>
> The transmission gap should be as short as practical, particularly due to
> AGC concerns, FHSS, etc. It would be better to have the audio gap less
> than 100ms, preferably less than 10ms.
>
> The GUI dropdown should select the near seamless gap fill option, and not
> have an ambiguous 'default' option. The original FHSS and Helper behavior
> should be preserved, including the ramps.

## Suggested dropdowns for task 199

| Control | Choices |
|---|---|
| Rate | 0.001, 0.01, 0.1, 1, 3.6, 10, 36, 100, 360 Hz · 1.2, 2.4, 3.6, 12, 18, 24 kHz · 1, 30 MHz |
| Baseband carrier | 1.725 kHz, half the rate, 8.270 kHz |
| Shift | 0 Hz, 500 kHz, 1, 3.5, 7, 10, 14, 30 MHz, 5.8 GHz |
| Timing | Clock sync 10 ms, region 1 ms, offset 0 ms, audio error 70 ms together · or the default several seconds of search |
| Baseband oscillator | Free-running crystal, GPSDO hobbyist XO, GPSDO TCXO, GPSDO OCXO |
| Shift oscillator | All baseband oscillator choices, baseband clock, CB SSB / ATS Mini V4 SSB ±20 ppm, IC-7100 ±0.5 ppm |
| Doppler/delay spread in Hz and ms | None 0/0 · Sub9 best 0.001/0.005, moderate 0.005/0.05, worst 0.05/5 · HF best 0.1/0.5, moderate 10/6, worst 30/7 · Aurora best 10/3, worst 55/11 · EME focused 6/0.5 |
| Additional frequency selective amplitude modulation | Off · Slow, Fast or Each at 1, 5, 10, 25 or 65% |
| Target SNR in dB/1Hz | 200, 140, 120, 100, 80, 60, 55, 40, 32, 20, 6, −6, −10, −16, −20, −23, −26, −30, −60 |

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 199 | [`4481c623` → `c5786591`][diff199] | Open `tools-endUser/robust-test-list-editor.html` offline. Load `_tests-RobustModem.md`. Check existing cases use ordinary choices. Change a rate, enter an override, add, remove and reorder blocks. Download and reopen the list. Verify the order, values and untouched fields. |
| 200 | [`c5786591` → `e9f77aea`][diff200] | Run CTest cases `triad_cases` and `triad_python`. Follow `docs/robust-manual-capacity.md` using a local CPU. Change the input list and repeat. Check all configured stages, separate setup time, actual worker use, seconds per second and workspace. Keep uncertain margins explicit. |
| 201 | [`24646bf6` → `cb992078`][diff201] | Run CTest cases `triad_cases` and `triad_python`. Replay Groundwave Helper at nominal power (row 4 in **Before**, row 3 in **After**). Both bit values should give a unique correct coarse proposal across the admitted search. Weak or inconsistent pilots must still permit a full search. See `docs/validation.md` for the sampled channel. |
| 202 | [`e76fc90e` → `b3c7c48f`][diff202] | Run `test_triad_opencl_nvfp4_emulated`, `test_triad_opencl_coarse_session_emulated` and `test_triad_opencl_fine_session_emulated`. Check severe and near-threshold decisions against the reference. On a local compatible Blackwell GPU, compare transfer costs, useful products and complete receiver time with `docs/validation.md`. Emulation cannot establish speed. |
| 203 | [`11dabf96` → `a7846929`][diff203] | Run CTest cases `gui_native_policy`, `gui_robust_scheduled_bridge`, `gui_robust_bridge_helper_fhss` and `triad_stream_native`. Measure silent intervals and check the default and ramps. In `test_triad_message_native`, recover the 257-byte message after a missed first marker with FEC off, RS20 and RS60. Require both quiet slots. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 199. Editing the list of test cases · changes

- [`4481c623` → `fe013755`][d199a] Add the standalone editor and local file round trip.
- [`fe013755` → `297b1b54`][d199b] Reconcile the supplied list with the dropdowns.
- [`297b1b54` → `c5786591`][d199c] Remove block numbers and support rearranging the list.

#### 200. Can this computer receive in real time? · changes

- [`c5786591` → `24646bf6`][d200a] Read the manual list independently of the regression baseline.
- [`24646bf6` → `345e8d70`][d200b] Measure the configured receiver through message completion.
- [`345e8d70` → `58d7d8ea`][d200c] Parallelize the work and account for sustained throughput.
- [`58d7d8ea` → `e9f77aea`][d200d] Record the eight estimates with uncertainty and limits on their use.

#### 202. Getting useful work onto the GPU · changes

- [`e76fc90e` → `95b661e9`][d202a] Evaluate an FP4 Tensor Core path for the receiver search.
- [`95b661e9` → `c02b726e`][d202b] Add dense FP4 coarse search and a device template bank.
- [`c02b726e` → `7ed007dc`][d202c] Keep fine-search mappings resident on the device.
- [`7ed007dc` → `b3c7c48f`][d202d] Optimize GPU search and simulation while checking results against the reference.

#### 203. Filling transmission gaps · changes

- [`11dabf96` → `750fb0a8`][d203a] Add continuous DATA cadence while keeping the scheduled mode.
- [`750fb0a8` → `a50e4f75`][d203b] Protect the part of each closely spaced bit that can be scored without interference from its neighbors.
- [`a50e4f75` → `374d48f6`][d203c] Recover a long message after losing its first marker slot. Check that a single quiet slot followed by end of input cannot complete it.
- [`374d48f6` → `f86e6227`][d203d] Fill gaps while retaining the original transmission calendar.
- [`f86e6227` → `26b4c915`][d203e] Shorten and smooth the transitions around DATA.
- [`26b4c915` → `a7846929`][d203f] Preserve Helper and FHSS behavior and make GUI cadence choices explicit.

[diff199]: https://github.com/mirage335-colossus/pumpModem/compare/4481c623cd44e93f2ade65f80674eeeb286b58ee...c578659143f400b7a56f444d4d9773b5a813394b
[d199a]: https://github.com/mirage335-colossus/pumpModem/compare/4481c623cd44e93f2ade65f80674eeeb286b58ee...fe013755635849dacae7b4901d0dfb76d2f27007
[d199b]: https://github.com/mirage335-colossus/pumpModem/compare/fe013755635849dacae7b4901d0dfb76d2f27007...297b1b5428231b501f73d7211734754cd0c78ad6
[d199c]: https://github.com/mirage335-colossus/pumpModem/compare/297b1b5428231b501f73d7211734754cd0c78ad6...c578659143f400b7a56f444d4d9773b5a813394b
[diff200]: https://github.com/mirage335-colossus/pumpModem/compare/c578659143f400b7a56f444d4d9773b5a813394b...e9f77aea261b840bf50938c59ba4a0e3dbf3aa8e
[d200a]: https://github.com/mirage335-colossus/pumpModem/compare/c578659143f400b7a56f444d4d9773b5a813394b...24646bf65b71385085765ce29467d79ad391a5bc
[d200b]: https://github.com/mirage335-colossus/pumpModem/compare/24646bf65b71385085765ce29467d79ad391a5bc...345e8d70f5616d5856d913bb042a06433aa97049
[d200c]: https://github.com/mirage335-colossus/pumpModem/compare/345e8d70f5616d5856d913bb042a06433aa97049...58d7d8eaa411e223b0cc71003aa3d8c4cb1f4a06
[d200d]: https://github.com/mirage335-colossus/pumpModem/compare/58d7d8eaa411e223b0cc71003aa3d8c4cb1f4a06...e9f77aea261b840bf50938c59ba4a0e3dbf3aa8e
[diff201]: https://github.com/mirage335-colossus/pumpModem/compare/24646bf65b71385085765ce29467d79ad391a5bc...cb9920787c0f0c543cd94dc6e3b631e5bbe76eb1
[diff202]: https://github.com/mirage335-colossus/pumpModem/compare/e76fc90e45f79779c676f0ed3b1643eb590b95dc...b3c7c48f9bca62298c4950cb459280275dbe7584
[d202a]: https://github.com/mirage335-colossus/pumpModem/compare/e76fc90e45f79779c676f0ed3b1643eb590b95dc...95b661e9c866d42b1445abdc3f49f3d87acaf827
[d202b]: https://github.com/mirage335-colossus/pumpModem/compare/95b661e9c866d42b1445abdc3f49f3d87acaf827...c02b726e6ee892ed074acf2a3efe93bb5fb0c12b
[d202c]: https://github.com/mirage335-colossus/pumpModem/compare/c02b726e6ee892ed074acf2a3efe93bb5fb0c12b...7ed007dc65f08af642f057b1b5511540fe928b18
[d202d]: https://github.com/mirage335-colossus/pumpModem/compare/7ed007dc65f08af642f057b1b5511540fe928b18...b3c7c48f9bca62298c4950cb459280275dbe7584
[diff203]: https://github.com/mirage335-colossus/pumpModem/compare/11dabf96c147ed555fc2f4edfcf4f97a4c2d5adc...a7846929c459f3882e97a0cf93fe821ab77aeceb
[d203a]: https://github.com/mirage335-colossus/pumpModem/compare/11dabf96c147ed555fc2f4edfcf4f97a4c2d5adc...750fb0a81f0956f8afd1d0b6d185342b5689058c
[d203b]: https://github.com/mirage335-colossus/pumpModem/compare/750fb0a81f0956f8afd1d0b6d185342b5689058c...a50e4f753c779c015bede8cf880b156ca520e3e8
[d203c]: https://github.com/mirage335-colossus/pumpModem/compare/a50e4f753c779c015bede8cf880b156ca520e3e8...374d48f623d9d410be485cf48d71475aeb46c4dd
[d203d]: https://github.com/mirage335-colossus/pumpModem/compare/374d48f623d9d410be485cf48d71475aeb46c4dd...f86e62270204cb9de7d5e8967da0a911c1f49e95
[d203e]: https://github.com/mirage335-colossus/pumpModem/compare/f86e62270204cb9de7d5e8967da0a911c1f49e95...26b4c91557915fda67a8944da50f3c55cb8b09cd
[d203f]: https://github.com/mirage335-colossus/pumpModem/compare/26b4c91557915fda67a8944da50f3c55cb8b09cd...a7846929c459f3882e97a0cf93fe821ab77aeceb
