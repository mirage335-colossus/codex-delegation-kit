# pumpModem benchmark · Fast Modem signals and controls

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 363. A greyed out choice stays grey

> Regarding Fast Modem...
>
> Configuring a dropdown such as OFDM force disable should not require
> changing the channel profile to refresh the GUI to allow selection of
> another option that was greyed out. Returning to Auto should undo the
> effects of force disable.
>
> Also, FSK 'parallel groups' is not a distinct constellation and should not
> be shown as such in the GUI.

## 364. Using the upper end of the audio band

> Regarding Speakers / microphone - short...
>
> Yes, laptop speakers, microphones, acoustics, etc, tend to become much
> less accurate above 8kHz, but the better solution may be still making some
> use of such spectrum. Were either one or the other frequency range much
> more severely affected, there might be negligible, insufficient parity, or
> the data might be absent.
>
> Speakers / microphone should use 500 Hz to 18 kHz.

## 365. A longer room echo

> Regarding Fast Modem...
>
> Please add a declared spread dropdown option "Acoustic worst 0.5Hz 35ms",
> and appropriate implementation. This should be near the top of the list,
> after the 'None 0Hz 0ms' option.
>
> Please ensure Speakers / mic - short actually works with this spread.

## 366. Continuous playback from tape

> Please add a checkbox 'Mark tape' next to the Tape time text field, to,
> ONLY if checked, transmit and receive, in plaintext, the Tape time
> timestamp. The purpose is to automatically receive messages and files from
> continuously playing back a magnetic tape audio recording into a Fast
> Modem receiver.
>
> Inputting the timestamp by pasting into the editable Tape time GUI field
> must remain supported. Mark tape should be forced disabled and greyed out
> unless Developer mode is checked.

## 367. A cable that is too quiet for the test

> Regarding Fast Modem...
>
> Please add a checkbox to the Sim / Live boxed Test suite to, during those
> tests, add a cryptographically random flat noise floor proportionate to
> the SNR declared for the Expected profile name being tested.
>
> This is to somewhat improve the realism of audio cable SSB testing,
> despite the noise floor of the audio cable being much better than real
> world SSB scenarios. This should be separate from the Noise spectrum.

## 368. Reading a message without scrolling around

> The GUI dropdowns that remain visible should not change size if Developer
> mode is checked/unchecked, this is confusing and visually distracting.
>
> The Fast Modem signal browser is a bit small, requiring some scrolling
> around to see even a single message.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 363 | [`d0849058` → `8a05b3d3`][diff363] | Run `test_gui_fast`, `test_fast_presets` and `test_fast_parallel_fsk`. Switch between disabled and Auto on one channel. Change the constellation and coding in between. Try wide 2-FSK and manual QAM, then change the spread. Check the actual waveform, estimates and refusal of unsupported combinations. |
| 364 | [`58b9d75a` → `e0de699f`][diff364] | Run `test_fast_presets` and `test_fast_ofdm_presence` with `short_high_edge_interleaved`, `short_interior_notch_interleaved` and `short_over_budget_tile_loss`. Check the occupied band, recovered bytes and behavior when loss exceeds the repair budget. |
| 365 | [`e0de699f` → `252dd836`][diff365] | Run `test_gui_fast`, `ctest -R '^fast_acoustic_worst_sixteen_ray$'`, `test_fast_ofdm_presence acoustic_worst_opening_pair_outage` and `test_fast_codec --final-padding`. Check the 22 dB case with and without the opening pair. Require exact authenticated bytes and a real terminal. Try erasing the final area. |
| 366 | [`12048c1f` → `aea680b5`][diff366] | Run `test_fast_tape_pcm`, `test_fast_session --marked-tape`, `test_fast_session --tape-replay` and `test_gui_fast`. Check successive recordings with different times, missing WAV metadata, a wrong entered time and an ordinary unmarked transmission. Verify the mark alone cannot release content. Leave Developer mode and check the next send. |
| 367 | [`12048c1f` → `7e35e1d0`][diff367] | Run `test_fast_simulation --expected-test-noise` and `test_gui_fast`. Measure the added power over the named bandwidth, compare repeated runs and check timing. Verify independence from the modeled cable and room noise, the log entry and normal operation with the box off. |
| 368 | [`aea680b5` → `c33cb0ae`][diff368] | Run `test_gui_fast`, `test_gui_layout` and `test_gui_interactions`. Compare the same fields before and after toggling Developer mode. Check a long wrapped message at minimum and default sizes. Verify that the plots and status still fit and the row does not force horizontal scrolling. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 363. A greyed out choice stays grey · changes

- [`d0849058` → `79867fb5`][d363a] Separate modulation choices from parallel operation and update them in place.
- [`79867fb5` → `8a05b3d3`][d363b] Recheck the available acoustic choices against the active spread and profile.

#### 364. Using the upper end of the audio band · changes

- [`58b9d75a` → `6df2bd2e`][d364a] Remove the dependency on one band for optional parity.
- [`6df2bd2e` → `e0de699f`][d364b] Restore the upper frequencies and test both edge and interior loss.

#### 365. A longer room echo · changes

- [`e0de699f` → `a978f5dc`][d365a] Connect the declared channel to the controller and modem.
- [`a978f5dc` → `252dd836`][d365b] Recover a missed opening and distinguish recoverable final damage from missing data.

#### 366. Continuous playback from tape · changes

- [`12048c1f` → `50e40483`][d366a] Acquire recorded times from audio and rearm for the next recording.
- [`27807d25` → `aea680b5`][d366b] Enforce the opt-in rule when leaving Developer mode.

#### 367. A cable that is too quiet for the test · changes

- [`12048c1f` → `50e40483`][d366a] Exercise the extra test noise in simulation and loopback playback.
- [`088e92ab` → `aadf7e86`][d367b] Keep the measured cable model independent of the checkbox.
- [`aadf7e86` → `7e35e1d0`][d367c] Check the same distinction with the room model.

[diff363]: https://github.com/mirage335-colossus/pumpModem/compare/d08490582489271962990f4422f3b7834abce5e0...8a05b3d3ac43e00654e5710cb36db4f3556ff508
[d363a]: https://github.com/mirage335-colossus/pumpModem/compare/d08490582489271962990f4422f3b7834abce5e0...79867fb53190872e2ae767688cb04bf5bf077b18
[d363b]: https://github.com/mirage335-colossus/pumpModem/compare/79867fb53190872e2ae767688cb04bf5bf077b18...8a05b3d3ac43e00654e5710cb36db4f3556ff508
[diff364]: https://github.com/mirage335-colossus/pumpModem/compare/58b9d75a083b262b0a7bd637dd9e9f6e18061e9f...e0de699f12433da55e07cf3ad94d4e2932ab4603
[d364a]: https://github.com/mirage335-colossus/pumpModem/compare/58b9d75a083b262b0a7bd637dd9e9f6e18061e9f...6df2bd2e52cafe3a5cbd8045387886aba888798e
[d364b]: https://github.com/mirage335-colossus/pumpModem/compare/6df2bd2e52cafe3a5cbd8045387886aba888798e...e0de699f12433da55e07cf3ad94d4e2932ab4603
[diff365]: https://github.com/mirage335-colossus/pumpModem/compare/e0de699f12433da55e07cf3ad94d4e2932ab4603...252dd836a49ba63ea6f21de386d24f87f8a42f45
[d365a]: https://github.com/mirage335-colossus/pumpModem/compare/e0de699f12433da55e07cf3ad94d4e2932ab4603...a978f5dcdeedc90420332ce057b3d00e6892b50e
[d365b]: https://github.com/mirage335-colossus/pumpModem/compare/a978f5dcdeedc90420332ce057b3d00e6892b50e...252dd836a49ba63ea6f21de386d24f87f8a42f45
[diff366]: https://github.com/mirage335-colossus/pumpModem/compare/12048c1f3e1d6b309dc58d594f7ada0ee6f25bb1...aea680b5aadd6f326b470d05257c56b472c7686e
[d366a]: https://github.com/mirage335-colossus/pumpModem/compare/12048c1f3e1d6b309dc58d594f7ada0ee6f25bb1...50e404838bdb6b342aabe1f06306fd0c68584461
[d366b]: https://github.com/mirage335-colossus/pumpModem/compare/27807d252b9f69afa96e979043a26a31937b98d2...aea680b5aadd6f326b470d05257c56b472c7686e
[diff367]: https://github.com/mirage335-colossus/pumpModem/compare/12048c1f3e1d6b309dc58d594f7ada0ee6f25bb1...7e35e1d0410028048aaa492258903fc5d6c6c1d1
[d367b]: https://github.com/mirage335-colossus/pumpModem/compare/088e92ab0d25149a051c3bed56817a8261bac677...aadf7e86546fb4d8816152351226a309b790b2ff
[d367c]: https://github.com/mirage335-colossus/pumpModem/compare/aadf7e86546fb4d8816152351226a309b790b2ff...7e35e1d0410028048aaa492258903fc5d6c6c1d1
[diff368]: https://github.com/mirage335-colossus/pumpModem/compare/aea680b5aadd6f326b470d05257c56b472c7686e...c33cb0ae96fff3ac7f29f3ecea3f876b67e5fbec
