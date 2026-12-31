# pumpModem benchmark · Desktop operation

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 151. Maximizing the window

> Maximizing the Data Pump window after switching to Robust Modem or Legacy
> Modem causes a rapidly changing lower part of the GUI to glitch. Also, both
> Robust Modem and Legacy Modem seem to very unnecessarily use a lot of GUI
> screen real estate.
>
> Please improve.

## 152. When GPU utilization is unavailable

> `NVIDIA device telemetry unavailable`
>
> GPU utilization graphs for non-NVIDIA GPUs may be helpful if practical,
> without breaking any runtime GPU support, etc. Please improve.

## 153. An unexpected GPU checkmark

> GPU should appear unchecked while Fast Modem is in use, even if switching
> back to another modem would recheck the GPU checkbox. It should be
> unambiguous this way that the GPU is not needed nor supported for Fast
> Modem.
>
> Legacy Modem also should not inappropriately show GPU checked. Please
> correct this.

## 154. After a short test message

> For Matrix Modem...
>
> After a several second greyed out lockout, with a countdown on the button,
> the Cancel button should allow forcing cancelling the TX quiet wait.
>
> This is because sometimes operators will transmit inconsequential messages
> or without actually transmitting on the air, for diagnostic or experimental
> purposes, and also may change settings drastically immediately after, etc.
>
> On the top row with the Modem selection dropdown, there should be a status
> message, 'Matrix receiving', 'Matrix transmitting', which should be red
> text with an appropriate message if seriously falling behind on backlog.

## 155. Leaving the Console tab

> The QR control and preset selector dropdowns for Matrix Modem should only
> be visible if on the Console tab. Please correct this.

## 156. Retiring a modem

> Robust Modem is now deprecated.
>
> Very carefully, unsafe disturbance which may introduce regressions, bugs,
> etc, to Matrix Modem, Fast Modem, Legacy Modem, etc, must be avoided.
>
> Carefully, all regression tests used by Robust Modem which are relevant to
> other modems should be implemented as regression tests for those modems
> instead. Robust Modem specific code, regression tests, CI tests - Robust
> Modem may be very carefully removed.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 151 | [`a5087c50` → `37f912bc`][diff151] | Run `test_gui_layout` and `test_gui_legacy`. Check 880×600, 1040×760 and 1920×1080 for clipped controls and overlapping plots. In a desktop build also maximize and restore both modems repeatedly and watch the lower panel for flicker. |
| 152 | [`74668161` → `e8d9d65e`][diff152] | Run `test_gui_bitmaps` and `test_gui_native`. Compare NVIDIA and AMD samples, an AMD trace without a Vulkan UUID, mismatched device identities and gaps in the data. Unavailable samples should remain distinguishable from zero activity. |
| 153 | [`7e339e7a` → `f0d07461`][diff153] | Run `test_gui_native`. Start with each Robust GPU preference, switch repeatedly to Fast and Legacy, try toggling the disabled control and return. Check both the visible checkmark and the restored setting. |
| 154 | [`11421d64` → `cdfea8ab`][diff154] | Run `test_gui_layout`, `test_gui_matrix` and `test_matrix_audio`. Check overflow reporting and space for the countdown. Using simulated audio, also try Cancel before and after the five-second lockout. The override must leave an active listener running. |
| 155 | [`befa4666` → `1c4e9678`][diff155] | Run `test_gui_matrix` and `test_gui_layout`. Switch Matrix pages in both Developer modes. Check the controls are hidden and inert off the Console, then return and use them. |
| 156 | [`3493d4fc` → `d6d35ae5`][diff156] | Run `test_gui_launch_command`, `test_gui_native`, `test_matrix_channel_process` and `test_helper_carrier`. Check retired selections cannot silently start another modem. Use `docs/robust-retirement.md` to trace shared regression coverage to the surviving suites and check obsolete CI jobs are gone. |

Each range above covers a single solution commit.

[diff151]: https://github.com/mirage335-colossus/pumpModem/compare/a5087c50aa3090bafa4e3cba1e8f793fde8fc3d7...37f912bcdcb8ecc616d9200128fc0ce96eab616e
[diff152]: https://github.com/mirage335-colossus/pumpModem/compare/74668161d5581cb85fa7b6813396290b8c02492d...e8d9d65ec6916a3e23c0b59387e853b97e4ed024
[diff153]: https://github.com/mirage335-colossus/pumpModem/compare/7e339e7aa7b9888cf48d6aecac60db290688afa8...f0d07461a5c32ebee3100cc0ef7eff926a4ddf5e
[diff154]: https://github.com/mirage335-colossus/pumpModem/compare/11421d643567dcd8a0a411eaf9fb6c586a24b3b3...cdfea8ab2f83d20b69b3e55749ea850eef981c4c
[diff155]: https://github.com/mirage335-colossus/pumpModem/compare/befa4666d4890b04f03c6cc6bfb93ec70d95a8cd...1c4e9678f49235e411cce815978eae8c338d0f32
[diff156]: https://github.com/mirage335-colossus/pumpModem/compare/3493d4fc6c30749ec881cd23db03bbe30159f198...d6d35ae5932843dc1f6e904ab8e8eac3b7c9e0ec
