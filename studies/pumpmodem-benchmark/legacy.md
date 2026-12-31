# pumpModem benchmark · Legacy Modem

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 39. Revisiting a message on the waterfall

> After verification, it might be reasonable for the waterfall to jump back to
> the beginning of the verified message, scroll ahead at 1.5x the normal rate
> until the verified message, then scroll fast at 10x the rate, until having
> caught up with live capture.
>
> Clicking the blue checkmark should repeat that behavior.

## 40. Morse loopback and simulation

> The Test suites for Morse should collect the messages that are decoded for
> the Live RX waterfall plot, create a written log as other test suites do,
> and include a Test to fail feature.
>
> The Test suites tab should become a Sim / Live tab instead and be renamed
> accordingly, etc. This should offer the realistic TX Power, Path loss,
> Noise, and Acoustic Worst spread, dropdown options and presets, to simulate
> audio loopback cable and microphone / speakers, realistically.

## 41. Recognizing a distress call

> By historical search, I was suggesting to specifically attempt a more
> sophisticated, more sensitive search, exclusively for the amplitude pattern
> of Morse SOS and repeated SOS.
>
> Using Morse code in practice mode, an SOS does not get recognized by another
> instance. I tried both the straight key and the Dot and Dash buttons.
> Auto speed, and I tried to pause one '...' duration between characters,
> which may or may not be correct.
>
> This suggests the SOS detection may be too specific to synthetic SOS.
> Please recognize an SOS that may be divided by spaces. Disregard SOS
> embedded within another word.

## 42. Keeping a received SOS visible

> Finding an SOS should scroll the Legacy Modem waterfall plot back to the SOS
> in a manner similar to verified messages, but remaining on the SOS longer,
> to show the user an SOS has happened.
>
> The status message of all modems should change to Legacy SOS Distress
> Received in bright bold red text. Clear received on Legacy Modem can delete
> that, but otherwise, the SOS should not be flushed out.
>
> The Legacy SOS Distress Received notification should exclude the underlying
> Modem status text.

## 43. Practising with the arrow keys

> If Morse Practice tab is selected, keybinds for sending Morse code should be
> active. I tentatively suggest arrow keys, left dot, right dash, down
> straight key, up inverted straight key.
>
> Particularly after receiving some transmissions, including an SOS,
> attempting to transmit with a straight key produces the responses after
> a delay, seemingly as long as seconds.
>
> Morse practice should include a text entry field and transmit button to send
> Morse code, to hear and see decoded, an example of what the user wants to
> attempt to transmit.

## 44. Sending with paddles

> Please implement the other high speed Morse keyers to use for practice mode,
> intuitively using the left and right arrow keys appropriately as paddles, or
> using other intuitive arrangements.
>
> Semi-automatic and fully automatic should be available. The current
> configuration should be default. Please add a button to bring up concise
> documentation very briefly and intuitively explaining how to use which arrow
> keys to do what for each keyer.

## 45. Measuring sending proficiency

> Please add brief instructions to add sufficient minutes of practice text to
> the input field, at sufficiently high WPM for the former FCC Extra class
> test, ARRL proficiency runs, etc, and add an indicator, so a user can
> confirm whether they have a passing proficiency.
>
> Sending with the practice keys only is sufficient.

## 46. Getting a quick clock correction

> Quick scan still seems very slow. One time correction, the fastest
> correction available, may suffice for quick scan. Realistically, a quick
> scan will be run often to get frequency corrections, and communications
> usually tolerates at least several seconds of timing mismatch.
>
> If quick is going to skip getting a time, then it may be appropriate to have
> another dropdown option as well for a quick scan that waits for the time.
> First cue is enough, including fractional-second timing.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 39 | [`ec960efc` → `497288b2`][diff39] | `test_gui_legacy_plots`. Check the starting row, both speeds and the return to live. Replay again from the checkmark. Continue capturing throughout. Expiry of old rows must not interrupt catch-up or resurrect missing history. |
| 40 | [`0655e57b` → `345a1199`][diff40] | `test_gui_legacy`, `test_gui_legacy_live --morse-suite`, `test_gui_legacy_morse_log` and `test_gui_legacy_morse_sim`. Check the Sim / Live tab and match decoded text to delayed, overlapping and failed attempts. Repeat until cancelled. Simulation must leave physical audio closed. |
| 41 | [`852424e0` → `302d8c57`][diff41] | `test_legacy_sos` and `test_legacy_monitor_native`. Detect joined, spaced and weak repeated calls. Replay straight-key and button practice audio through a second receiver. Reject SOS inside ISOSCELES and the ordinary radio clips. Preserve the original sample times. |
| 42 | [`5656bf7f` → `8e62df4b`][diff42] | `test_gui_legacy_live --morse-sos`. Receive a call while another modem is visible. Switch modems, return to the replay and clear it. No underlying status or airtime text should overlap the alert. |
| 43 | [`89b967c4` → `38dfffde`][diff43] | `test_legacy_practice` and `test_gui_legacy_live` with `--practice` and `--morse-sos`. During SOS replay, press and release the straight key without waiting behind past marks. Check short taps, inverted key, focus loss and taking over an example by hand. |
| 44 | [`38dfffde` → `84640622`][diff44] | `test_legacy_practice` and `test_gui_legacy_live --practice`. Check held keys, squeeze and release timing, and the difference between iambic A and B. Switch keyers mid-mark and verify silence. Check the original default and help. |
| 45 | [`84640622` → `85c81621`][diff45] | `test_legacy_practice`, `test_gui_legacy` and `test_gui_legacy_live --practice`. Score five minutes of actual sending at the target speed, including a clean minute. Reject 16 WPM with 20 selected, short passages, reference playback and interrupted audio. |
| 46 | [`09ec47a2` → `19d0d046`][diff46] | `test_gui_legacy_clock` and `test_legacy_time_carrier`. Compare the two quick modes after frequency lock. Accept a fractional-second cue without waiting for the full date. Try late and intermittent WWV reception, a bare carrier and stale evidence. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 40. Morse loopback and simulation · changes

- [`0655e57b` → `8bdb8503`][d40a] Exercise Morse across channels through the normal receive path.
- [`8bdb8503` → `137aebcb`][d40b] Associate decoded text and failures with the right attempts.
- [`137aebcb` → `fd5775f8`][d40c] Offer live loopback and reproducible cable and acoustic simulations.
- [`85c81621` → `345a1199`][d40d] Rename the tab to Sim / Live and verify its title in the GUI.

#### 41. Recognizing a distress call · changes

- [`852424e0` → `00e3193c`][d41a] Search received audio for faint individual and repeated calls.
- [`00e3193c` → `e0548e47`][d41b] Allow more variation in spacing and speed.
- [`2c9df75f` → `302d8c57`][d41c] Recheck practice rhythms and reject embedded matches.

#### 42. Keeping a received SOS visible · changes

- [`5656bf7f` → `0dce9fde`][d42a] Keep the alert and replay available across modem switches.
- [`0dce9fde` → `8e62df4b`][d42b] Hide the underlying status while the alert is active.

#### 43. Practising with the arrow keys · changes

- [`89b967c4` → `d10f449a`][d43a] Route key presses to the local practice audio while the tab is active.
- [`2572db08` → `ada030f5`][d43b] Keep past receive activity from delaying the next mark.
- [`ada030f5` → `38dfffde`][d43c] Add example playback and decode the audio heard during practice.

#### 46. Getting a quick clock correction · changes

- [`09ec47a2` → `22d5af51`][d46a] Shorten visits when frequency evidence is already sufficient.
- [`22d5af51` → `d6f5d47c`][d46b] Separate a frequency check from a scan that also waits for time.
- [`d6f5d47c` → `19d0d046`][d46c] Prioritize useful stations, bound late locks and cross-check the correction.

[diff39]: https://github.com/mirage335-colossus/pumpModem/compare/ec960efc8fa678e8f1a9a8cc8874117d0c7e65eb...497288b2a7cf004c421f23db3e5db02b10211196
[diff40]: https://github.com/mirage335-colossus/pumpModem/compare/0655e57be474c56719330b36702c24ed795a77c6...345a11995150cd9c25d22a00aa359fd20bbb46b7
[diff41]: https://github.com/mirage335-colossus/pumpModem/compare/852424e0add775611cbb913d4c108c93e7166b09...302d8c577c4af7a4ae45e2663ce8cd17caf1563b
[diff42]: https://github.com/mirage335-colossus/pumpModem/compare/5656bf7fc4c90e9cc9c1b49a62fb94798bc68ffb...8e62df4ba898c6fdf6786de25a199bd294200fba
[diff43]: https://github.com/mirage335-colossus/pumpModem/compare/89b967c4901c37472488c7dfcfa8112026d5c12f...38dfffde2f64bfcaf4b916d34f60f5a95b34459f
[diff44]: https://github.com/mirage335-colossus/pumpModem/compare/38dfffde2f64bfcaf4b916d34f60f5a95b34459f...846406221b0f0117b032bdcea7f5100dcd414714
[diff45]: https://github.com/mirage335-colossus/pumpModem/compare/846406221b0f0117b032bdcea7f5100dcd414714...85c81621e26ffa62ea91459f5b6f03e441a585bb
[diff46]: https://github.com/mirage335-colossus/pumpModem/compare/09ec47a2e0cfb906d1a15b5e719f3b8cfeb92ac9...19d0d046cb3208f9613b3c02e17be2787a7a961d
[d40a]: https://github.com/mirage335-colossus/pumpModem/compare/0655e57be474c56719330b36702c24ed795a77c6...8bdb85031d3839954e76c2594ab8045b2d507fff
[d40b]: https://github.com/mirage335-colossus/pumpModem/compare/8bdb85031d3839954e76c2594ab8045b2d507fff...137aebcbbe9246c73fa6062b4b68bd27217a48c2
[d40c]: https://github.com/mirage335-colossus/pumpModem/compare/137aebcbbe9246c73fa6062b4b68bd27217a48c2...fd5775f8ae93c0504c103786a7b2786e41f0db9f
[d40d]: https://github.com/mirage335-colossus/pumpModem/compare/85c81621e26ffa62ea91459f5b6f03e441a585bb...345a11995150cd9c25d22a00aa359fd20bbb46b7
[d41a]: https://github.com/mirage335-colossus/pumpModem/compare/852424e0add775611cbb913d4c108c93e7166b09...00e3193c8158a6fc6eab628817e8e5cd72e084f2
[d41b]: https://github.com/mirage335-colossus/pumpModem/compare/00e3193c8158a6fc6eab628817e8e5cd72e084f2...e0548e475a09ba901846b52cd9718ccebc36f674
[d41c]: https://github.com/mirage335-colossus/pumpModem/compare/2c9df75f0d64d057fa7047901d24ff8650c19d9c...302d8c577c4af7a4ae45e2663ce8cd17caf1563b
[d42a]: https://github.com/mirage335-colossus/pumpModem/compare/5656bf7fc4c90e9cc9c1b49a62fb94798bc68ffb...0dce9fde2b52ac9d104dc27e3cb53dfe3ee78b5d
[d42b]: https://github.com/mirage335-colossus/pumpModem/compare/0dce9fde2b52ac9d104dc27e3cb53dfe3ee78b5d...8e62df4ba898c6fdf6786de25a199bd294200fba
[d43a]: https://github.com/mirage335-colossus/pumpModem/compare/89b967c4901c37472488c7dfcfa8112026d5c12f...d10f449a2e37e0dcf7054e6071bd939df2c928b5
[d43b]: https://github.com/mirage335-colossus/pumpModem/compare/2572db08a217f9e10bd95c2d40dc67766347784a...ada030f557d3d5291fa22906232b2180a515e6bd
[d43c]: https://github.com/mirage335-colossus/pumpModem/compare/ada030f557d3d5291fa22906232b2180a515e6bd...38dfffde2f64bfcaf4b916d34f60f5a95b34459f
[d46a]: https://github.com/mirage335-colossus/pumpModem/compare/09ec47a2e0cfb906d1a15b5e719f3b8cfeb92ac9...22d5af51d4db3d11f5707b7945a8c52a15cd0e90
[d46b]: https://github.com/mirage335-colossus/pumpModem/compare/22d5af51d4db3d11f5707b7945a8c52a15cd0e90...d6f5d47cad2b83cb1e31b2b54e599baa4e4a5a03
[d46c]: https://github.com/mirage335-colossus/pumpModem/compare/d6f5d47cad2b83cb1e31b2b54e599baa4e4a5a03...19d0d046cb3208f9613b3c02e17be2787a7a961d
