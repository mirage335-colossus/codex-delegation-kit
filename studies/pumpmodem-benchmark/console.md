# pumpModem benchmark · Matrix Console

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 86. Editing the bits to send

> The proposed transmitter bits should be editable. Sending an arbitrary set
> of raw bits should be possible.
>
> The message format dropdown should not be necessary. A trailing - or
> similar intuitive mark on the label for the message text or transmit bits
> should subtly indicate which will be sent.

## 87. Looking closely at a received message

> Selecting a message on the received signal browser should scroll the
> visualization plot to the latter decoded tones of that message, and
> scrolling the visualization plots across messages should also select the
> appropriate messages.
>
> During scrolling, all visualization plots, related diagnostics, and
> received messages browsing, etc, should all be scrolling to present the
> same time and same event together.
>
> Ctrl+Scroll should zoom the visualization plots, etc. A few seconds after
> clicking a message in the browser, the visualization plots should resume
> scrolling real-time.

## 88. Changing the link while using the console

> These supposed Link planner settings - TX power, path loss, noise, extra
> margin, oscillator models, spread declaration, shift frequency, etc, should
> be on the console page, at the top.
>
> The 'Apply link settings' button seems superfluous. The settings should be
> applied as entered in the dropdowns, editable fields, etc. A text indicator
> to the effect of 'applying, accepted, rejected' in that area of the GUI
> would be more helpful.
>
> The 'applying' message should always show at least briefly after a change
> is made. The Transmit message and Run simulation buttons seem duplicative.
> One button should suffice.

## 89. How long does one letter take?

> For characters that should compress well, strangely long transmit times
> seem required. The character 't' is suggested to take 20.5s transmit time,
> 20bits transmission, despite compressing to '010', which in the binary
> editor, is definitely shorter.

## 90. Declaring the oscillator environment

> The oscillator models are explicitly named, and oscillator drift is
> extremely well researched. The user should not be distracted in the midst
> of operational use with determining a plausible slew for themselves, least
> of all in Hz/s.
>
> The oscillator environment dropdown should be Developer mode only. Baseband
> oscillator and shift oscillator may need separate oscillator environment
> models. If an IC-7100 is used then obviously a 100ppm error will not be
> dominant.
>
> Please add presets for Acoustic and HF. Both should use Auto for the
> oscillator environments.

## 91. Reading weak tones alongside strong ones

> The FSK tones on the waterfall seem unintuitively bright. The waterfall
> replay does not seem to present the signal level very consistently. It is
> desirable to clearly see the tones in the noise floor relative to the noise
> floor.
>
> A simulated 'the quick brown fox jumps over the lazy dog lorem ipsum'
> transmission for the acoustic profile does not look good on the waterfall
> plot. 1W, 4.21dB loss, -73.5dBm/Hz noise, 20dB margin, Acoustic Worst, no
> shift. It is still important weak-signal HF cases, in real time, clearly
> show both tones and the noise floor.
>
> Intuitively, I would expect the waterfall plot would need to be adaptive in
> real-time.

## 92. Which controls belong in the link panel?

> The presets are usually user options. The Link command text box to quickly
> load and unload settings, is not.
>
> If Developer mode is unchecked, then instead of Link command, the usual QR
> Code may be more useful there instead. For the sake of screen real estate,
> the Normal/Dim/Dark/Off dropdown may be placed above the presets, also to
> the right.

## 93. Choosing a channel for overlapping transmissions

> The CDMA channels have been given something of a misnomer. There is no
> orthogonality, and multiple-access-interference is absolute.
>
> These should be renamed FEC Channels. The tooltip should additionally state
> that SNR will degrade far more rapidly with overlapping frequency use due
> to competing FSK tones directly reducing quiet vs active tone energy and
> being indistinguishable before error correction.
>
> There are no deployed instances of Data Pump at this time, the
> '--cdma-channel' command line flag can be removed.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 86 | [`aa6bcc47` → `bb58e7e3`][diff86] | `test_gui_matrix` and `test_matrix_wire_vectors`. Switch between text and raw bits. Check the active draft, invalid input, a nine-bit entry, its displayed padding and the exact received bits. |
| 87 | [`5880244f` → `19b06bed`][diff87] | `test_gui_matrix`. Seek to a message, scroll through quiet into another message and zoom around a tone. Check the browser, scope, waterfall and phase plot agree, then return to live. Try a message whose samples have expired. |
| 88 | [`3d5de84d` → `e381e6e1`][diff88] | `test_gui_matrix`, `test_gui_layout` and `test_gui_launch_command`. Edit a field and load a command. Check immediate feedback, retention of the last accepted settings on rejection, and that the action follows the selected operation. |
| 89 | [`e381e6e1` → `be253dbd`][diff89] | `test_matrix_wire_vectors` and `test_gui_matrix`. Fit “t” in one DATA word, account for quiet separately and recover it from audio. Try trailing spaces, raw bits, truncated text and an entire extra word of padding. |
| 90 | [`e6fb5d9d` → `8730cfbb`][diff90] | `test_gui_matrix`, `test_gui_launch_command` and `test_matrix_simulation`. Compare common and independent references. Round-trip both declarations in either order, check the modeled limits and verify the HF and Acoustic presets restore Auto with overrides hidden. |
| 91 | [`8d0685d8` → `319525c7`][diff91] | `test_gui_matrix`. Check barely visible tones in long captures and a loud acoustic replay with the same settings at both revisions. Change the input level mid-capture. The noise reference should stay readable without recoloring retained history or clipping strong bins. |
| 92 | [`1be5254e` → `9324f687`][diff92] | `test_gui_matrix` and `test_gui_layout`. Edit text, change brightness, switch to raw bits and enter Developer mode. Check that the preview follows the active draft, never shows stale text and leaves presets usable. |
| 93 | [`ecb2827e` → `26ac84db`][diff93] | `test_gui_matrix`, `test_gui_launch_command` and `test_matrix_wire_vectors`. Check the warning, numeric and named channels, command round trips, partial updates and rejection of the retired option. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 88. Changing the link while using the console · changes

- [`3d5de84d` → `5493eeda`][d88a] Move link settings and calculations to the Console.
- [`5493eeda` → `591bc8fa`][d88b] Apply edits automatically and show feedback even for immediate decisions.
- [`591bc8fa` → `e381e6e1`][d88c] Use the selected operation for the single action.

#### 90. Declaring the oscillator environment · changes

- [`e6fb5d9d` → `a9e6b166`][d90a] Use environmental slew estimates for the oscillator models.
- [`8d0685d8` → `d0d32fda`][d90b] Distinguish RF and baseband environments behind Developer mode.
- [`082f9e8b` → `1be5254e`][d90c] Introduce the Console presets, initially with a fixed oscillator environment.
- [`cdfea8ab` → `8730cfbb`][d90d] Restore automatic environments for the HF and acoustic presets.

#### 91. Reading weak tones alongside strong ones · changes

- [`8d0685d8` → `d0d32fda`][d90b] Keep weak tones visible over long waterfall intervals.
- [`d0d32fda` → `50756929`][d91b] Compare the received spectrum with the measured noise floor.
- [`9324f687` → `319525c7`][d91c] Keep the noise color while allowing for much stronger replay peaks.

[diff86]: https://github.com/mirage335-colossus/pumpModem/compare/aa6bcc479463a9e95483cce02afe81b4cc60d8fc...bb58e7e39b2a722f4d4df5f947ffb87cfae13357
[diff87]: https://github.com/mirage335-colossus/pumpModem/compare/5880244f328581d584984c073b1c8fc4f4b77ee8...19b06bed1652019ba460b02d3fc506b6542fab9c
[diff88]: https://github.com/mirage335-colossus/pumpModem/compare/3d5de84dea062091ab388a74f93e8a569ddb1bd5...e381e6e15884bee3b100ae2535c5633cfc727987
[diff89]: https://github.com/mirage335-colossus/pumpModem/compare/e381e6e15884bee3b100ae2535c5633cfc727987...be253dbdacbf5b4df21f2b1dbfe1153cd76dbaa9
[diff90]: https://github.com/mirage335-colossus/pumpModem/compare/e6fb5d9ddd24e278296d36ae1e3a09656895e69a...8730cfbb35ab0ecb1ac43f96ffab5bb8adbfcbd7
[diff91]: https://github.com/mirage335-colossus/pumpModem/compare/8d0685d83281b2106617c860161fba52485a1f63...319525c7c9470792f17a6e8c01090671b31641be
[diff92]: https://github.com/mirage335-colossus/pumpModem/compare/1be5254e6fdc29f963e8d69360f2b76f96797cb6...9324f68752952331ca85ee09e51c344385d4d2b1
[diff93]: https://github.com/mirage335-colossus/pumpModem/compare/ecb2827eed3a3a13330ed553bcf465d731e7d607...26ac84db6fec96952bb61d2a5d98ba301e9c730e
[d88a]: https://github.com/mirage335-colossus/pumpModem/compare/3d5de84dea062091ab388a74f93e8a569ddb1bd5...5493eeda3f1fbbc8c8c7be22159eb49bb5117d0e
[d88b]: https://github.com/mirage335-colossus/pumpModem/compare/5493eeda3f1fbbc8c8c7be22159eb49bb5117d0e...591bc8fab912543a5420d4003f4e3edf520d2058
[d88c]: https://github.com/mirage335-colossus/pumpModem/compare/591bc8fab912543a5420d4003f4e3edf520d2058...e381e6e15884bee3b100ae2535c5633cfc727987
[d90a]: https://github.com/mirage335-colossus/pumpModem/compare/e6fb5d9ddd24e278296d36ae1e3a09656895e69a...a9e6b166de5ec364c3f62fa7448c3748131fdd3c
[d90b]: https://github.com/mirage335-colossus/pumpModem/compare/8d0685d83281b2106617c860161fba52485a1f63...d0d32fdafb35d2a4e9bb52da6cdc998f8339e16b
[d90c]: https://github.com/mirage335-colossus/pumpModem/compare/082f9e8bed3c982d7249b53b2c120ddcb97bcd3f...1be5254e6fdc29f963e8d69360f2b76f96797cb6
[d90d]: https://github.com/mirage335-colossus/pumpModem/compare/cdfea8ab2f83d20b69b3e55749ea850eef981c4c...8730cfbb35ab0ecb1ac43f96ffab5bb8adbfcbd7
[d91b]: https://github.com/mirage335-colossus/pumpModem/compare/d0d32fdafb35d2a4e9bb52da6cdc998f8339e16b...50756929fe15b51345a310bbbe3a541c9692e9fa
[d91c]: https://github.com/mirage335-colossus/pumpModem/compare/9324f68752952331ca85ee09e51c344385d4d2b1...319525c7c9470792f17a6e8c01090671b31641be
