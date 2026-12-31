# pumpModem benchmark · Audio startup and Robust Modem settings

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
Task 334 uses a [reconstructed brief](../pumpmodem-benchmark.md#historical-prompts).

## 334. Making the default local soundcard usable

> Device, default, audio HDMI, audio speakers, etc.
>
> The 'auto' defaults are expected to just work. Please ensure the default
> audio device actually works for both sending and receiving at the selected
> rate.

## 335. Starting the Robust Modem receiver

> The Robust Modem oscilloscope plot starts half way in the middle of the
> plot.
>
> I don't think I should need to click the recalibrate input button if the
> audio is not already calibrated, better for that to happen automatically
> until the audio is calibrated.

## 336. Removing the old hopping options

> Regarding Robust Modem...
>
> Please carefully remove the Sched_Hop and dilution features. These are now
> obsolete, as Symbol Burst is used instead.

## 337. A more typical HF channel

> Regarding triple Robust Modem...
>
> Has that been tested at moderate conditions? HF midlatitude moderate 0.5
> Hz 1 ms.
>
> A better name might be 'HF typical 0.5Hz 1ms', or similar, and placed
> between HF Best and HF moderate, to better keep the order and shorter form
> of the other dropdown options.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 334 | [`8f594e2e` → `3048e616`][diff334] | On Linux run `ctest -R '^(alsa_audio_contract\|windows_audio_contract)$'`. Use the ALSA fixtures with an output-only HDMI device and a duplex card. Try an unsupported rate and check stream cleanup and conversion. Repeat default-device and lifecycle checks with the Windows stub. |
| 335 | [`cd690fb8` → `12514db6`][diff335] | Run `test_gui_robust_live --oscilloscope` and `test_gui_robust_live --automatic-noise`. Supply 128 samples at a time and check ordering as the 2,048-sample view fills and wraps. Try silence, clipping, then usable input in one capture. Check retry, transmit availability and closing during calibration. |
| 336 | [`e9f77aea` → `3b00f5ea`][diff336] | Run `test_gui_launch_command`. Check the retired options disappear from the GUI, help and saved commands. Try loading each obsolete option. Round-trip all supported Symbol Burst waits and random settings, including a partial command that omits both. |
| 337 | [`9199554e` → `de103895`][diff337] | Run `ctest -R '^(gui_launch_command\|triad_cases)$'` with Python tests enabled. Compare the selected delay and Doppler with the requested values. Load both labels through the GUI command and manual case list. Check position, exported arguments and configuration identity. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 337. A more typical HF channel · changes

- [`9199554e` → `ba33fb29`][d337a] Add the midlatitude HF case to the modem, controls and manual tests.
- [`ba33fb29` → `de103895`][d337b] Place it between the existing presets and keep earlier names usable.

[diff334]: https://github.com/mirage335-colossus/pumpModem/compare/8f594e2edd06031551f4c1763bf05e2d9e03efe4...3048e616df2acb04dbb202f01a4a616a5c86fd00
[diff335]: https://github.com/mirage335-colossus/pumpModem/compare/cd690fb88a5067fa1a28e7dac66733894c0aefd5...12514db61c5c88a490cfa2bd980e18066bf10ac3
[diff336]: https://github.com/mirage335-colossus/pumpModem/compare/e9f77aea261b840bf50938c59ba4a0e3dbf3aa8e...3b00f5ea001e2fb3afc7d38225c3a3f30c406a04
[diff337]: https://github.com/mirage335-colossus/pumpModem/compare/9199554e641284e553785b51929be5255c6291b0...de1038957b8350b14766248d5dfdaa3523ca02bc
[d337a]: https://github.com/mirage335-colossus/pumpModem/compare/9199554e641284e553785b51929be5255c6291b0...ba33fb29b1e2074f013acb99c0aa6c2ff6c1bd42
[d337b]: https://github.com/mirage335-colossus/pumpModem/compare/ba33fb29b1e2074f013acb99c0aa6c2ff6c1bd42...de1038957b8350b14766248d5dfdaa3523ca02bc
