# pumpModem benchmark · Oscillators and propagation

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the
agent only the quoted prompt and the **Before** tree without Git history.
These prompts are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 543. How much does the receiver need to search?

> Regarding Robust Modem, with a GPS disciplined oscillator it seems
> unnecessary to do nearly as much searching as with an ordinary crystal.
>
> Please make use of what is known about the oscillators at both ends of
> the link. Consider also that a radio may or may not use the same clock
> for the soundcard and frequency conversion. Please show what the
> receiver will actually search.

## 544. Simulating the path between the radios

> Please add doppler/delay spread, etc, to the Robust Modem simulation.
> Something representative of Sub-9kHz, HF, Aurora, Earth Moon Earth, etc,
> would be useful.
>
> Please also allow additional frequency selective amplitude modulation.
> It should be possible to try these effects separately.

## 545. Reproducing a simulation without the GUI

> How do I get the same atmospheric effects from the command line? Please
> make this work both for generating a recording and for listening to a
> simulated transmission. Please make it possible to tell what actually
> happened to the signal.

## 546. Which oscillator is in the radio?

> Please include something representative of modern CB SSB radios and
> the ATS Mini V4 SSB, maybe +/-20ppm.
>
> Does this say anything about the accuracy of the soundcard clock? Please
> make sure the oscillator selections, including for the IC-7100, make
> sense in this regard.

## 547. A second receiver on the bench

> Please simplify testing with a separate receiver. If I have selected
> doppler/delay spread, etc, I would like to hear the effects through the
> audio cable just as in simulation. I may want to switch back and forth.
>
> Please make sure that by default nothing extra is done to the audio.

### Offline setup

Use the historical native build with GUI tests enabled. Use simulated links
and fake audio devices only. For 545 run the Python check from the source
root with the path to the matching `pump` executable.

## Reference changes

**Evaluator only.** Compare behavior at **After**. The oscillator and path
presets are examples for simulation. These checks do not qualify a radio or
establish the likelihood of reception on an actual path.

| Task | Before → After | What to check at After |
|---|---|---|
| 543 | [`fd5a2d70` → `d4de80cf`][diff543] | Run `test_pattern_search`, `test_pattern_receiver`, `test_simulation_estimate` and `test_gui_link_planner`. Compare independent clocks with a shared reference, both signs of the offset and zero shift. Check coverage at the declared bounds, rejection just outside them and agreement with the planner. |
| 544 | [`818de459` → `17c3d480`][diff544] | Run `test_channel`, `test_tuning`, `test_gui_controller --spread-controls` and `test_gui_launch_command`. Change presets, modulation and margin independently. Check actual samples across block sizes and idle periods, including the zero-Doppler case, delayed DATA and the end of Helper. |
| 545 | [`17c3d480` → `3ea0339d`][diff545] | Run `test_channel`, `test_live --simulation-spread` and `python3 tests/test_cli.py /path/to/pump StreamCLI.test_sampled_spread_and_perturbation_cli`. Compare default, zero-spread and impaired WAV files. Check the delayed tail, trace rates and phases, and rejection of unsupported combinations. |
| 546 | [`818de459` → `3ea0339d`][diff546] | Run `test_tuning`, `test_gui_controller` and `test_gui_launch_command`. Check the relative error for opposite radio tolerances, the available Baseband and Shift choices, import of the old ATS name and rejection of invalid shared-clock settings. |
| 547 | [`bd2e56f4` → `3c24995f`][diff547] | Run `test_gui_controller --channel-controls`, `test_gui_launch_command` and `test_live_profiles hardware_channel`. Compare a fresh start with explicit effects during mode changes. Import both values of the retired switch. Check DATA playback and ensure capture does not apply the effects again. This revises the earlier physical test controls in [task 406](benchsettings.md#406-what-goes-out-over-the-air). |

### Development stages

These ranges trace the relevant steps in order. Tasks without a list below
have a single solution commit.

#### 543. How much does the receiver need to search? · changes

- [`fd5a2d70` → `1907c1b5`][d543a] Define the reference-clock cases and the intended search coverage.
- [`1907c1b5` → `b6906873`][d543b] Exercise the new search against real-valued simulated audio and check its cost.
- [`b6906873` → `d4de80cf`][d543c] Reconcile the final controls, imports and planner with the shared and independent search bounds.

#### 546. Which oscillator is in the radio? · changes

- [`818de459` → `17c3d480`][diff544] Add the two illustrative radio profiles.
- [`17c3d480` → `3ea0339d`][diff545] Consolidate equivalent choices and check where each reference is valid.

#### 547. A second receiver on the bench · changes

- [`bd2e56f4` → `0b5fb738`][d547a] Apply the operator’s selection in either mode and preserve ordinary audio at startup.
- [`0b5fb738` → `3c24995f`][d547b] Document the path through the transmitter, simulation and playback, including the limits of the model.

[diff543]: https://github.com/mirage335-colossus/pumpModem/compare/fd5a2d70d801b547dd69bf1a7ca6591bb0f82afe...d4de80cf2a0247c03b41efc797a4250319cfb10b
[d543a]: https://github.com/mirage335-colossus/pumpModem/compare/fd5a2d70d801b547dd69bf1a7ca6591bb0f82afe...1907c1b57ad0fc2d281ede9476caba7594b26f9c
[d543b]: https://github.com/mirage335-colossus/pumpModem/compare/1907c1b57ad0fc2d281ede9476caba7594b26f9c...b6906873d42e6f2902c1d1b30066880f86b1cccc
[d543c]: https://github.com/mirage335-colossus/pumpModem/compare/b6906873d42e6f2902c1d1b30066880f86b1cccc...d4de80cf2a0247c03b41efc797a4250319cfb10b
[diff544]: https://github.com/mirage335-colossus/pumpModem/compare/818de459fa180e16f4a617fe69a499dbfdd8332b...17c3d4802cf8b271f3320384854d61999ea0704d
[diff545]: https://github.com/mirage335-colossus/pumpModem/compare/17c3d4802cf8b271f3320384854d61999ea0704d...3ea0339de0d57359b1b05fc51e08c980e77c8f9a
[diff546]: https://github.com/mirage335-colossus/pumpModem/compare/818de459fa180e16f4a617fe69a499dbfdd8332b...3ea0339de0d57359b1b05fc51e08c980e77c8f9a
[diff547]: https://github.com/mirage335-colossus/pumpModem/compare/bd2e56f4bce343b980c6af33079f468881ff509d...3c24995f2745d08ec93250b61a08477a9abc1a6b
[d547a]: https://github.com/mirage335-colossus/pumpModem/compare/bd2e56f4bce343b980c6af33079f468881ff509d...0b5fb738e5baca8d8239d176586d57b9866c1171
[d547b]: https://github.com/mirage335-colossus/pumpModem/compare/0b5fb738e5baca8d8239d176586d57b9866c1171...3c24995f2745d08ec93250b61a08477a9abc1a6b
