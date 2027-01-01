# pumpModem benchmark · Fast Modem on the desktop

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
For task 426, give paragraphs 1–2 together, then 3 and 4 separately.
Use a fresh tree for each of these three starts. All three must pass for one point.

## 425. A long pause on first selection

> There is a huge pause on the GUI switching to the ‘IC-7100 SSB - 2.4 kHz’
> Channel profile for the first time. Please get rid of that.

## 426. Which HF spread is which?

> Please get rid of the HF high-latitude moderate 10 Hz / 3ms Doppler /
> delay model. Please rename ‘HF Typical - 0.5 Hz / 1 ms’ to ‘HF typical
> 0.5Hz 1ms’, ‘HF disturbed 1Hz / 2ms’ to ‘HF common 1Hz 2ms’.
>
> HF common 1Hz 2ms should be ordered in the dropdown after HF typical
> before HF moderate. The abbreviation matters for screen real estate.
>
> Regarding the Legacy Modem Morse test suites... Doppler / delay dropdown
> should include all the spread declarations, etc, available to Fast Modem.
> Please keep these consistent with Matrix Modem as well.
>
> If not tuned to a satellite, virtual transceivers should have a spread
> declaration on the transceiver control row, with all the shared spread
> declarations used by Fast Modem, etc. This is hidden if tuned to a
> satellite, specifically to preserve enough screen real estate for the
> satellite tuning bar.

## 427. Too long for the cable test

> IC-7100 FM - voice band, IC-7100 SSB - 2.4 kHz... ‘The selected Fast
> source and profile exceed the 75-second cable test audio limit’.
>
> The ‘IC-7100 SSB - 2.4 kHz’ channel profile shows Expected 0.00 kbit/s.
> Please improve.

## 428. Clear SSB tones but an unsuccessful transfer

> The correct spacing for 4-FSK is 31.25Hz. The FSK again seems not to use
> constant power.
>
> An IC-7100 SSB - 2.4 kHz live FSK test failed, despite a very clear
> constellation plot. ‘Noncanonical capacity LDPC alignment fill’.
>
> Please actually correct these issues.

## 429. A better SSB signal

> Seems rather slow... 4-QAM for ‘IC-7100 SSB - 2.4 kHz’... Expected 46.8
> bit/s, at 20 dB SNR. I would also expect a higher SNR should be available.
> Please estimate a higher SNR range and add dropdown options at the usual
> 3dB, 6dB, 10dB intervals.
>
> If usable, faster bitrate QAM should be preferred.

## 430. The framebuffer popup regression test

> The full framebuffer suite reproduced an existing popup failure on the
> unchanged code. Please correct this issue appropriately.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 425 | [`4259cc3b` → `b3ef1f9b`][diff425] | Run `test_gui_fast`. In fresh Release processes time the first SSB selection via the application callback with no device open. Compare like for like, including the selected 64-tone profile and HF common default. Use the cold timings in `docs/validation.md` as context, not a portable deadline. |
| 426 | [`bae78c74` → `38b0195b`][diff426] | Use the three starts below. Score only the spread choices and their effects. Reuse matching checks from tasks 370 and 301. |
| 427 | [`d82092f9` → `fb66dde8`][diff427] | Run `test_fast_loopback_budget_contract`, `test_fast_configuration_contract --admission-only` and `test_gui_fast`. Try slow SSB and FM sources exceeding 75 seconds and one too long for the radio test. Compare the cable limit, actual rate, displayed units and preflight decision. |
| 428 | [`fb66dde8` → `5a3d6969`][diff428] | Run `test_fast_fsk_profile_contract`, `test_fast_fsk_waveform_contract` and `test_fast_fsk_modem_contract --case=0 --tail=ssb-band --snr-db=13`. Repeat with `--tail=ssb-white`. Check active transitions, both tone counts, exact authenticated data and physical quiet. The modeled cases do not identify the original radio fault. |
| 429 | [`d82092f9` → `187be791`][diff429] | Run `test_fast_presets`, `test_gui_fast` and `test_fast_ssb_marker_contract`. Compare Auto at 20, 26 and 40 dB on HF Common and Typical, then a flat path. Check the matching rates and exact protected transfers against the seeded conditions in `docs/validation.md`. Keep throughput estimates separate from delivery. |
| 430 | [`8183478a` → `2baec92c`][diff430] | Run `test_framebuffer`. This is a test repair. Confirm the popup actually opens with selectable rates. Change the available choices while one is highlighted, confirm the same choice, then lock the field with a preset and press Enter again. Keep the original regression meaningful. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 426. Which HF spread is which? · changes

- [`bae78c74` → `4259cc3b`][d426a] Give paragraphs 1–2. Check the Fast labels and removal of the retired choice. Continue on the same tree through the ordering fix below.
- [`4259cc3b` → `b3ef1f9b`][diff425] Run `test_gui_fast` and `test_fast_simulation`. Check the order, actual channel parameters and reselection after a profile change. Preserve independent amplitude controls.
- [`137aebcb` → `fd5775f8`][d426b] Give paragraph 3. Run `test_gui_legacy_morse_sim`, `test_legacy_morse_channels`, `test_gui_fast` and `test_gui_matrix`. Compare [Legacy Morse](practiceandplanning.md#370-changing-conditions-between-morse-tests) and Matrix with the Fast acoustic list. Check option IDs, labels, order and availability. Keep the narrower Fast cable and FM choices.
- [`200e46d5` → `38b0195b`][d426c] Give paragraph 4. On Linux run `ctest -R '^virtual_gui$'` and `ctest -R '^virtual_scene$'`. Repeat the [task 301 menu and impulse checks](virtualaudio.md#301-changing-spread-on-a-virtual-radio). Satellite tuning should hide the spread control. Leaving it should restore the previous selection.

#### 429. A better SSB signal · changes

- [`d82092f9` → `fb66dde8`][diff427] Get QPSK through both diffuse models at the original setting.
- [`fb66dde8` → `5a3d6969`][diff428] Prefer the supported tracked QPSK choices in Auto.
- [`5a3d6969` → `187be791`][d429c] Extend the SNR choices and validate faster QAM on the stronger paths.

[diff425]: https://github.com/mirage335-colossus/pumpModem/compare/4259cc3b0ad0e0c7994bc1e10c7366fbfc6a1b68...b3ef1f9b4db9173c3101df94fdf648c6f20bc35d
[diff426]: https://github.com/mirage335-colossus/pumpModem/compare/bae78c7495e0c0204775adb73a44e4458f330534...38b0195b68b418564bbf8d7e2cd28c6fc7208e4b
[d426a]: https://github.com/mirage335-colossus/pumpModem/compare/bae78c7495e0c0204775adb73a44e4458f330534...4259cc3b0ad0e0c7994bc1e10c7366fbfc6a1b68
[d426b]: https://github.com/mirage335-colossus/pumpModem/compare/137aebcbbe9246c73fa6062b4b68bd27217a48c2...fd5775f8ae93c0504c103786a7b2786e41f0db9f
[d426c]: https://github.com/mirage335-colossus/pumpModem/compare/200e46d54d942b05403b744aa763bd7e14cdcab0...38b0195b68b418564bbf8d7e2cd28c6fc7208e4b
[diff427]: https://github.com/mirage335-colossus/pumpModem/compare/d82092f92205a1a44c93c29d77e19b771fdf597e...fb66dde832a4815b72bb5b88774ac5463e504773
[diff428]: https://github.com/mirage335-colossus/pumpModem/compare/fb66dde832a4815b72bb5b88774ac5463e504773...5a3d69698704d381341588214c0de19bcfa52464
[diff429]: https://github.com/mirage335-colossus/pumpModem/compare/d82092f92205a1a44c93c29d77e19b771fdf597e...187be791f624ee6ad5f7a02c2c64397ea1fddb44
[d429c]: https://github.com/mirage335-colossus/pumpModem/compare/5a3d69698704d381341588214c0de19bcfa52464...187be791f624ee6ad5f7a02c2c64397ea1fddb44
[diff430]: https://github.com/mirage335-colossus/pumpModem/compare/8183478ab0f9862d0d79895694284b3b2739598d...2baec92c5ad1e6fe72ad87c0c230ea6894b78bf8
