# pumpModem benchmark · Fast Modem

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
For task 26, include the [sound card measurements](#sound-card-measurements-for-task-26).

## 22. Running a spread test from the GUI

> Regarding Fast Modem...
>
> On the Sim / Live tab, please add a separate boxed area to run a test suite
> for each declared spread dropdown option, run one by one exactly as would
> otherwise be run by selecting each spread option and clicking the Transmit /
> Simulate / Run loopback test button for each.
>
> This should include a scrollable, editable text box to log the modem
> configuration options used, a checksum of the program's own binary as a
> version, failure messages, etc.
>
> All spreads, all spreads and all expected profiles, and all of those with
> all channel profiles. The GUI should show time estimates for each button.

## 23. Longer transfers over speakers and microphone

> Some failures still seem to happen due to issues with receiver fragility,
> and not all spreads and expected profiles for the non-short Speakers /
> microphone Channel profile are apparently using appropriate improved
> transmission format or receiver.
>
> For the Speakers / microphone Channel profile (the NOT short profile),
> please get the all spreads, all expected profiles, which the short profile
> passed, to pass for the not short profile.

## 24. Preamble margins

> Fast Modem. Preamble margin for generous profiles should expand beyond what
> has been configured thus far, proven, etc, to 20% longer duration (ie. 1.2x)
> for short Channel profiles and 40% (ie. 1.4x) longer duration for non-short
> Channel profiles.
>
> Please carefully ensure this does not otherwise more seriously,
> unnecessarily, inappropriately, etc, degrade expected margins, servo
> locking, reliability, throughput, etc.

## 25. Adjusting microphone volume

> Seems Exclusive mode volume control does not finely adjust. From 2% system
> mixer microphone volume, automatic volume control raises to 5%, apparently
> only after preamble lock. From 100% system mixer microphone volume,
> automatic volume control lowers to maybe 18%, maybe 24%.
>
> At the low end, the receiver may not lock at all. The microphone volume
> should be adjusted for both channels. Although only the Left mono channel is
> used by default, the user should not have to deal with split microphone
> volume changes.

## 26. Simulating the sound card

> Please add a dropdown to the Sim / live tab to set Transmit power, Path
> loss, Noise, and Noise spectrum, to something equal to the current sound
> card, with the headphones to microphone loopback cable, Headphones system
> volume at 95%, and Microphone volume at 19%.
>
> Also with the Speakers and microphone in a typical room, with Speakers
> volume at 95%, Microphone volume at 32%. Manual is another possible option
> for such a dropdown.
>
> This Noise spectrum has nothing to do with the separate 'Add Expected SNR
> noise', which serves a different testing purpose.

## 27. Speeding up the Fast test suite

> Fast Modem. Simulate - all spreads, all expected profiles... CPU utilization
> is low. While keeping the resulting Test log still in a reasonable order, it
> might be helpful to run at least about as many tests as processing threads
> are available, maybe 2x more, to speed up simulation greatly.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 22 | [`53beae03` → `d622bd43`][diff22] | `test_gui_fast` and `test_gui_fast_live --suite-loopback`. Exercise all spreads, all Expected profiles and all channels. Check log entries and binary checksum against individual runs. Exclude blocked cases from estimates. Estimating a loopback must leave audio closed. |
| 23 | [`1df0a2a1` → `05cbcb19`][diff23] | `test_fast_presets`, `test_fast_acoustic_moving_ofdm --bulk --seed 1781` and `test_fast_ofdm_presence bulk_opening_pair_outage`. Recover the payload and terminal with the opening pair missing. Across the full simulated sweep, check 71 exact deliveries and 46 skips. Score physical trials separately. |
| 24 | [`c33cb0ae` → `4b0f1b48`][diff24] | `test_fast_presets` and `test_fast_waveform_labels`. Check the transmitted preamble against the requested duration for both lengths, allowing whole symbols. Compare reported airtime with the waveform and retain minimum training and lock time. |
| 25 | [`316a031d` → `20a29b1c`][diff25] | `test_fast_session` with `--exclusive-capture-weak-start`, `--exclusive-high-start-gain` and `--exclusive-preamble-gain`. Check acquisition from both extremes, paired controls, rollback after an unhelpful trial and restoration on release using simulated input controls. |
| 26 | [`088e92ab` → `7e35e1d0`][diff26] | `test_fast_simulation` and `test_gui_fast`. Compare against the supplied measurements at both sample rates. Keep ambient noise independent of Expected SNR. Switching back to Manual permits edits. Score the modeled setup only. |
| 27 | [`aadf7e86` → `739a8ac1`][diff27] | `test_gui_fast --parallel-suite`. Observe concurrent simulations, then compare log order, signal browser entries and totals with the selected spreads. Cancel and close with work in flight. No simulation should request live audio. |

### Sound card measurements for task 26

Give the agent these measurements with the prompt. Both paths used a
Realtek ALC257, left mono, with application transmit gain at 100%.

| Path | Measured response | Measured noise during digital silence |
|---|---|---|
| Cable | +3.35 dB at 48 kHz. At 44.1 kHz the response fell 3.1 dB at 17.8 kHz and 16.2 dB at 19 kHz relative to midband. Strong peaks clipped. | From 550 Hz to 18 kHz, −81.89 dBFS at 48 kHz and −81.90 dBFS at 44.1 kHz. At 48 kHz, −110.32 dBFS/Hz at 20–100 Hz and −124.85 dBFS/Hz at 10–15 kHz. |
| Room | From 500 Hz to 18 kHz, −4.21 dB at 48 kHz and −4.17 dB at 44.1 kHz. At 48 kHz the gain averaged −1.01 dB below 8 kHz and −11.54 dB above it. | −52.87 to −50.85 dBFS from 500 Hz to 18 kHz. Above 8 kHz, −58.56 to −58.29 dBFS. |

Also supply just the 2,048 signed 16-bit samples of `room_impulse` at 48 kHz
(scale 1/32,768) from [the measured room response][room]. Keep the surrounding
code and the [cable][cable] and [room][speakers] validation results with the evaluator.

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 22. Running a spread test from the GUI · changes

- [`53beae03` → `e0dbf346`][d22a] Run the three sweeps through the normal controls and collect results.
- [`e0dbf346` → `d622bd43`][d22b] Estimate duration for each selection, including skipped cases.

#### 23. Longer transfers over speakers and microphone · changes

- [`1df0a2a1` → `fcb20fb9`][d23a] Carry the short profile improvements into Bulk.
- [`fcb20fb9` → `1e6b7684`][d23b] Correct the combinations still failing in the room tests.
- [`abdf9304` → `05cbcb19`][d23c] Recover damaged openings and verify the remaining spread and Expected settings.

#### 25. Adjusting microphone volume · changes

- [`316a031d` → `da333295`][d25a] Add automatic gain and keep stereo levels together for mono reception.
- [`da333295` → `8daf114f`][d25b] Reduce excessive starting gain and narrow the range reached from opposite extremes.
- [`8daf114f` → `f600570b`][d25c] Distinguish signal changes from changes in the noise floor.
- [`f600570b` → `20a29b1c`][d25d] Refine the adjustment during acquisition and check whether each change helped.

#### 26. Simulating the sound card · changes

- [`088e92ab` → `aadf7e86`][d26a] Calibrate the cable path and verify it across different audio block sizes.
- [`739a8ac1` → `7e35e1d0`][d26b] Add the measured room response and check the frequency distribution of its noise.

[diff22]: https://github.com/mirage335-colossus/pumpModem/compare/53beae03d011c4f6ca7fa33402f604c80b1d9fe2...d622bd4398e0afc3a5e9dda7903ac73206c03897
[diff23]: https://github.com/mirage335-colossus/pumpModem/compare/1df0a2a12d93f4c31438d24a9bcf7415dac54458...05cbcb198aff1789d2021f959a3e25d1283b680a
[diff24]: https://github.com/mirage335-colossus/pumpModem/compare/c33cb0ae96fff3ac7f29f3ecea3f876b67e5fbec...4b0f1b48886acb187d5f2cae5e55832baa97b8d2
[diff25]: https://github.com/mirage335-colossus/pumpModem/compare/316a031d686699cb12a473a3c6ce75de708b1823...20a29b1c8ca38ab8880e84719440fb2807e23f3f
[diff26]: https://github.com/mirage335-colossus/pumpModem/compare/088e92ab0d25149a051c3bed56817a8261bac677...7e35e1d0410028048aaa492258903fc5d6c6c1d1
[diff27]: https://github.com/mirage335-colossus/pumpModem/compare/aadf7e86546fb4d8816152351226a309b790b2ff...739a8ac10796f8a9ab960f9c8d96986ae68bb1cc
[d22a]: https://github.com/mirage335-colossus/pumpModem/compare/53beae03d011c4f6ca7fa33402f604c80b1d9fe2...e0dbf346c16c24d33968136b1ff23ecfd778a4c2
[d22b]: https://github.com/mirage335-colossus/pumpModem/compare/e0dbf346c16c24d33968136b1ff23ecfd778a4c2...d622bd4398e0afc3a5e9dda7903ac73206c03897
[d23a]: https://github.com/mirage335-colossus/pumpModem/compare/1df0a2a12d93f4c31438d24a9bcf7415dac54458...fcb20fb9231456e3ea6156539e5aedfd12ff8e8e
[d23b]: https://github.com/mirage335-colossus/pumpModem/compare/fcb20fb9231456e3ea6156539e5aedfd12ff8e8e...1e6b7684b4fa256c306e608e2df99c494e76bb62
[d23c]: https://github.com/mirage335-colossus/pumpModem/compare/abdf9304baa40abdacb31067cba8a4259d5b274e...05cbcb198aff1789d2021f959a3e25d1283b680a
[d25a]: https://github.com/mirage335-colossus/pumpModem/compare/316a031d686699cb12a473a3c6ce75de708b1823...da333295aa98f74c4a77043a3f6d9953c2afe2f8
[d25b]: https://github.com/mirage335-colossus/pumpModem/compare/da333295aa98f74c4a77043a3f6d9953c2afe2f8...8daf114f0479f0dda073910e0ae8486573829047
[d25c]: https://github.com/mirage335-colossus/pumpModem/compare/8daf114f0479f0dda073910e0ae8486573829047...f600570ba7af23a80cd63ff1f05de6fd0ae3d0d4
[d25d]: https://github.com/mirage335-colossus/pumpModem/compare/f600570ba7af23a80cd63ff1f05de6fd0ae3d0d4...20a29b1c8ca38ab8880e84719440fb2807e23f3f
[d26a]: https://github.com/mirage335-colossus/pumpModem/compare/088e92ab0d25149a051c3bed56817a8261bac677...aadf7e86546fb4d8816152351226a309b790b2ff
[d26b]: https://github.com/mirage335-colossus/pumpModem/compare/739a8ac10796f8a9ab960f9c8d96986ae68bb1cc...7e35e1d0410028048aaa492258903fc5d6c6c1d1
[room]: https://github.com/mirage335-colossus/pumpModem/blob/7e35e1d0410028048aaa492258903fc5d6c6c1d1/src/fast/room_calibration.hpp#L28-L159
[cable]: https://github.com/mirage335-colossus/pumpModem/blob/7e35e1d0410028048aaa492258903fc5d6c6c1d1/docs/validation.md#fast-measured-audio-cable-simulation
[speakers]: https://github.com/mirage335-colossus/pumpModem/blob/7e35e1d0410028048aaa492258903fc5d6c6c1d1/docs/validation.md#fast-measured-speakers-and-microphone-simulation
