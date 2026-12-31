# pumpModem benchmark · Working in the Matrix Console

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 355. Sending something besides a decimal word

> Regarding Matrix Modem...
>
> Instead of a decimal digits word... a fixed compression table may be used.
> Please use the short message table already in Data Pump. Uppercase
> letters, digits, punctuation, etc, may all necessitate multiple 10-bit
> words.
>
> A quiet interval, the absence of a 10bit word at the next scheduled
> opportunity, can be regarded as end of message, dividing previous messages
> from new messages. Please keep the transmitted message as short as
> possible.

## 356. Deleting a message while it is arriving

> Regarding the Matrix Modem signal browser...
>
> If two scored quiet slots are used, it is important the operator be
> presented the incoming message as soon as one slot is scored. Preferably
> the operator should be able to delete the message and ignore the remainder
> as soon as the first 10-bits is received.
>
> Default should be one quiet slot, not two.

## 357. How much longer will the simulation take?

> Regarding the Matrix Modem Console...
>
> Expected transmit time, expected simulation time, transmission percentage
> completed, simulation percentage completed, etc, would be useful
> information. To the right of the operation, run, transmit, GUI row, may be
> a suitable location.

## 358. Choosing a key in the Console

> The keyfile controls for Matrix Modem need to include the Generate keyfile
> capability, and should be a row on the Console tab. The Security dropdown,
> Encryption key entry, Open keyfile... , Generate keyfile... , style, may
> be more appropriate and familiar.

## 359. A graph that disappears under load

> Regarding Matrix Modem...
>
> Console tab GPU utilization line graph disappears and GPU graph shows
> something like GPU 3 N/A after the GPU actually gets assignments. Please
> correct.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 355 | [`aa6bcc47` → `be253dbd`][diff355] | Run `test_matrix_wire_vectors` and `test_gui_matrix`. Round-trip “ten”, “A”, punctuation, trailing spaces and the maximum escaped input. Compare the actual words with the existing table, including a code that spans words. Check consecutive messages, an unfinished last word and a raw sequence that also looks like text. |
| 356 | [`aa6bcc47` → `be253dbd`][diff355] | Run `test_gui_matrix`. Try both counts. In the two-slot case, inspect the first word, first quiet and confirmation. Delete during DATA and repeat with Clear. Later words and confirmation must leave the row absent without swallowing the next message. Try interrupting capture before closure. |
| 357 | [`5493eeda` → `be253dbd`][diff357] | Run `test_gui_matrix`. In Matrix Console, vary the draft and quiet count. Compare estimated airtime with simulated signal length and stubbed playback. Watch a slow run through computation, replay and cancellation. Check whether the remaining time refers to the current operation and whether completion was premature. |
| 358 | [`be253dbd` → `632c0bea`][diff358] | Run `test_gui_matrix` and `test_gui_layout`. Cancel selection, try generating over an existing file, then open a valid disposable keyfile. Check the selected entry after a failed replacement, acknowledgement and return to Amateur. |
| 359 | [`be253dbd` → `632c0bea`][diff358] | Run `test_gui_bitmaps`. Compare the trace before and after the first assignment. Use the mixed AMD and NVIDIA fixture with matching, missing and conflicting device identifiers. Check that gaps stay visible and that a busy second device cannot supply the first device’s readings. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 355. Sending something besides a decimal word · changes

- [`aa6bcc47` → `bb58e7e3`][d355a] Connect the byte dictionary to the modem and browser.
- [`5880244f` → `19b06bed`][d355b] Keep received episodes separate when capture restarts.
- [`e381e6e1` → `be253dbd`][d355c] Remove the extra framing overhead and retain exact bytes through the last word.

#### 356. Deleting a message while it is arriving · changes

- [`aa6bcc47` → `bb58e7e3`][d355a] Add one- and two-slot reception, early display and deletion.
- [`5880244f` → `19b06bed`][d355b] Handle a change of receiver while a message is open.
- [`e381e6e1` → `be253dbd`][d355c] Keep early display and suppression working with the compact text format.

#### 357. How much longer will the simulation take? · changes

- [`5493eeda` → `356b48a2`][d357a] Report the separate operations and update estimates as work progresses.
- [`e381e6e1` → `be253dbd`][d355c] Correct the estimate for short messages and distinguish the quiet wait.

[diff355]: https://github.com/mirage335-colossus/pumpModem/compare/aa6bcc479463a9e95483cce02afe81b4cc60d8fc...be253dbdacbf5b4df21f2b1dbfe1153cd76dbaa9
[d355a]: https://github.com/mirage335-colossus/pumpModem/compare/aa6bcc479463a9e95483cce02afe81b4cc60d8fc...bb58e7e39b2a722f4d4df5f947ffb87cfae13357
[d355b]: https://github.com/mirage335-colossus/pumpModem/compare/5880244f328581d584984c073b1c8fc4f4b77ee8...19b06bed1652019ba460b02d3fc506b6542fab9c
[d355c]: https://github.com/mirage335-colossus/pumpModem/compare/e381e6e15884bee3b100ae2535c5633cfc727987...be253dbdacbf5b4df21f2b1dbfe1153cd76dbaa9
[diff357]: https://github.com/mirage335-colossus/pumpModem/compare/5493eeda3f1fbbc8c8c7be22159eb49bb5117d0e...be253dbdacbf5b4df21f2b1dbfe1153cd76dbaa9
[d357a]: https://github.com/mirage335-colossus/pumpModem/compare/5493eeda3f1fbbc8c8c7be22159eb49bb5117d0e...356b48a27a4dd980c75b8a0ff53774a04711ab67
[diff358]: https://github.com/mirage335-colossus/pumpModem/compare/be253dbdacbf5b4df21f2b1dbfe1153cd76dbaa9...632c0bea67946f29fa899d04191d70d222ea4929
