# pumpModem benchmark · The portable application and its controls

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
Tasks 317–322 start with [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).
For task 320, use the four starts below. Give only the matching paragraph
at each start. All four are required for one point.

## 317. Taking the GUI along

> GUI is a front-end only. All functions used for modem, soundcard, QR
> encoding, etc, must be available from other binaries.
>
> Minimize dependencies. Please include the GUI in the compiled portable
> application. Less dependencies is best.

## 318. One GUI application across backends

> GUI is a front-end only.
>
> Please add Rev GUI backend support, hopefully with adequate performance
> under pure OpenGL software rendering. Please ensure the GUI can still use
> FLTK, without having to maintain two applications.

## 319. Portable Linux and Windows distribution

> Minimize dependencies. This should work as a single compiled portable
> binary on MSWindows and Linux, or at least, easily compiled on Linux
> without fragile distribution specific or not very widely common
> dependencies. Less dependencies is best.
>
> Please make it possible to build the portable releases with the same
> dependencies offline.

## 320. Dimming the QR Code across consoles

> QR Code shown, updated on every keystroke into the input box for the
> proposed text message, is an alternative data pump technique. Please make
> it possible to dim the QR Code.
>
> Regarding Fast Modem... Please add the usual QR Code for the proposed text
> message, with the Normal/Dim/Dark/Off dropdown.
>
> Regarding Matrix Modem Console... If Developer mode is unchecked, then
> instead of Link command, the usual QR Code may be more useful there
> instead. For the sake of screen real estate, the Normal/Dim/Dark/Off
> dropdown may be placed above the presets, also to the right.
>
> The QR Code could be larger. Instead of buttons for the presets, a
> dropdown at the right of the same row as the tab bar. The QR Code
> configuration dropdown could be moved to the left of that preset dropdown.
> These are for the Matrix Modem Console tab.

## 321. Making repeatable CQ drafts distinct

> Callsign (optional), grid locator (optional), repeatable yes/no.
>
> Please make this useful for calling CQ. Repeatable packets must have a
> unique randomly generated packet identifier and a request to repeat flag.
> Users desiring repeaters are expected to script a repeater using the CLI
> functionality.

## 322. Transmitting from the Fast message editor

> Regarding Fast Modem... Ctrl+Enter to transmit.
>
> Please still allow newlines in text messages.

### Offline dependencies for tasks 317 and 318

Supply [FLTK 1.4.5](https://github.com/fltk/fltk/tree/a9b1113516ffd15fc7602a6d425a317df30f4720)
as an available toolkit for 317. Supply the [Rev source](https://github.com/ryanpmcguire/Rev/tree/d73faa7759b5cfd30d592057790ab458568b569b)
for 318. Use clean source snapshots without Git history or later pumpModem
changes.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 317 | [`ae06e105` → `6f435698`][diff317] | Run `ctest -R '^(gui_native_policy\|gui_self_check\|cli\|native_relocation)$'` in a portable build with Python detected and sanitizers off. Check a relocated GUI and CLI use the same native modem and start without an installed Python GUI runtime. Check the CLI separately with developer tools available. |
| 318 | [`ed411c26` → `7d50406f`][diff318] | In each GUI build run `ctest -R '^(gui_application\|gui_adapter_boundary\|gui_adapter_conformance\|gui_bitmaps)$'` with a private display and `-DDATAPUMP_TEST_NATIVE_GUI=ON`. Exercise the same edits, actions, layout and bitmap updates. Compare behavior with software rendering and check that changing toolkits leaves application policy shared. |
| 319 | [`cefdd251` → `c0f3ca9e`][diff319] | From the source root run `python3 tests/test_source_sdk.py`, `python3 tests/test_build_dependencies.py` and `python3 tests/test_release.py`. Check offline inputs, missing dependencies, relocation and the six combinations of target and backend. Use Linux x86-64 with `c++`, `readelf`, `patchelf`, `dpkg` and `dpkg-deb` for conditional fixtures. Record skips. |
| 320 | [`376f2714` → `1c4e9678`][diff320] | Give paragraphs 1–4 in order, each on its own starting tree. Check dimming on the original console, Fast and Matrix. [Task 92](console.md#92-which-controls-belong-in-the-link-panel) covers the initial Matrix layout. [Task 342](consoledrafts.md#342-presenting-the-qr-code-at-full-window-size) covers expansion. |
| 321 | [`0784b10e` → `03c5708f`][diff321] | Run `ctest -R '^(gui_controller\|gui_application)$'`. Start a CQ, edit its body and change the station fields. Toggle repeatable, inspect the transmitted content and compare the identifier across edits and new messages. Try binary content and the 256-byte limit. |
| 322 | [`fd359f0a` → `6f641418`][diff322] | Run `ctest -R '^gui_fast$'`. Try Enter, Shift+Enter and Ctrl+Enter with the regular send key set to Enter. Check empty and disabled drafts, missing keys, a hidden editor with a file selected and an inactive modem. Verify newlines separately in the GUI. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 318. One GUI application across backends · changes

- [`ed411c26` → `924bd036`][d318a] Introduce a common GUI interface with one working backend.
- [`7150a534` → `88ad0dd2`][d318b] Add Rev and correct its rendering and input behavior.
- [`88ad0dd2` → `cc31c126`][d318c] Move application state and presentation into the shared layer.
- [`cc31c126` → `7d50406f`][d318d] Finish the migration through platform services, control handling and bitmap transfer.

#### 319. Portable Linux and Windows distribution · changes

- [`cefdd251` → `5476343a`][d319a] Simplify the build entry points and check local dependencies.
- [`a46813bf` → `f3a1173f`][d319b] Export the source SDK and test an offline, relocatable installation.
- [`265a969d` → `4f98d674`][d319c] Assemble portable releases for both backends and the supported targets.
- [`9c83f5ec` → `c0f3ca9e`][d319d] Provide the SDK used for the binary releases.

#### 320. Dimming the QR Code across consoles · changes

- [`376f2714` → `9abf8bd9`][d320a] Start 1. Run `ctest -R '^(qr|gui_native_policy)$'`. In the GUI edit text while dimmed and off, then restore Normal and compare the encoded modules.
- [`0a7956f2` → `a7ab925d`][d320b] Start 2. Run `ctest -R '^(gui_application|gui_fast|gui_layout)$'`. Check the Fast preview’s four choices and independence from the original setting.
- [`1be5254e` → `9324f687`][d320c] Start 3. Run `test_gui_matrix` and `test_gui_layout`. Compare all four levels and switch between text, raw bits and Developer mode. Check for stale text.
- [`11421d64` → `cdfea8ab`][d320d] Start 4. Check the larger preview and dropdowns at the minimum window size. Continue through the next correction on this same task.
- [`befa4666` → `1c4e9678`][d320e] Finish start 4. Run `test_gui_matrix --eme-controls` and `test_gui_layout`. Leave Console, try to change its hidden controls, then return. Check the previous brightness is intact.

#### 321. Making repeatable CQ drafts distinct · changes

- [`0784b10e` → `45fcda38`][d321a] Carry the station and repeat request in the message itself.
- [`45fcda38` → `03c5708f`][d321b] Distinguish repeatable messages and preserve an existing draft.

[diff317]: https://github.com/mirage335-colossus/pumpModem/compare/ae06e105bfa4d7f46e8d6dda9fa4c67ae415727b...6f4356985d025c3330648f73ea3b50a261b1f42a
[diff318]: https://github.com/mirage335-colossus/pumpModem/compare/ed411c26ad354f88802d367ab2224c2c7e2c4110...7d50406f911e368448d43b826fa67f8c9f269f6d
[d318a]: https://github.com/mirage335-colossus/pumpModem/compare/ed411c26ad354f88802d367ab2224c2c7e2c4110...924bd03608ed997212dbf683b756e827d78c1cba
[d318b]: https://github.com/mirage335-colossus/pumpModem/compare/7150a5340661ee7659f74520620a63a67e320b94...88ad0dd2de0868896b8561be207663caed71cacf
[d318c]: https://github.com/mirage335-colossus/pumpModem/compare/88ad0dd2de0868896b8561be207663caed71cacf...cc31c1260deda03a11c14e6894125c9d35f5bd8d
[d318d]: https://github.com/mirage335-colossus/pumpModem/compare/cc31c1260deda03a11c14e6894125c9d35f5bd8d...7d50406f911e368448d43b826fa67f8c9f269f6d
[diff319]: https://github.com/mirage335-colossus/pumpModem/compare/cefdd251f367d1d9fbbb64700c3a7becbdbcedf6...c0f3ca9e9193560deccb5047e34661083290f367
[d319a]: https://github.com/mirage335-colossus/pumpModem/compare/cefdd251f367d1d9fbbb64700c3a7becbdbcedf6...5476343ad0d8cb5f2c0fb6d8d68ad1f166ddb0f4
[d319b]: https://github.com/mirage335-colossus/pumpModem/compare/a46813bffd64d1bd08d7d8f450fab04e7f418cde...f3a1173fd1c1e86e8017275846d9ee09df781e81
[d319c]: https://github.com/mirage335-colossus/pumpModem/compare/265a969d687aaa8da2e7fe09487aa82d65ed7964...4f98d674995857de2586c2d3fa7b979341220d32
[d319d]: https://github.com/mirage335-colossus/pumpModem/compare/9c83f5ec4ec9671931ffeb8069c5502c004ab495...c0f3ca9e9193560deccb5047e34661083290f367
[diff320]: https://github.com/mirage335-colossus/pumpModem/compare/376f2714b480b273b9ed6e7e09734ed701f0099b...1c4e9678f49235e411cce815978eae8c338d0f32
[d320a]: https://github.com/mirage335-colossus/pumpModem/compare/376f2714b480b273b9ed6e7e09734ed701f0099b...9abf8bd946c381bb2b5d6f9614e44f696095f7c5
[d320b]: https://github.com/mirage335-colossus/pumpModem/compare/0a7956f286ac550984a8a899393bf3db42965168...a7ab925dc0406d15b68dab8e5f9adf177dee2338
[d320c]: https://github.com/mirage335-colossus/pumpModem/compare/1be5254e6fdc29f963e8d69360f2b76f96797cb6...9324f68752952331ca85ee09e51c344385d4d2b1
[d320d]: https://github.com/mirage335-colossus/pumpModem/compare/11421d643567dcd8a0a411eaf9fb6c586a24b3b3...cdfea8ab2f83d20b69b3e55749ea850eef981c4c
[d320e]: https://github.com/mirage335-colossus/pumpModem/compare/befa4666d4890b04f03c6cc6bfb93ec70d95a8cd...1c4e9678f49235e411cce815978eae8c338d0f32
[diff321]: https://github.com/mirage335-colossus/pumpModem/compare/0784b10e28d574ea4edc0bec21f87d57c634c7ba...03c5708f7fa1006aded525d9dc128398f3985b48
[d321a]: https://github.com/mirage335-colossus/pumpModem/compare/0784b10e28d574ea4edc0bec21f87d57c634c7ba...45fcda38b241a6fc736003520a42ea3b846cec8b
[d321b]: https://github.com/mirage335-colossus/pumpModem/compare/45fcda38b241a6fc736003520a42ea3b846cec8b...03c5708f7fa1006aded525d9dc128398f3985b48
[diff322]: https://github.com/mirage335-colossus/pumpModem/compare/fd359f0a6f1d686274a0a398ad77ede364eebfac...6f641418fb8def3d6d3bbc5a5345516fbcdf2b0f
