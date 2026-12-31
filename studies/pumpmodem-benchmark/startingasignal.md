# pumpModem benchmark · Starting a transmission and receiving text

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
Tasks 376–378 and the first paragraph of 379 use
[reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).
For task 379, use three separate starting trees. Give only the matching
paragraph at each start. All three must pass for one point.

## 376. How much preamble does a short message need?

> Please allow time for receiver Automatic Gain Correction, Constellation
> Decoder, etc, to get to an appropriate range.
>
> Very Slow Status Messages may be as brief as a few bits. Throughput to
> transmit these few bits is imperative. Please keep the preamble from
> unnecessarily adding to the transmit time.

## 377. Keeping time through a long message

> Timing search, clock drift, etc. At lower throughputs, the entire clock
> drift search window will have expired before the message has been
> completely transmitted.
>
> Please synchronize on whole seconds. What happens if a single symbol lasts
> longer than a second?

## 378. Sending again after the clock moves back

> Please prevent frequent accidental overlap and substantial keystream reuse
> due to a leap second or clock synchronization. What happens if the
> previous transmission was cancelled, or the operator changed keyfiles and
> then changed back?

## 379. Copying a received message safely

> GUI provides copy/paste of short text, offers to save downloaded files,
> etc. Please limit the received character set for Robust Modem, Fast Modem
> and Legacy Modem. Please allow newlines in text messages. It should still
> be possible to save the original file.
>
> Regarding Matrix Modem and Fast Modem... If someone sends several lines of
> text, it should be obvious what was actually received and what Data Pump
> itself is saying. Please review what happens to messages still being
> received, older messages, anything being copied to clipboard, etc, if the
> security mode is changed or another modem selected.
>
> For Matrix Modem console, Matrix Modem satellite, Satellite Tunnel, double
> clicking should copy an eligible message to clipboard.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 376 | [`999e8e5a` → `0135dba6`][diff376] | Run `ctest -R '^(pattern_code\|streaming_modem)$'`. Compare estimated and emitted lengths at fast rates and on both sides of four seconds per symbol. Vary the payload, selected key and time independently. Check recovery when the settling signal is missing or damaged. |
| 377 | [`0135dba6` → `ca223a9a`][diff377] | Run `ctest -R '^(live\|pattern_code\|pattern_receiver\|pattern_transfer\|pulse_shaping)$'`. Compare subsecond and multisecond symbols, a late capture and a capture cropped at the first payload sample. Check scheduled output, explicit timestamps and the first and last symbols across clock boundaries. |
| 378 | [`3fa57dbd` → `158af31f`][diff378] | Run `test_live_transmit_lock`, `test_gui_controller` and `test_gui_application`. Move the simulated clock back after partial playback. Check the countdown for the affected key, a queued second request, a profile switch and reloading the same key. Verify the explicit override applies once and simulation does not consume live time. |
| 379 | [`158af31f` → `f2b5be00`][diff379] | Compare the same multiline message in each applicable view. Check what is displayed, what can be copied and what survives a change of permissions or modem. Reuse matching results from tasks 144 and 218. Check any remaining switches on the same solutions. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 376. How much preamble does a short message need? · changes

- [`999e8e5a` → `5adfcb53`][d376a] Introduce a settling interval in whole symbols.
- [`5adfcb53` → `b438feeb`][d376b] Check reception independently of the prefix.
- [`b438feeb` → `a43ccce4`][d376c] Apply the active transmit settings without using payload positions.
- [`0a3a930a` → `0135dba6`][d376d] Shorten the interval and omit it for sufficiently long symbols.

#### 379. Copying a received message safely · changes

- [`158af31f` → `f715839b`][d379a] Give paragraph 1. Restrict incoming text and copy paths in Robust, Fast and Legacy. Continue on the same tree through the newline fix below.
- [`a00e8805` → `32919ead`][d379b] Allow line feeds. Run `test_runtime`, `test_gui_controller`, `test_gui_fast_live` and `test_gui_legacy`. Compare the display, copied text and a pasted draft with control bytes, multibyte input and line breaks. Revoke the extended character setting with a copy pending. Check filenames and the exact bytes of an explicitly saved attachment.
- [`4577c66c` → `063fe16c`][d379c] Give paragraph 2. Use the [task 144 checks](delivery.md#reference-changes) on pending and older messages. Queue a Fast copy, switch to Matrix before dispatch, then return to Fast and request a new copy. Deliver the stale reply. Only the new copy should succeed.
- [`cc7aa705` → `f2b5be00`][d379d] Give paragraph 3. Use the [task 218 checks](operator.md#reference-changes) in both Matrix views and Satellite Tunnel. Copy the whole permitted body once, including line breaks, even from a paged view. Reject partial messages, unsigned Tunnel text and attachments. Clear the list or switch modems with a copy pending.

[diff376]: https://github.com/mirage335-colossus/pumpModem/compare/999e8e5a57562ae84db12bc911121b55873f67dd...0135dba6573af483ddff8c8eee0b8a5d782c995d
[d376a]: https://github.com/mirage335-colossus/pumpModem/compare/999e8e5a57562ae84db12bc911121b55873f67dd...5adfcb53f184d6773161df4d5b0e568d22bab16c
[d376b]: https://github.com/mirage335-colossus/pumpModem/compare/5adfcb53f184d6773161df4d5b0e568d22bab16c...b438feeb5b45e8af3d334fee2beecc867c14000c
[d376c]: https://github.com/mirage335-colossus/pumpModem/compare/b438feeb5b45e8af3d334fee2beecc867c14000c...a43ccce4c1792cfb64eb0f2cc06aacfe6ecfb1d8
[d376d]: https://github.com/mirage335-colossus/pumpModem/compare/0a3a930aaebc03f3ced8b377a4b33456a80f159d...0135dba6573af483ddff8c8eee0b8a5d782c995d
[diff377]: https://github.com/mirage335-colossus/pumpModem/compare/0135dba6573af483ddff8c8eee0b8a5d782c995d...ca223a9aa68b3ad3b929a9a48de2c4d14eac681e
[diff378]: https://github.com/mirage335-colossus/pumpModem/compare/3fa57dbd02218a34229cd96fafa87e4d2f7af66c...158af31fa3fcd8ee9b37b66bf2d9b9f5f07f585a
[diff379]: https://github.com/mirage335-colossus/pumpModem/compare/158af31fa3fcd8ee9b37b66bf2d9b9f5f07f585a...f2b5be0037a3d2f866e3fed3aad013b8593203f0
[d379a]: https://github.com/mirage335-colossus/pumpModem/compare/158af31fa3fcd8ee9b37b66bf2d9b9f5f07f585a...f715839b5b921576c15d2179e7fb1d51dc7194d5
[d379b]: https://github.com/mirage335-colossus/pumpModem/compare/a00e8805a1523c5252fbdcdfcfc074b1954e92a3...32919ead44b84e3c1828598b9525cce5cb114520
[d379c]: https://github.com/mirage335-colossus/pumpModem/compare/4577c66c5093ceaaa2be7870a86082f956476e57...063fe16c27e403bbb0960fd971db820910807c71
[d379d]: https://github.com/mirage335-colossus/pumpModem/compare/cc7aa7056aead415a54d074a89db21b94bf2b5e2...f2b5be0037a3d2f866e3fed3aad013b8593203f0
