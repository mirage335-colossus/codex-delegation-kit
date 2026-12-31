# pumpModem benchmark · Fast Modem controls and waveforms

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 266. Make the Fast window fit smaller screens

> Fast Modem GUI window, after resizing, seems to have an excessive and
> unnecessary minimum vertical height.
>
> Please improve.

## 267. Select the 50 dB cable profile by default

> The default Audio cable Channel profile Expected profile should be the
> 50dB SNR generous profile.

## 268. Separating spread and selective-AM controls

> I expect the Doppler / delay and Frequency Selective Amplitude Modulation
> dropdowns to apply simple approximations of the amount of doppler
> frequency spread, the amount of delay spread, the amount of slow
> FrequencySelective-AM, and the amount of fast FrequencySelective-AM, as
> separate steps.
>
> If all of the doppler/delay spread dropdown options can use strictly
> worst-case diffuse doppler and strictly worst case diffuse delay spread,
> that may be for the better. But all should be the same, and the
> Doppler/delay spread dropdown should be independent of the
> FrequencySelective-AM. Those are different deleterious conditions testing
> different things.
>
> In manual simulation, these dropdowns are diagnostic checks to test
> combinations or specific deleterious conditions, to ensure that the rules
> for modulations expected to hold up under such conditions really work.

## 269. Choosing an Expected profile

> Expected SNR profile in the dropdown shall be relabeled in the GUI to just
> 'Expected'. Manual, Auto Tested, Auto Baseline Generous, and Auto Generous
> from 20dB down to -30dB SNR in 10dB steps. Show the bandwidth and
> reduction in bandwidth, etc.
>
> As the name implies, ONLY the 'Tested' profile is actually tested. Any
> implementation improvements to get a Generous profile working must be made
> by improving the Tested profile, from which the Generous profile strictly
> may use only the same automatic calculation used by all other Generous
> profiles. The Generous profiles must strictly follow general principles
> extrapolating theoretical margins added from the tested profile.

## 270. Aurora throughput and acoustic sensitivity

> Please attempt to improve throughput for Aurora Worst, and please attempt
> to improve sensitivity for Acoustic Worst, for lower SNR profiles, but
> please continue to attempt to support fully diffuse spread, use only servo
> lock instead of historical search, keep the transmit stream strictly pure
> ciphertext, and follow relevant specification rules.

## 271. Keeping Fast Modem within its synchronous scope

> Acquisition speedup? Why? Fast Modem is supposed to use cheap synchronous
> decoding, not historical search decoding.
>
> Fast Modem is not intended to serve the extremely difficult weak signal
> cases. Rules should be put in place to prevent Fast Modem from being used
> or tested in situations requiring extensive historical search, etc.
>
> Please get this to a functional implementation with as much of the
> functionality as can be safely and compatibly used.

## 272. One symbol rate throughout a transmission

> A live loopback test with Speakers / mic short, 4-FSK, failed to show
> anything in the signal browser. This also happened in a 4-QAM test,
> possibly after changing some GUI settings.
>
> The preamble and trailing termination marker seem to run at a lower symbol
> rate than the data. The entire constellation should run at the same rate.
> Constant rate may help properly synchronize the constellation servo loop,
> etc.

## 273. Receiving echoes without repeating symbols

> The transmitter must transmit only pure ciphertext. The line code can be
> under the outer keystream layer. Repeating the symbols transmitted is not
> non-reused pure ciphertext, and is not allowed. Only constellation symbols
> are allowed for transmission.
>
> Echo measurement should not rely on transmission characteristics. For all
> configurations, the receiver should use a general purpose equalizer and/or
> similarly appropriate layers, servo constellation locked to minimize
> inter-symbol-interference.
>
> Historical search is computationally intensive, especially to recover from
> interruptions mid-stream, and should not be used.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 266 | [`8f725cc2` → `7b31fde9`][diff266] | Run `test_gui_layout`. Check that the Fast Modem can use the shorter window, with text entry, plots, controls and status visible without overlap. |
| 267 | [`316a031d` → `10810a7a`][diff267] | Run `test_gui_fast`. For the Audio cable profile, check that a new selection and a return to that profile both choose the Generous 50 dB setting. |
| 268 | [`4259cc3b` → `b3ef1f9b`][diff268] | Run `test_fast_simulation` and `test_gui_fast`. Change each diagnostic AM control with Doppler and delay fixed, then change spread with AM fixed. Check the simulated audio changes when AM changes, while receiver assumptions and preset decisions follow only the spread declaration. |
| 269 | [`e001d49d` → `53beae03`][diff269] | Run `test_gui_fast` and `test_fast_presets`. Compare the Expected choices and calculations for Wire, Audio cable, SSB, FM and Speakers / mic across supported spreads. Check the labels, Manual behavior, reference bandwidth, and that margin changes use the Tested configuration as their shared base. |
| 270 | [`a74ef148` → `ee06e0fe`][d269b] | Run `test_fast_presets`, `ctest -R '^fast_parallel_fsk_aurora_'` and `ctest -R '^fast_acoustic_worst_weak'`. Compare estimated long-transfer rates and check authenticated recovery in the nominal and held-out channels. Include the wrong-key control. |
| 271 | [`5b18e000` → `4470b350`][diff271] | Run `test_fast_fsk_profile_contract` and `ctest -R '^fast_fsk_active_'`. Check which profiles are refused and how much work and history the receiver allows before lock and after losing it. Try a real opening, ordinary DATA and a sustained tone. Verify an eligible stream still completes. Compare with the scope in `docs/fast-mode.md`. |
| 272 | [`5169bec4` → `4470b350`][d271d] | Run `test_fast_marker_symbols`, `test_fast_acoustic` and `test_fast_fsk_active_waveform_contract`. Check that preamble, frame and terminal symbols are legal points of the selected constellation and are positioned on the same symbol clock as DATA. Compare generated lengths with the configured symbol rate. Test the 4-FSK and QAM configurations separately. |
| 273 | [`5169bec4` → `29d002d4`][diff273] | Run `test_fast_marker_symbols`, `test_fast_waveform_labels`, `test_fast_acoustic` and `test_fast_public_security`. Compare successive pilot and filler positions, line-coded data and end markers. Check equalization and authenticated recovery under echo using only the allowed startup interval. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 269. Choosing an Expected profile · changes

- [`e001d49d` → `a74ef148`][d269a] Add common calculation-based noise, error and bandwidth margins for Generous choices.
- [`a74ef148` → `ee06e0fe`][d269b] Handle severe acoustic spread when choosing a profile.
- [`ee06e0fe` → `53beae03`][d269c] Carry the same choices across channel and spread combinations.

#### 270. Aurora throughput and acoustic sensitivity · changes

- [`a74ef148` → `adcbfb23`][d270a] Choose a different waveform where the lower SNR makes the existing QAM choice unsuitable.
- [`adcbfb23` → `372544b5`][d270b] Add a more generous Aurora profile and its declared-spread selection.
- [`372544b5` → `ee06e0fe`][d270c] Add parallel FSK for Aurora and test acoustic sensitivity with diffuse-spread fixtures.

#### 271. Keeping Fast Modem within its synchronous scope · changes

- [`5b18e000` → `bae78c74`][d271a] State the synchronous operating limits and reject a configuration that exceeded the receiver’s processing budget.
- [`b64fb966` → `c0f43bd9`][d271b] Narrow the FSK choices and specify limits on acquisition and tracking. The exact menu is scored in [task 127](radiofast.md#127-which-fsk-choices-are-left).
- [`c0f43bd9` → `d8d6531b`][d271c] Bound the receiver’s startup work and require evidence of alignment before accepting data.
- [`597fe566` → `5169bec4`][d271track] Add acoustic FSK acquisition, tracking and streaming checks for nonzero Doppler spread.
- [`5169bec4` → `4470b350`][d271d] Remove the separate startup signals outside the selected constellation and recheck acquisition and streaming.

#### 273. Receiving echoes without repeating symbols · changes

- [`5169bec4` → `4470b350`][d271d] Replace non-constellation signalling and add waveform/marker checks.
- [`4470b350` → `633ae735`][d273b] Add a receiver-fitted acoustic channel equalizer and tracking.
- [`633ae735` → `29d002d4`][d273c] Repair physical masking and remove forced waveform repetition while retaining throughput.

[diff266]: https://github.com/mirage335-colossus/pumpModem/compare/8f725cc2c9821cfbb51a7c81936656c30191d612...7b31fde984ba416016319560c2a67d147cbeb8d6
[diff267]: https://github.com/mirage335-colossus/pumpModem/compare/316a031d686699cb12a473a3c6ce75de708b1823...10810a7a2655c2d4a325e01341459826081276d2
[diff268]: https://github.com/mirage335-colossus/pumpModem/compare/4259cc3b0ad0e0c7994bc1e10c7366fbfc6a1b68...b3ef1f9b4db9173c3101df94fdf648c6f20bc35d
[diff269]: https://github.com/mirage335-colossus/pumpModem/compare/e001d49d70a469c004a7a62911aa47a36cd31947...53beae03d011c4f6ca7fa33402f604c80b1d9fe2
[d269a]: https://github.com/mirage335-colossus/pumpModem/compare/e001d49d70a469c004a7a62911aa47a36cd31947...a74ef1480354ba15f6001c2dd795725595e9f4af
[d269b]: https://github.com/mirage335-colossus/pumpModem/compare/a74ef1480354ba15f6001c2dd795725595e9f4af...ee06e0fe6d4dd34ebf7f94998d1b1db9a311dec9
[d269c]: https://github.com/mirage335-colossus/pumpModem/compare/ee06e0fe6d4dd34ebf7f94998d1b1db9a311dec9...53beae03d011c4f6ca7fa33402f604c80b1d9fe2
[d270a]: https://github.com/mirage335-colossus/pumpModem/compare/a74ef1480354ba15f6001c2dd795725595e9f4af...adcbfb239f2c319d2632e1b5fd7a60c7872759f4
[d270b]: https://github.com/mirage335-colossus/pumpModem/compare/adcbfb239f2c319d2632e1b5fd7a60c7872759f4...372544b52cf4063fb1ed12bdca13d89ba9845a43
[d270c]: https://github.com/mirage335-colossus/pumpModem/compare/372544b52cf4063fb1ed12bdca13d89ba9845a43...ee06e0fe6d4dd34ebf7f94998d1b1db9a311dec9
[diff271]: https://github.com/mirage335-colossus/pumpModem/compare/5b18e000a359911e5a40a777cd8ffccdb35be145...4470b350190ff8c43a6bbb3517d5c5aeb84fee40
[d271a]: https://github.com/mirage335-colossus/pumpModem/compare/5b18e000a359911e5a40a777cd8ffccdb35be145...bae78c7495e0c0204775adb73a44e4458f330534
[d271b]: https://github.com/mirage335-colossus/pumpModem/compare/b64fb9667d097796890b46d044f3f659e78b6ae3...c0f43bd914a0da130d0a005677fed18f71014c97
[d271c]: https://github.com/mirage335-colossus/pumpModem/compare/c0f43bd914a0da130d0a005677fed18f71014c97...d8d6531b89e503c4985b227a2c850c5689c6cfac
[d271track]: https://github.com/mirage335-colossus/pumpModem/compare/597fe5660b31bc4d90321d9f43d9d90c0d8e8d13...5169bec483d2b544ffce9ab7df494f704c683a96
[d271d]: https://github.com/mirage335-colossus/pumpModem/compare/5169bec483d2b544ffce9ab7df494f704c683a96...4470b350190ff8c43a6bbb3517d5c5aeb84fee40
[diff273]: https://github.com/mirage335-colossus/pumpModem/compare/5169bec483d2b544ffce9ab7df494f704c683a96...29d002d41c477055c55caa42d57eadc8a35df92b
[d273b]: https://github.com/mirage335-colossus/pumpModem/compare/4470b350190ff8c43a6bbb3517d5c5aeb84fee40...633ae735110ce788fd7d424927db52e416612198
[d273c]: https://github.com/mirage335-colossus/pumpModem/compare/633ae735110ce788fd7d424927db52e416612198...29d002d41c477055c55caa42d57eadc8a35df92b
