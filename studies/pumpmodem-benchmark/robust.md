# pumpModem benchmark · Robust Modem controls

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 191. Keeping the three-carrier modem

> It's time to eliminate old unnecessary unhelpful features. This is to
> speed up compile, reduce compile memory requirements, eliminate code that
> AI development agents might have to navigate or read through, as well as
> to drastically shorten CI.
>
> The previous single-carrier Robust Modem will no longer be used for any
> purpose. Previous implementations of triple Robust Modem and Helper
> Carrier must be removed. Only the latest, best tested implementation
> should remain.
>
> Please retain interesting receiver techniques, strategies, approaches,
> etc, for triple Robust Modem. Any remaining code for simultaneous
> multi-key or multi-frequency reception must be removed. The basic
> dropdown, widgets, tabs, etc, functionality should not be removed. It will
> be reconnected to the new replacement triple Robust Modem backend.
>
> Please prominently document that all number crunching intensive testing
> for Robust Modem from now on must follow the best practices demonstrated
> as hierarchical abbreviated testing. Remove the old performance tests and
> calibration, etc.

## 192. Retire receiver controls that no longer apply

> Please remove the pattern/tone dropdown. This will never again be anything
> other than the well chosen defaults.
>
> Short/long RX targets, long target SNR. Only one triple Robust Modem
> receiver at a time will be run from now on.
>
> Helper Carrier Frequency. This will always be at the default from now on,
> with the two high/low pilot tones and the separate auxiliary tone.

## 193. Showing the loaded keyfile

> Please, for Robust Modem, remove the keyfile name row, as this wastes an
> entire GUI row of screen real estate. Instead if a keyfile is loaded, show
> this as an appended text to the greyed out dropdown option as 'Keep
> current keys - filename'.
>
> Please, for Fast Modem, similarly change the Encryption key entry dropdown
> to show the filename as in 'Default - /tmp/demoKey', and remove the
> encryption keyfile filename GUI row.

## 194. Connect Robust Modem to the GUI

> Please connect the triple Robust Modem to the GUI features.
>
> Encryption, both without a key and with a keyfile or AMATEUR keyset.
> Helper Carrier Transmit Power, Helper Carrier Ratio Limit, Helper Carrier
> Callsign, Transmit Power, Path loss, Clock sync / Region / Offset / Audio
> error, Base Oscillator, Shift Oscillator, Doppler/delay spread, additional
> frequency selective amplitude modulation, Margin, Additional Symbols,
> Spreading, FHSS, Symbol burst, Random extra, Rate, Shift, Simulation.
>
> Waterfall, Waveform, Receiver input I/Q, Pattern evidence, Pattern steps.
> Audio device, Left mono, etc, Live/duplex, TX volume, Exclusive, Target
> SNR, Error correction.
>
> Transmit, Cancel TX, Transmit noise, Helper-only transmission, Force next
> transmission. Use the existing configured-calendar receiver first.
> Preserve standalone native operation.

## 195. Minimum spacing at ten hertz

> Please change triple Robust Modem defaults to Rate 10Hz, Additional
> symbols Interleave, 10x Spreading, minimum carrier spacing 31.25Hz.
>
> Please add these alternative minimum carrier spacings to the relevant
> dropdown for triple Robust Modem.
>
> 6.25Hz, 18.75Hz, 31.25Hz, 62.50Hz.

## 196. Choosing the baseband carrier

> All rates for triple Robust Modem should now have dropdown carrier
> frequency recommendations of only half the rate in Hz (eg. 1Hz rate, 0.5Hz
> baseband carrier), a default higher frequency of either 1725Hz or a higher
> frequency sufficient to keep the lower bandwidth edge at the acceptable
> limit, as well as, if Helper Carrier is enabled and these frequencies are
> acceptable, also 1525Hz, 1575Hz, 1775Hz.
>
> Without Helper Carrier the limit is 375Hz. With Helper Carrier it is
> 1400Hz. Prefer to, if sufficient, raise the higher default to 1775Hz with
> Helper. Otherwise round upward to the smallest multiple of 5Hz that works.
> The half-rate preset is exempt from the audio recommendation floor.
>
> Please calculate the recommendations. Shift oscillator changes, etc,
> should cause them to be recalculated, and the currently selected carrier
> frequency to move to the same baseband equivalent, including a valid
> custom value, or if that is somehow not valid, to the default recommended
> carrier frequency.

## 197. A useful transmit-generation view

> The TX generation scope is now obsolete, broken, and mostly unnecessary
> anyway. Remove the pattern keystream, pattern bitstream and transmitted
> pattern bitstream rows. Display the current '0' and '1' frame patterns as
> hex, since there are separate patterns and this helps show their
> complexity. Keep the FHSS keystream, which is useful for checking the
> hops. Remove the 'Added Symbols' display and all DSSS rows from the scope.
> 'Hex, auto-hide' should hide the scope when not transmitting, and 'None'
> should always hide it. Please improve.

## 198. Sane Robust setup defaults

> Seems the Robust setup needs sane defaults, so the triple Robust Modem
> will be usable as expected for the end-user.
>
> 'Configure the shared UTC calendar before Robust live operation.' The
> recipient can't know what to set this to before communications have been
> established by sending a message. Such manual steps should not be
> necessary.
>
> What is this dBFS audio? The target SNR would seem like the only
> reasonable configuration option. 'Robust receive band exceeds the selected
> device passband'. 'Robust audio has a strong narrow tone'. The live
> loopback cable is plugged in, but as seen on the waterfall plot for other
> modems, the audio input is silent, very low and flat noise floor.
>
> The first send reserving two fully observable quiet slots before DATA
> seems very excessive. A minute of waiting to transmit or waiting for the
> completed message seems reasonable.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 191 | [`357a5097` → `64f7feb6`][diff191] | Compare build targets, CI jobs, documentation and shipped sources for retired paths. Run `ctest -R '^(triad_abbreviated\|triad_v3_source\|triad_helper_burst\|gui_layout\|gui_native_policy)$'` after building the selected tests. Preserve the current waveform, Helper Carrier, GUI controls and useful receiver findings. |
| 192 | [`e9f77aea` → `3b00f5ea`][diff192] | Run `test_gui_native` and `test_gui_launch_command`. The obsolete receiver and frequency controls should be absent while the single receiver and Helper defaults remain usable. |
| 193 | [`e9f77aea` → `3b00f5ea`][diff192] | Run `test_gui_fast` and `test_gui_layout`. Load and replace a temporary keyfile. Check the disabled Robust entry uses the basename and the Fast default uses the path. Check both menus with no keyfile and both layouts at their minimum size. |
| 194 | [`3b00f5ea` → `1c58507a`][diff194] | Run `test_gui_native`, `test_gui_robust_live`, `test_gui_launch_command` and `test_gui_layout`. Check that the simulated and live paths use the selected settings. Exercise each transmission action, cancellation, plots and duplex audio in a standalone build. |
| 195 | [`7cdcbe60` → `8c73d449`][diff195] | Run `test_gui_fast`, `test_gui_native` and `test_gui_launch_command`. Verify startup settings and all four additional spacings. Save and reload each choice. Check partial settings inherit the defaults and an explicitly unspread launch stays unspread. |
| 196 | [`d3482db2` → `e0e48f33`][diff196] | Run `test_gui_robust_live --carrier-band`. Vary spreading, tuning, Helper power, rate and passband. Verify both floors, the special half-rate choice, rounding and fallback. Compare custom baseband tuning before and after a shift. Check the same choices in `tests/test_web_worker.py` with the native worker. |
| 197 | [`9a1c5b91` → `a5087c50`][diff197] | Run `test_gui_native`, `test_gui_layout` and `test_gui_robust_live`. Check the displayed bit patterns and FHSS keystream, removal of the obsolete rows, and scope visibility while transmitting and idle. |
| 198 | [`c4fb635b` → `12514db6`][diff198] | Run `test_gui_robust_live` with `--automatic-calendar`, `--passband` and `--automatic-noise`. Try two fresh instances, a quiet cable and a genuine interfering tone. Check start and finish times at slow rates. Cancel during setup and retry. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 191. Keeping the three-carrier modem · changes

- [`357a5097` → `419e6bae`][d191a] Retain the current three-carrier and Helper code while removing obsolete implementations and test infrastructure.
- [`419e6bae` → `64f7feb6`][d191b] Document which research and abbreviated checks to maintain.

#### 198. Sane Robust setup defaults · changes

- [`c4fb635b` → `cd690fb8`][d198a] Choose a common calendar, suitable sample rate, input level and quiet intervals automatically.
- [`cd690fb8` → `12514db6`][d198b] Distinguish a quiet connected input from a strong tone and allow cancellation during setup.

[diff191]: https://github.com/mirage335-colossus/pumpModem/compare/357a50970a0c6214eeaade7c5704bbc39abd4b79...64f7feb6f298ba844f45ecbf1c57f02219158d16
[d191a]: https://github.com/mirage335-colossus/pumpModem/compare/357a50970a0c6214eeaade7c5704bbc39abd4b79...419e6bae8c4fe3b0f59be23a6dfb3b69fbaed80e
[d191b]: https://github.com/mirage335-colossus/pumpModem/compare/419e6bae8c4fe3b0f59be23a6dfb3b69fbaed80e...64f7feb6f298ba844f45ecbf1c57f02219158d16
[diff192]: https://github.com/mirage335-colossus/pumpModem/compare/e9f77aea261b840bf50938c59ba4a0e3dbf3aa8e...3b00f5ea001e2fb3afc7d38225c3a3f30c406a04
[diff194]: https://github.com/mirage335-colossus/pumpModem/compare/3b00f5ea001e2fb3afc7d38225c3a3f30c406a04...1c58507a5178c7700cd15d0fcdd05a0091c6dba9
[diff195]: https://github.com/mirage335-colossus/pumpModem/compare/7cdcbe60d401ebfe3f3a935cb399cb2493f17594...8c73d4495e7d588018fda8411a8ccd3aec53a33f
[diff196]: https://github.com/mirage335-colossus/pumpModem/compare/d3482db2a029e40ee5a4b6b39e9e61ee1218e1a4...e0e48f336ad972e89f3a5d89b7725410ccc62a9d
[diff197]: https://github.com/mirage335-colossus/pumpModem/compare/9a1c5b916409e6099af51cf21deb71a4c363311a...a5087c50aa3090bafa4e3cba1e8f793fde8fc3d7
[diff198]: https://github.com/mirage335-colossus/pumpModem/compare/c4fb635bca83c72c794bd3637ce6ee591ac1b0af...12514db61c5c88a490cfa2bd980e18066bf10ac3
[d198a]: https://github.com/mirage335-colossus/pumpModem/compare/c4fb635bca83c72c794bd3637ce6ee591ac1b0af...cd690fb88a5067fa1a28e7dac66733894c0aefd5
[d198b]: https://github.com/mirage335-colossus/pumpModem/compare/cd690fb88a5067fa1a28e7dac66733894c0aefd5...12514db61c5c88a490cfa2bd980e18066bf10ac3
