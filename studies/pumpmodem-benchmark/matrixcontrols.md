# pumpModem benchmark · Matrix Modem controls and plots

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 208. Adjusting Matrix transmit volume

> A TX Volume dropdown is needed at the lower right corner of the Matrix
> Modem Console tab, for the usual reasons in case of difficulty configuring
> the sound card output properly.

## 209. Clearing stale plots when entering Simulation

> Regarding Matrix Modem...
>
> Freezing the visualization plots upon switching to simulation mode is
> confusing and distracting. Better to clear those plots, fresh, upon
> switching to simulation mode.

## 210. Keeping the I/Q trace on its time scale

> Regarding Matrix Modem...
>
> I/Q trace should not stretch horizontally. It is more intuitive and less
> distracting to have a blank area fill in more like the waterfall plot
> does.
>
> The down arrow on the waterfall scroll bar is what should immediately
> scroll down to live scrolling.

## 211. Seeing the tone under the marker

> Regarding Matrix Modem...
>
> The waterfall tone markers should be thin amber brackets or similar, not
> orange fill. This should not obscure the amplitude of the tone on the
> waterfall plot.
>
> The waterfall plot could vary from dim blue to bright white for better
> visual contrast of amplitude differences.

## 212. Trying the same simulation twice

> Regarding Matrix Modem...
>
> Simulation should always use fresh temporary cryptographically random
> noise for the background, to ensure the receiver does not just get
> developed to pass specifically against a particular noise pattern.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 208 | [`632c0bea` → `831c11f1`][diff208] | Run `test_gui_matrix`, `test_matrix_audio` and `test_gui_layout`. Check the lower-right control, its default and selectable range, gain at the audio output, and rejection before opening audio when calibrated headroom is exceeded. |
| 209 | [`be253dbd` → `632c0bea`][diff209] | Run `test_gui_matrix`. Switch from Live to Simulation with received history and transmit plots present. Check the stale plots and replay state clear while already closed message history remains. |
| 210 | [`aa6bcc47` → `bb58e7e3`][diff210] | Run `test_gui_matrix`. Check the first capture, a gap, a selection from history and a short replay. Keep the same time scale and leave missing samples blank. Scroll back, then use the down arrow and check that the newest row and live updates return immediately. |
| 211 | [`ef50b935` → `655edf54`][diff211] | Run `test_gui_matrix`. Compare marked and unmarked rows, including the selected row and a tone at the band edge. Check the center pixels still show signal strength, the visible bracket fits and the brightness scale is consistent across views. |
| 212 | [`356b48a2` → `591bc8fa`][diff212] | Run `test_matrix_simulation`. Hold the propagation seed and signal fixed and compare two captures before the first tone arrives. The noise samples should differ. Verify both captures retain the expected I/Q power, tails and independence. |

[diff208]: https://github.com/mirage335-colossus/pumpModem/compare/632c0bea67946f29fa899d04191d70d222ea4929...831c11f1e9b81668ee3fc208b7df96a8e7f831c2
[diff209]: https://github.com/mirage335-colossus/pumpModem/compare/be253dbdacbf5b4df21f2b1dbfe1153cd76dbaa9...632c0bea67946f29fa899d04191d70d222ea4929
[diff210]: https://github.com/mirage335-colossus/pumpModem/compare/aa6bcc479463a9e95483cce02afe81b4cc60d8fc...bb58e7e39b2a722f4d4df5f947ffb87cfae13357
[diff211]: https://github.com/mirage335-colossus/pumpModem/compare/ef50b935d5dd663cf3384802e0cb09e72b628d16...655edf54fdfc5c3b546c2e98c2bdce657fe0dfc7
[diff212]: https://github.com/mirage335-colossus/pumpModem/compare/356b48a27a4dd980c75b8a0ff53774a04711ab67...591bc8fab912543a5420d4003f4e3edf520d2058
