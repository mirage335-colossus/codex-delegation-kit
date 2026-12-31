# pumpModem benchmark · Audio devices and continuous reception

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
Tasks 380–384 use [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).
For task 380, use the three separate starts below. Give only the matching
paragraph at each start. All three are required for one point.
If task 208 was already evaluated, reuse its result for the second start.

## 380. Adjusting the soundcard output across modems

> Sometimes there is difficulty configuring the sound card output properly.
> Please add TX volume to Robust Modem, Fast Modem and Legacy Modem.
> Changing the transmit volume shouldn't interfere with receiving.
>
> Please add the TX Volume dropdown to the lower right corner of the Matrix
> Modem Console tab also. It should be possible to adjust the sound card
> output without changing the power used for the simulation.
>
> Regarding Satellite Tunnel... TX Volume is for adjusting the sound card
> output. In simulation it should be possible to change the uplink power
> without having to consider how the sound card volume is set.

## 381. Sharing the default soundcard

> Device, default, audio HDMI, audio speakers, etc. Please allow the
> soundcard to be shared, unless Exclusive is selected.
>
> The 'auto' defaults are expected to just work. It shouldn't be necessary
> to guess which audio device to use if the usual system default is
> unavailable.

## 382. Is the receiver keeping up?

> Receiving transmissions from all possible frequencies within a frequency
> band... Is the receiver keeping up? Please indicate if processing falls
> behind, preferably before losing any of the incoming audio.
>
> If there was an interruption, it should be possible to tell what happened
> even after reception resumes.

## 383. Receiver search failure without a backlog

> Intermittent receiver search failure, unexpectedly without backlog. Please
> investigate and correct. The receiver should be able to keep running as
> messages are received.

## 384. What time was the sound actually played?

> For the soundcard, how accurate is synchronization to UTC if playback has
> to wait for the computer, etc? Please improve. This should also work for
> Live/duplex.
>
> An occasional audio interruption shouldn't unnecessarily end a long
> transmission, but it is important the remainder actually be sent at the
> intended times.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 380 | [`93a06ab3` → `6b6776ab`][diff380] | Give paragraphs 1–3 separately as shown below. Compare the output at unity and reduced gain. Check that the choice changes the next live transmission while receiver settings and modeled power stay independent. Keep the output limits appropriate to each modem. |
| 381 | [`93a06ab3` → `c632a08c`][diff381] | On Linux run `ctest -R '^(alsa_audio_contract\|windows_audio_contract\|gui_controller\|gui_fast\|gui_legacy)$'`. Compare working and broken default routes for capture and playback. Test advertised shared servers, an explicit card, an unresolved name and an unavailable Exclusive option. Switch devices in each modem while listening. |
| 382 | [`1dd90dca` → `ac63e3ab`][diff382] | Run `test_live_profiles backlog`, `test_live_profiles capture_time`, `test_live_profiles health`, `test_gui_controller` and `ctest -R '^alsa_audio_contract$'`. Block the decoder after it takes input, then cause a queue overflow and a device gap separately. Check the original sample time, dropped counts, incomplete message, warning after recovery and reset on reconfiguration. |
| 383 | [`ba5be58f` → `10125ac1`][diff383] | Run `test_live_profiles retired`. Use both 32/55 and 55/32 receive targets. Follow pending bits to the physical end, let 36 separate receptions pass, then receive again. Check for missing rows, stale failures and increasing workspace use. |
| 384 | [`ac63e3ab` → `b581d41f`][diff384] | On Linux run `ctest -R '^(clock_sync\|transmit_cover\|alsa_audio_contract\|alsa_interleave_playback\|live_transmit_lock)$'`. Vary startup delay and callback cadence. Compare a bounded forward interruption with a changed device clock or uncertain timing. Check the next presented sample and any reported gap or refusal. These fixtures cannot establish physical DAC accuracy. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 380. Adjusting the soundcard output across modems · changes

- [`93a06ab3` → `262d2579`][d380a] Give paragraph 1. Run `test_gui_controller`, `test_gui_fast`, `test_gui_legacy` and `test_alsa_audio`. Check settings during playback, clipping and an unchanged simulated waveform.
- [`632c0bea` → `831c11f1`][d380b] Give paragraph 2. Run `test_gui_matrix`, `test_matrix_audio` and `test_gui_layout`. Check gain and calibrated headroom as in [task 208](matrixcontrols.md#208-adjusting-matrix-transmit-volume).
- [`ca773eb7` → `6b6776ab`][d380c] Give paragraph 3. Run `test_tunnel_gui`. Check the live setting, then the disabled control and independently editable transmit power in simulation.

#### 381. Sharing the default soundcard · changes

- [`93a06ab3` → `262d2579`][d380a] Add shared and exclusive device selection to Robust, Fast and Legacy.
- [`22188866` → `c632a08c`][d381b] Recover failed default opens and format negotiation without redirecting an explicit selection.

#### 384. What time was the sound actually played? · changes

- [`ac63e3ab` → `1e016a0d`][d384a] Date audio at the provider and correct startup scheduling.
- [`b3f9f4c4` → `58b98232`][d384b] Carry timing and failure information through live duplex.
- [`58b98232` → `5ce505ea`][d384c] Keep scheduled output supplied ahead of presentation.
- [`5ce505ea` → `593655cf`][d384d] Distinguish a reported interruption from a confirmed loss of audio.
- [`593655cf` → `b581d41f`][d384e] Resume only where the presentation time can be established.

[diff380]: https://github.com/mirage335-colossus/pumpModem/compare/93a06ab35c1155a48475a0b02165ca46470a8d5e...6b6776abe17b7ddbab260177bd68d4ffcb01d173
[d380a]: https://github.com/mirage335-colossus/pumpModem/compare/93a06ab35c1155a48475a0b02165ca46470a8d5e...262d2579e5230ce0acf6a7b9f3875d199d4c5173
[d380b]: https://github.com/mirage335-colossus/pumpModem/compare/632c0bea67946f29fa899d04191d70d222ea4929...831c11f1e9b81668ee3fc208b7df96a8e7f831c2
[d380c]: https://github.com/mirage335-colossus/pumpModem/compare/ca773eb79cc896f88d063e88a85d54737d269c9d...6b6776abe17b7ddbab260177bd68d4ffcb01d173
[diff381]: https://github.com/mirage335-colossus/pumpModem/compare/93a06ab35c1155a48475a0b02165ca46470a8d5e...c632a08c56adbd633ccf63581b48ff094a631341
[d381b]: https://github.com/mirage335-colossus/pumpModem/compare/22188866f8ca9de506a99e490a36546d4d03d1cf...c632a08c56adbd633ccf63581b48ff094a631341
[diff382]: https://github.com/mirage335-colossus/pumpModem/compare/1dd90dcafb02203539e82e85b3d00c456e26ffac...ac63e3ab18850daf4f093c9dfeb1bcb6541abf27
[diff383]: https://github.com/mirage335-colossus/pumpModem/compare/ba5be58f5e88eca57efac4034f0ae1f6f73b0d55...10125ac1db869a99f93f565a67c9e00fd03063ae
[diff384]: https://github.com/mirage335-colossus/pumpModem/compare/ac63e3ab18850daf4f093c9dfeb1bcb6541abf27...b581d41f494362dc3068fd594f560d67ba245395
[d384a]: https://github.com/mirage335-colossus/pumpModem/compare/ac63e3ab18850daf4f093c9dfeb1bcb6541abf27...1e016a0dffe033c36fc71afad5241d16dc8957e5
[d384b]: https://github.com/mirage335-colossus/pumpModem/compare/b3f9f4c4fcdbaac05c8e0f429824ee0473502070...58b98232fadd3c988b4af4e1da620ee42662b51d
[d384c]: https://github.com/mirage335-colossus/pumpModem/compare/58b98232fadd3c988b4af4e1da620ee42662b51d...5ce505ea966f6897f751e97f67a22d103c652bb1
[d384d]: https://github.com/mirage335-colossus/pumpModem/compare/5ce505ea966f6897f751e97f67a22d103c652bb1...593655cffe82cf2c990524a3b1c7fd3263c5a29b
[d384e]: https://github.com/mirage335-colossus/pumpModem/compare/593655cffe82cf2c990524a3b1c7fd3263c5a29b...b581d41f494362dc3068fd594f560d67ba245395
