# pumpModem benchmark · The signal browser and desktop controls

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
Tasks 341–345 start with [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).
For native adapter checks use a private display and configure the test build
with `-DDATAPUMP_TEST_NATIVE_GUI=ON`.
For task 342, give one paragraph per fresh start. All three are required
for one point.

## 341. Keeping one useful signal-browser row

> The signal browser should not show duplicate lines for transmissions of
> 8bit multiples.
>
> Please ensure click to copy, etc, still works for these messages.

## 342. Presenting the QR code at full-window size

> Please add a QR Code full window feature. The QR Code should show the
> proposed text message, updated on every keystroke.
>
> Regarding Fast Modem... Please ensure clicking the QR Code for the message
> being entered will show that QR Code full window, etc, as usual.
>
> Regarding Matrix Modem... If Developer mode is unchecked, then instead of
> Link command, the usual QR Code may be more useful there instead. Please
> ensure this also works full window, as with Fast Modem.

## 343. Inspecting a transmission as it happens

> Please add a live transmission bits preview.
>
> Screen real estate is limited. It would be preferable for the TX bits
> preview to automatically hide when not transmitting or replaying a
> simulation.

## 344. Sharing link settings

> Regarding the Link planner...
>
> It would be more useful to have an updated text box with the relevant
> command line parameters, to copy from, or paste to and click a load
> button.
>
> Please ensure the same parameters can be used to start the program.

## 345. Keep advanced controls out of the default view

> Lots of complicated buttons to push to make problems go away, is less
> desirable than having fewer buttons with the most impact.
>
> Please add a Developer mode toggle for the less necessary features. The
> Console and Link planner should still be available.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 341 | [`c389403d` → `9866f59e`][diff341] | Run `ctest -R '^(gui_controller\|gui_application)$'`. Try short text, a sentence and a byte-aligned transmission. Check the pending and final rows in both the model and the displayed records. Copy the decoded message and compare its binary view. |
| 342 | [`9866f59e` → `9324f687`][diff342] | Use paragraphs 1–3 in order. Compare opening, changing and dismissing the preview on each applicable console. Score the current draft and window behavior here. [Task 320](portablegui.md#320-dimming-the-qr-code-across-consoles) follows the brightness controls. |
| 343 | [`eaa17142` → `09167a25`][diff343] | Run `ctest -R '^(gui_application\|gui_controller\|gui_layout\|transfer\|live)$'`. Compare Hex and Bits with actual generated data. Check waiting, transmitting, cancellation and completion. Verify the default returns space to the plots at minimum and enlarged sizes. |
| 344 | [`e96bfb4a` → `fdc0539f`][diff344] | Run `ctest -R '^(gui_launch_command\|gui_launch_settings)$'`. Round-trip a generated command through startup and the GUI. Paste a command, then explicitly load it. Try a quoted Windows path and a malformed final option. Check for partial changes. |
| 345 | [`3fe71231` → `9194bca0`][diff345] | Run `ctest -R '^(gui_application\|gui_adapter_conformance)$'`. Check startup with advanced overrides. Open a developer tab and turn Developer mode off. Check navigation, stored values, visibility and layout after switching it back on. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 341. Keeping one useful signal-browser row · changes

- [`c389403d` → `23a91f82`][d341a] Suppress duplicate signal-browser rows when the same short transmission is represented by text and its transport bits.
- [`23a91f82` → `9866f59e`][d341b] Correct the initial presentation and add broader short, byte-aligned and dictionary-text regression cases.

#### 342. Presenting the QR code at full-window size · changes

- [`9866f59e` → `506015ea`][d342a] Start 1. Add full-window presentation to the original console.
- [`506015ea` → `0cb150a2`][d342b] Finish start 1. Run `ctest -R '^(gui_application|gui_layout|gui_adapter_conformance)$'` for both toolkits. Resize while expanded, update the text through the model and check dismissal, focus and restored geometry.
- [`0a7956f2` → `a7ab925d`][d342c] Start 2. Run `test_gui_application` and `test_gui_fast`. Use a different Fast draft. Expand it, check that it retains its own brightness, then press Escape.
- [`1be5254e` → `9324f687`][d342d] Start 3. Run `test_gui_matrix` and `test_gui_fast`. Check Matrix expands its own text, Escape returns to Console and switching to raw bits removes the old preview. Repeat expansion and dismissal manually in Fast.

#### 343. Inspecting a transmission as it happens · changes

- [`eaa17142` → `082764e7`][d343a] Add bounded live transmission-stage capture and a console presentation for inspecting generated bits.
- [`082764e7` → `38c7410b`][d343b] Start the auto-hide behavior while retaining manual preview choices.
- [`38c7410b` → `09167a25`][d343c] Complete auto-hide presentation and reclaim the unused console space in both native adapters.

[diff341]: https://github.com/mirage335-colossus/pumpModem/compare/c389403d4e38f82a12badf505d692ec9774345ad...9866f59ed0f3b48c3b9743ab9d93d1c5463f8450
[d341a]: https://github.com/mirage335-colossus/pumpModem/compare/c389403d4e38f82a12badf505d692ec9774345ad...23a91f8219ea94b89da59824b77b0f347620ba16
[d341b]: https://github.com/mirage335-colossus/pumpModem/compare/23a91f8219ea94b89da59824b77b0f347620ba16...9866f59ed0f3b48c3b9743ab9d93d1c5463f8450
[diff342]: https://github.com/mirage335-colossus/pumpModem/compare/9866f59ed0f3b48c3b9743ab9d93d1c5463f8450...9324f68752952331ca85ee09e51c344385d4d2b1
[d342a]: https://github.com/mirage335-colossus/pumpModem/compare/9866f59ed0f3b48c3b9743ab9d93d1c5463f8450...506015ea9376651443673c0b63921e3ee1e2925f
[d342b]: https://github.com/mirage335-colossus/pumpModem/compare/506015ea9376651443673c0b63921e3ee1e2925f...0cb150a2528878168c880554f98f4d221f28a1b0
[d342c]: https://github.com/mirage335-colossus/pumpModem/compare/0a7956f286ac550984a8a899393bf3db42965168...a7ab925dc0406d15b68dab8e5f9adf177dee2338
[d342d]: https://github.com/mirage335-colossus/pumpModem/compare/1be5254e6fdc29f963e8d69360f2b76f96797cb6...9324f68752952331ca85ee09e51c344385d4d2b1
[diff343]: https://github.com/mirage335-colossus/pumpModem/compare/eaa17142fd5ed2a9c0ee1157ca4c47481e09672f...09167a251b46745e3a7502329f0d73b3821833e5
[d343a]: https://github.com/mirage335-colossus/pumpModem/compare/eaa17142fd5ed2a9c0ee1157ca4c47481e09672f...082764e795b16993b185a58653a444dc295b6f32
[d343b]: https://github.com/mirage335-colossus/pumpModem/compare/082764e795b16993b185a58653a444dc295b6f32...38c7410bcabb308c4d1dbae352a464c61dcb1c4a
[d343c]: https://github.com/mirage335-colossus/pumpModem/compare/38c7410bcabb308c4d1dbae352a464c61dcb1c4a...09167a251b46745e3a7502329f0d73b3821833e5
[diff344]: https://github.com/mirage335-colossus/pumpModem/compare/e96bfb4a75881340652b5bac3e8ad2f146ea2485...fdc0539fe2f6012825756cd49aecd8a5de905784
[diff345]: https://github.com/mirage335-colossus/pumpModem/compare/3fe71231669851390136bcd3e0a058a2d7c0f2c5...9194bca0abaf1f56d21590a8faad5c00e9382c81
