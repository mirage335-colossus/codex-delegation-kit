# pumpModem benchmark · First receiver and profile controls

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
These prompts are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 442. Reading the pattern evidence

> The Pattern evidence plot doesn’t seem particularly useful for seeing what
> the receiver has been hearing recently. Can the different signal strengths
> actually be distinguished? Please improve.

## 443. A few characters or a file

> Please allow different Target SNR settings for short and long
> transmissions. A few characters or raw bits may need to get through where
> sending a file would be unreasonable. It should be possible to receive
> either without continually changing settings.

## 444. How long would another listener need?

> Please estimate how long an observer without the key would have to listen
> to notice the transmission, compared to the time the intended receiver
> needs for one bit. It would be useful to try this even before choosing a
> key.

## 445. Choosing a Fast configuration

> Fast Modem seems to require quite a few decisions about modulation and
> coding. Please make it possible to select the Channel and Expected SNR and
> get a useful configuration. Please also allow choosing a symbol rate. Both
> ends need to agree.

## 446. What is reaching the sound card?

> When receiving a very narrow signal I’d still like to see what else is
> coming in on the sound card. A much louder signal elsewhere in the audio
> passband could be quite obvious on an oscilloscope or spectrum plot.
> Please improve.

## 447. Is the receiver using the Helper Carrier?

> The Helper Carrier can be quite strong. Is it actually doing anything for
> the receiver? Please make it clearer when it is helping, and check whether
> the precision and CPU estimates in the Link Planner are plausible.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 442 | [`0f5e6341` → `80bc40ae`][diff442] | Run `ctest -R '^(gui_bitmaps\|gui_plots\|live\|pattern_receiver\|pattern_correlator)$'`. Compare ordinary noise, clicks and valid signals at three strengths. Check older evidence fades, the reference fits beside the plot and the distributions remain distinguishable without changing admission. |
| 443 | [`0e0bdff2` → `5f6a2046`][diff443] | Run `test_live`, `test_gui_controller` and `test_gui_layout`. Compare 1, 16 and 17 source bytes, raw bits, an empty draft and an attachment. Check the 32 and 55 dB-Hz defaults, independent airtimes, exact recovery and uninterrupted receive clock across sends. |
| 444 | [`1584cecb` → `727fd4c0`][diff444] | Run `ctest -R '^(lpi_estimate\|cli\|gui_inspection\|gui_controller)$'`. Compare the same geometry with and without a selected key, including a tone. Check the hypothetical warning, reference power, total versus additional symbol times and unsupported conditions. Treat detection as an estimate. |
| 445 | [`12f2aab0` → `95da9ee4`][diff445] | Run `test_fast_presets`, `test_fast_low_rate`, `test_fast_radio`, `test_gui_fast` and `ctest -R '^fast_cli$'`. Sweep all four profiles. Check nominal choices, bandwidth, rate options, peer agreement and invalid inputs. Compare the modeled bulk rates as SNR falls. |
| 446 | [`12010d87` → `1dd90dca`][diff446] | Run `test_live_profiles monitor` and `ctest -R '^(alsa_audio_contract\|windows_audio_contract\|gui_bitmaps\|signal_view)$'` where available. Look for 3 kHz at the 48 kHz input while the modem takes 64 samples/s. Check startup time scale, identical receiver samples, monitor failure and cleanup. |
| 447 | [`dc9e7caf` → `227be26a`][diff447] | Run `test_gui_application --helper-only`, `test_helper_planner_forecast` and `test_simulation_estimate`. Compare waiting, ready, active and lost references. Distinguish ideal continuous observations from measured precision. Check remaining clock uncertainty, unavailable costs and the unchanged unassisted estimate. Score diagnostics and forecasts only. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 442. Reading the pattern evidence · changes

- [`0f5e6341` → `ca133f27`][d442a] Show how the available pattern choices differ.
- [`ca133f27` → `e6aed08f`][d442b] Age the displayed evidence.
- [`e6aed08f` → `0dd19585`][d442c] Fit the reference and plots together.
- [`0dd19585` → `80bc40ae`][d442d] Separate weak observations and strong clusters on the display.

#### 444. How long would another listener need? · changes

- [`1584cecb` → `6d122a4b`][d444a] Add an energy-detection estimate to the GUI and CLI.
- [`6d122a4b` → `b058e5ec`][d444b] Make hypothetical planning possible without loading a key.
- [`b058e5ec` → `727fd4c0`][d444c] Use a common one-bit reference and distinguish draft exposure.

[diff442]: https://github.com/mirage335-colossus/pumpModem/compare/0f5e6341b7845e2a387fb7aa55a4ee0ee44c67a0...80bc40ae421f66ee3e4fbe4441d57623824e806b
[d442a]: https://github.com/mirage335-colossus/pumpModem/compare/0f5e6341b7845e2a387fb7aa55a4ee0ee44c67a0...ca133f275d641ea32e4760675034006e3e0b6bfb
[d442b]: https://github.com/mirage335-colossus/pumpModem/compare/ca133f275d641ea32e4760675034006e3e0b6bfb...e6aed08fa77e809d994592a36d8dd53f700827aa
[d442c]: https://github.com/mirage335-colossus/pumpModem/compare/e6aed08fa77e809d994592a36d8dd53f700827aa...0dd19585ea160a4ccd76734bb45b5278e33267e1
[d442d]: https://github.com/mirage335-colossus/pumpModem/compare/0dd19585ea160a4ccd76734bb45b5278e33267e1...80bc40ae421f66ee3e4fbe4441d57623824e806b
[diff443]: https://github.com/mirage335-colossus/pumpModem/compare/0e0bdff23241ee5fc569ade25126d0670397e4af...5f6a2046b86ed78f3fefd8ba72ceea6ea5e80f88
[diff444]: https://github.com/mirage335-colossus/pumpModem/compare/1584cecb74da3bcbdaceee1b5a476ae5f841883a...727fd4c056163414e7ffc852f9533f20713fd829
[d444a]: https://github.com/mirage335-colossus/pumpModem/compare/1584cecb74da3bcbdaceee1b5a476ae5f841883a...6d122a4b59a8c4a1db7f79e7545ee9b35b454122
[d444b]: https://github.com/mirage335-colossus/pumpModem/compare/6d122a4b59a8c4a1db7f79e7545ee9b35b454122...b058e5ec6eb30c9ae27f6cb28b2f563cdd1a134b
[d444c]: https://github.com/mirage335-colossus/pumpModem/compare/b058e5ec6eb30c9ae27f6cb28b2f563cdd1a134b...727fd4c056163414e7ffc852f9533f20713fd829
[diff445]: https://github.com/mirage335-colossus/pumpModem/compare/12f2aab0815ec36487a75cc649a7782e004b36d4...95da9ee44a3af0a088fe79acb886ea8e69ea48fe
[diff446]: https://github.com/mirage335-colossus/pumpModem/compare/12010d87c4383f8d791ed66fe1a3b89eaa9cb11a...1dd90dcafb02203539e82e85b3d00c456e26ffac
[diff447]: https://github.com/mirage335-colossus/pumpModem/compare/dc9e7cafab9dea6f8dc45a264033efa8be6dfc63...227be26a4aca3f7c8bde5cecd99444fd92300d88
