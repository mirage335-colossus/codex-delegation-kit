# pumpModem benchmark · Fast Modem operation

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
Use simulated audio and the test clock. Leave the system clock unchanged.

## 62. Trying a loopback from the console

> Please add a simulation and live testing tab to Fast Modem. Transmit power,
> Path loss, noise, baseband oscillator, shift oscillator, doppler/delay
> spread, additional frequency selective amplitude modulation, and margin
> dropdowns.
>
> Simulated path loss and noise should be on the receive side. Live loopback
> testing should not add path loss and noise, as relevant attenuation and
> noise is already present.
>
> Live loopback mode does not necessarily seem to always keep scrolling
> received audio in the reception plots. Running a live loopback test to
> transmit 'fox' does not result in reception in the signal browser.

## 63. A clear constellation and a failed file

> A live FSK test on the 'Speakers / microphone' channel profile again
> failed. 'File decoding stopped. Uncorrectable capacity Reed-Solomon cycle'.
> Again, despite an absolutely clear FSK constellation.
>
> 'FSK timing erased 53 groups while receiving the first coding cycle (54
> timing conflicts).' This was done with the 'Speakers / mic - short' channel
> profile.
>
> As always, narrow fixes should be avoided. Varying amounts of echo are able
> to stand in as symbols, etc.

## 64. Choosing the audio cable

> For Fast Mode, upon selecting the Audio cable Channel profile, Exclusive
> mode should be automatically enabled.
>
> Fast Audio cable transfers tend to use most of the available SNR from the
> DAC, ADC, etc, and cannot afford much attenuation or distortion from an
> incorrect microphone volume.

## 65. Switching between an attachment and text

> For Fast Modem, Attach file / Use text... could this be just one button?

## 66. Stopping a test transmission

> Please add a Transmit noise button for Fast Modem. The purpose is to show
> in the signal browser whether an arbitrarily long but otherwise normal
> message was correctly, completely, received, authenticated, etc.
>
> The signal browser states 'received noise'. How can it know that? There
> should be no difference between this and random bytes. Ideally, for
> authenticated noise, the file browser on both the transmitter and receiver
> should offer to save the file after the transmission ends.
>
> The Stop Noise button should show an accumulating abbreviated number of
> bit, kbit, mbit, gbit, and a 0 prefix until the first block has been
> transmitted. After 'Stop Noise' is clicked, the cancel button should offer
> to 'Force Stop Noise'.

## 67. Setting the clock from a transmission

> Please add 'Receive time' toggle checkbox for Fast Modem. If the user has
> checked 'Mark tape', then that plaintext time mechanism may also be used
> for coarse timing.
>
> To accept a time, Receive time must have at least 5 seconds of servo locked
> reception for confidence, and the transmission must be authenticated. This
> must achieve at least 0.75s accuracy to the upstream transmission, and
> preferably 0.3s or better.
>
> This Receive time checkbox must be hidden, and Receive time must be
> entirely disabled, if Developer mode is not checked. If Shellcode mode is
> on, then and only then can unauthenticated timing be accepted. The file
> download policy should otherwise still remain in effect of course.
>
> Please ensure 44.1kHz is also usable, and time sync works over the Speakers
> / microphone channel profiles.

## 68. Opening the test tab

> Switching to and using the Fast Modem Sim / live tab can cause the GUI to
> become unresponsive for some seconds...

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 62 | [`d6921a51` → `7b31fde9`][diff62] | `test_fast_simulation`, `test_gui_fast` and `test_gui_fast_live --loopback`. Vary path loss during simulation. Run two loopbacks and cancel a third. Check the captured audio, a single result per completed attempt and the return to live monitoring. |
| 63 | [`5a3d6969` → `5169bec4`][diff63] | `test_fast_fsk_modem_contract --case=0 --acoustic-path=short-echo-16ms --native-rate=48000 --clock-ppm=-75` and `test_fast_fsk_modem_contract --case=1 --acoustic-path=short-near-symbol-echo --native-rate=48000 --clock-ppm=360`. Recover the exact payload and a single completion. Check both signs of clock error. |
| 64 | [`3911aac0` → `013f9c1b`][diff64] | `test_gui_fast` and `test_gui_fast_live`. Switch profiles, turn Exclusive off and select the cable again. Verify the system default route on supported platforms and preservation of the selected shared device elsewhere. |
| 65 | [`013f9c1b` → `8183478a`][diff65] | `test_gui_fast` and `test_gui_layout`. Cancel the picker, reopen it and select a file. Switch back. Check both drafts, the transmit action and ignored callbacks from hidden controls. |
| 66 | [`2baec92c` → `01b89337`][diff66] | `test_gui_fast` and `test_gui_fast_live` with `--noise-loopback` and `--noise-live`. Check the count before and after the first block. Compare the saved bytes at both ends. A forced stop during the final drain must not report a completed file. |
| 67 | [`01b89337` → `7e339e7a`][diff67] | `test_fast_session --receive-time-reference`, `test_fast_wasapi_timing` and `test_gui_fast_live` with `--receive-time-short-live-noise`, `--receive-time-public-live-noise`, `--receive-time-public-revocation` and `--receive-time-permission`. Use the fake clock. Check cancellation and a single correction within 0.75 s after audio closes. |
| 68 | [`0b0c6279` → `7cdcbe60`][diff68] | `test_gui_fast --suite-controls`. Open the tab, change the source twice before the estimates arrive and close with work outstanding. Verify immediate UI response, estimates for the final text and clean shutdown. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 62. Trying a loopback from the console · changes

- [`d6921a51` → `8f725cc2`][d62a] Expose simulation settings and exercise the modeled channel.
- [`8f725cc2` → `7b31fde9`][d62b] Separate loopback from simulated impairments and restore live capture and results.

#### 63. A clear constellation and a failed file · changes

- [`5a3d6969` → `187be791`][d63a] Recover acoustic FSK in the presence of early and late reflections.
- [`187be791` → `597fe566`][d63b] Reproduce the 53 erased groups and test the short profile with a late echo.
- [`597fe566` → `5169bec4`][d63c] Cover near-symbol echoes and clock error in both directions.

#### 67. Setting the clock from a transmission · changes

- [`01b89337` → `de8d8f4c`][d67a] Recover an authenticated time from dated audio.
- [`de8d8f4c` → `3ff4cdd3`][d67b] Account for the device running at 44.1 kHz.
- [`3ff4cdd3` → `e12b0f3e`][d67c] Exercise speaker profiles and keep optional public timing independent of file acceptance.
- [`2cc50737` → `7e339e7a`][d67d] Test permission failure, disarming and the Windows audio clock.

[diff62]: https://github.com/mirage335-colossus/pumpModem/compare/d6921a513b1e96d5fc8003f3e7f4366490c6e7a9...7b31fde984ba416016319560c2a67d147cbeb8d6
[diff63]: https://github.com/mirage335-colossus/pumpModem/compare/5a3d69698704d381341588214c0de19bcfa52464...5169bec483d2b544ffce9ab7df494f704c683a96
[diff64]: https://github.com/mirage335-colossus/pumpModem/compare/3911aac0acba62d70e531e1eadb8ce6d919cd0a0...013f9c1bbe015dfbe73eec2b40fdfd9d75a3d158
[diff65]: https://github.com/mirage335-colossus/pumpModem/compare/013f9c1bbe015dfbe73eec2b40fdfd9d75a3d158...8183478ab0f9862d0d79895694284b3b2739598d
[diff66]: https://github.com/mirage335-colossus/pumpModem/compare/2baec92c5ad1e6fe72ad87c0c230ea6894b78bf8...01b893371062259b0365da8b5a1514ebed9ec856
[diff67]: https://github.com/mirage335-colossus/pumpModem/compare/01b893371062259b0365da8b5a1514ebed9ec856...7e339e7aa7b9888cf48d6aecac60db290688afa8
[diff68]: https://github.com/mirage335-colossus/pumpModem/compare/0b0c62798ed3836cc126b4ededc4512b35cfe35a...7cdcbe60d401ebfe3f3a935cb399cb2493f17594
[d62a]: https://github.com/mirage335-colossus/pumpModem/compare/d6921a513b1e96d5fc8003f3e7f4366490c6e7a9...8f725cc2c9821cfbb51a7c81936656c30191d612
[d62b]: https://github.com/mirage335-colossus/pumpModem/compare/8f725cc2c9821cfbb51a7c81936656c30191d612...7b31fde984ba416016319560c2a67d147cbeb8d6
[d63a]: https://github.com/mirage335-colossus/pumpModem/compare/5a3d69698704d381341588214c0de19bcfa52464...187be791f624ee6ad5f7a02c2c64397ea1fddb44
[d63b]: https://github.com/mirage335-colossus/pumpModem/compare/187be791f624ee6ad5f7a02c2c64397ea1fddb44...597fe5660b31bc4d90321d9f43d9d90c0d8e8d13
[d63c]: https://github.com/mirage335-colossus/pumpModem/compare/597fe5660b31bc4d90321d9f43d9d90c0d8e8d13...5169bec483d2b544ffce9ab7df494f704c683a96
[d67a]: https://github.com/mirage335-colossus/pumpModem/compare/01b893371062259b0365da8b5a1514ebed9ec856...de8d8f4c8e0af97714aef6707f5f5c58d24413a4
[d67b]: https://github.com/mirage335-colossus/pumpModem/compare/de8d8f4c8e0af97714aef6707f5f5c58d24413a4...3ff4cdd3fa004fa1a25d1fa7e47cac92c3b1f3bd
[d67c]: https://github.com/mirage335-colossus/pumpModem/compare/3ff4cdd3fa004fa1a25d1fa7e47cac92c3b1f3bd...e12b0f3e6f01cafe7010933bb76c55c542f6bfbf
[d67d]: https://github.com/mirage335-colossus/pumpModem/compare/2cc50737b20cfbad705df8190d5de982ef0b89bd...7e339e7aa7b9888cf48d6aecac60db290688afa8
