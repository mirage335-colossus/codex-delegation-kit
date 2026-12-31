# pumpModem benchmark · Messages and attachments

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 142. Beyond a few words

> If a private keyfile is used, then Matrix Modem should be able to transmit
> and receive longer messages, attached files, etc.
>
> Short binary messages are not attachments, and need no header. Attachments
> can have filename. Beyond that, no other information, especially not
> length, is needed.
>
> Matrix Modem should run xz compression on attached files, compress
> maximally, and after receiving the file, check, marking corrupted. Saving
> the file should decompress, undoing that xz layer. Sending '.xz' files
> should be transparent to this process.
>
> Shellcode mode should be greyed out and unchecked if security is the public
> amateur key.

## 143. An intact file with an unusable name

> For Matrix Modem and Fast Modem...
>
> Filename 'matrix-received.bin', etc, is not really desirable. Subject to
> filename length and character set limitations, the original attached
> filename would be more useful.
>
> If the file has been received intact, it should still be possible to save
> the file even if there is something wrong with just the filename. It
> shouldn't turn into a text message, etc. Please consider what happens with
> filenames such as 'NUL.txt' on Windows as well.

## 144. Received text beside diagnostics

> The sensitivity of Matrix Modem is such that other computers could put
> receivable content onto power line noise, acoustically into the room, etc.
> It is necessary to err on the side of safety for what message content is
> displayed.
>
> If someone sends several lines of text, it should be obvious what was
> actually received and what Data Pump itself is saying. This applies to
> Fast Modem as well.
>
> Please diligently review and improve, including what happens to messages
> still being received, older messages, anything being copied to clipboard,
> etc, if the security mode is changed.

## 145. Switching back to text

> For Matrix Modem...
>
> The placement of the 'Attach file...' button is awkward without the
> corresponding adjacent 'Use text' button visible. Those buttons should be
> always visible. A '+', or checkmark, as in 'Use text +', should indicate
> confirmation text or bits are in use. Tooltip should mention Attach file
> being unavailable without private encryption key.
>
> Tabs... Matrix Modem, Matrix Simulation, Matrix Processing, Matrix
> Transmission, Test Suites, should be hidden unless Developer mode is
> checked. Matrix FHSS tab should be hidden unless FHSS is configured on the
> Console tab to a list based FHSS.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 142 | [`26ac84db` → `5bcb35dc`][diff142] | Run `test_gui_matrix` with `--private-message` and `--private-long-replay`, `test_matrix_audio --private-long` and `test_matrix_wire_vectors`. Check long text, short bits, empty and already compressed files, an interrupted transfer and corruption. Only intact files should save with their original bytes. Recheck the public-key limits. |
| 143 | [`5bcb35dc` → `4577c66c`][diff143] | Run `test_attachment`, `test_fast_attachment`, `test_gui_matrix --private-message` and `test_matrix_wire_vectors`. In both modems preserve valid names and exact file bytes. Try path separators, Windows device names and non-ASCII bytes. The reference uses `received.bin` for unsafe names. Incomplete markers and names exceeding 255 bytes must leave the original message intact as text. |
| 144 | [`4577c66c` → `063fe16c`][diff144] | Run `test_gui_matrix`, `test_gui_fast_live`, `test_gui_native` and `test_gui_services`. Send multiline text resembling a status update. Check pending and completed rows, details and history for false diagnostics. Preserve allowed line breaks in the message and the original bytes. Tighten permissions during a clipboard operation and verify stale replies cannot restore withdrawn content. |
| 145 | [`563073e8` → `f85eca35`][diff145] | Run `test_gui_layout`, `test_gui_matrix` and `test_gui_matrix --private-message`. Switch between bits, text and attachments. Check draft retention, the active indication and the restriction on attaching files. Turn off Developer mode or change hopping while viewing a tab that will disappear. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 142. Beyond a few words · changes

- [`26ac84db` → `e6c1f34d`][d142a] Extend Matrix transmission and reception to long messages and attachments with a private keyfile.
- [`e6c1f34d` → `5bcb35dc`][d142b] Finish attachment framing, compression, corruption checks and restoration on save.

[diff142]: https://github.com/mirage335-colossus/pumpModem/compare/26ac84db6fec96952bb61d2a5d98ba301e9c730e...5bcb35dc9bfadd9b4ffc5be87d6ac9051834a685
[diff143]: https://github.com/mirage335-colossus/pumpModem/compare/5bcb35dc9bfadd9b4ffc5be87d6ac9051834a685...4577c66c5093ceaaa2be7870a86082f956476e57
[diff144]: https://github.com/mirage335-colossus/pumpModem/compare/4577c66c5093ceaaa2be7870a86082f956476e57...063fe16c27e403bbb0960fd971db820910807c71
[diff145]: https://github.com/mirage335-colossus/pumpModem/compare/563073e87ee7fb47aa35d8e8ea5a071052942721...f85eca35ac53a30b32234a941e651e19489878a0
[d142a]: https://github.com/mirage335-colossus/pumpModem/compare/26ac84db6fec96952bb61d2a5d98ba301e9c730e...e6c1f34def238224ce367bc63eaab6b29ebeaa69
[d142b]: https://github.com/mirage335-colossus/pumpModem/compare/e6c1f34def238224ce367bc63eaab6b29ebeaa69...5bcb35dc9bfadd9b4ffc5be87d6ac9051834a685
