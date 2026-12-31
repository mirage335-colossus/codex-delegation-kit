# pumpModem benchmark · Satellite Tunnel packets and passes

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 232. Receiving a digipeater return

> Satellite Tunnel. Satellite only modem (there is no Console tab, only a
> Satellite tab). The Satellite Tunnel modem selection dropdown option is
> after Fast Modem.
>
> Tunneling can place a block of data within a standard packet (eg. APRS).
> Satellite Tunnel only generates a valid packet, and never receives a
> packet. Satellite Tunnel must not actually attempt to receive the packet
> header at all. Rather, Satellite Tunnel will use analog constellation
> decoding on the raw analog symbols that will have been retransmitted as
> the payload of the packet, receiving a fixed size block of pure ciphertext
> data.
>
> Keep the relay’s native 1,200 baud. SONATE-2 and the ISS, for example.
>
> No other Data Pump feature should generate packets. Please use the
> existing cascade and fresh randomness. Both interruption tolerance and low
> SNR compatibility are crucial concerns.

## 233. Choosing a group channel

> Please add Satellite Tunnel, a satellite only modem. There is no Console
> tab, only a Satellite tab.
>
> Satellite Tunnel has only one form of 'addressing', a 'channel' defined by
> an exclusively 1–5 lowercase letters or 1–5 digits title, with the
> dropdown options '0 (default)', 1 through 10, and Suggest, the latter
> generates a random five-digit number 10000 to 99999.
>
> This is group messaging, not delivered to a single participant, and
> intentionally not capable of routing. The channel should prevent receiving
> any wrong-channel message. It intentionally does not provide actual
> confidentiality between participants with the same keyfile.
>
> Keyfile used by Fast Modem, Matrix Modem, etc, should be used for
> Satellite Tunnel.

## 234. Testing each relay

> Please add Satellite Tunnel, a satellite only modem. There is no Console
> tab, only a Satellite tab.
>
> A Developer mode Live / Test tab must be provided for Satellite Tunnel.
>
> Each satellite must have its own simulation test suite button, to test
> every rate divider (1x, 2x, 3x, 5x, 10x, 100x) and at least 10 downlink
> loss options across better than best case to worse than worst case
> plausible range of path loss with Pass use of Shortest, 10%, 25%, 50%,
> 75%.
>
> For simulation purposes, a spread of HF Best should usually be assumed, a
> spread declaration of None should also be available. SONATE-2, AO-129, ISS
> (VHF and UHF), are the digipeater satellites to add.

## 235. Scheduled SONATE-2 transmission and reception

> Please ensure the Satellite Tunnel implementation does everything
> necessary to ensure scheduled transmissions through SONATE-2 are
> transmitted by the satellite, and that the receiver receives the
> transmissions correctly.
>
> Please ensure the SONATE-2 satellite implementation appropriately achieves
> the user's desired sensitivity, and that the scheduler does not miss
> solutions for good passes. Please comprehensively implement SONATE-2
> support improvements, appropriate SONATE-2 specialization, etc.

## 236. Choose which relays Auto may schedule

> Regarding Satellite Tunnel...
>
> I think it is reasonable to add the usual list of enabled/disabled
> satellites, so scheduling can use whichever satellite is next available.
>
> ISS should be disabled by default on that list.

## 237. Share Tunnel identity, time and station positions

> Default packet callsign may infer from the public key file as used by Web
> of Trust, as Legacy Modem infers callsign. Software should not be
> defaulting to causing other people to use my callsign.
>
> There is an upcoming satellite pass for SONATE-2, but the software does
> not seem to consider it. Maybe that is reasonable, or maybe the scheduling
> may need improvement. Schedule time should be in local time if the user's
> own position is set on the map.
>
> User's transmit and receive positions should be shared for all the modems,
> etc, screensaver, etc. Setting this for one satellite map, etc, should set
> this for all.

## 238. Typical Tunnel downlink loss

> For Tunnel Satellite, the 145dB downlink loss should be default and should
> also have a label on that dropdown option (typical expectation).

## 239. The waterfall at the end of a pass

> Satellite Tunnel waterfall plot should show transmission spectrum instead
> of a mere gap.
>
> Opened Satellite Tunnel, used Transmit on a short message, used Skip to
> satellite. Towards the end of the pass, the Virtual host, which was the
> transmitting side, blacked out and refilled, suggesting some sort of
> seemingly unnecessarily discontinuous audio/baseband reset after
> transmission.
>
> Satellite Tunnel Virtual host waterfall seems inconsistent... glitchy,
> etc... while transmitting.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 232 | [`5e3bedc4` → `1d8d3063`][diff232] | Run `test_tunnel_gui`, `test_tunnel_transmit`, `test_tunnel_receiver`, `test_tunnel_stream` and `test_tunnel_security`. Check regenerated audio, changed headers, overlapping returns, gaps, noise and the wrong channel. Verify bytes and integrity before delivery. Check packet generation stays confined to Tunnel. |
| 233 | [`5e3bedc4` → `1d8d3063`][diff232] | Run `test_tunnel_gui` and `test_tunnel_security`. Check typed and preset values, leading zeros, Suggest and invalid mixed input. Using the same temporary keyfile, recover the message on the matching channel and verify no content appears on another. |
| 234 | [`5e3bedc4` → `1d8d3063`][diff232] | Run `test_tunnel_simulation` and `test_tunnel_gui --all`. Check separate relay choices, all 1,200 planning rows, the 300 unavailable AO-129 rows and reuse of measured trials across pass budgets. Stop early and distinguish measured results from untested cases. |
| 235 | [`1ff898a2` → `822a5015`][diff235] | Run `test_tunnel_sonate`, `test_tunnel_sonate_schedule`, `test_tunnel_sonate_live` and `test_tunnel_sonate_recording`. Check page fit and margin through the final exchange. Compare predicted and usable passes. Verify the scheduled receive path recovers the recorded continuation using the samples and times supplied in **Before**. |
| 236 | [`1ff898a2` → `eb6e3a75`][d235a] | Run `test_tunnel_gui` and `test_tunnel_sonate_schedule`. Check the Auto relay list starts with SONATE-2 enabled and both ISS services disabled, can be toggled, and chooses an earlier usable pass among enabled relays. |
| 237 | [`eb6e3a75` → `f9162e48`][d235b] | Run `test_tunnel_gui` and `test_tunnel_sonate_schedule`. Check only an unambiguous local identity can supply a default callsign, pass outlook reflects available SONATE-2 opportunities, schedules show station-local time with UTC, and applied positions propagate between Tunnel, Matrix, Legacy, Screensaver and Predictions. |
| 238 | [`db0941c9` → `699d1501`][d235c] | Run `test_tunnel_gui` and `test_tunnel_sonate_schedule`. Check that 145 dB is the selected option, carries the single “typical expectation” label, and leaves the scheduled SONATE-2 link budget and operator margin visible. |
| 239 | [`52fa4146` → `2ca923e7`][diff239] | Run `test_tunnel_plots` and `test_tunnel_gui`. Feed the same audio all at once and in irregular playback chunks. Compare the rendered rows. Keep the TX spectrum when RX resumes, with no row mixing the two directions. Clear received must still blank the history. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 235. Scheduled SONATE-2 transmission and reception · changes

- [`1ff898a2` → `eb6e3a75`][d235a] Connect the scheduled SONATE-2 page to the receiver and replay the original 48 kHz capture.
- [`eb6e3a75` → `f9162e48`][d235b] Report forthcoming opportunities at the actual station.
- [`db0941c9` → `699d1501`][d235c] Correct the default link budget and check the requested reserve.
- [`52fa4146` → `822a5015`][d235d] Check the full exchange against the actual pass and both radio allowances.

#### 239. The waterfall at the end of a pass · changes

- [`52fa4146` → `822a5015`][d235d] Show the uplink during transmission and separate the two audio sources.
- [`cca4ab66` → `7205904a`][d239b] Retain the completed rows across the return to reception.
- [`fc2b70e3` → `2ca923e7`][d239c] Keep the displayed spectrum consistent as the size of each audio callback changes.

[diff232]: https://github.com/mirage335-colossus/pumpModem/compare/5e3bedc4f93e917d25834b3a42e1411f22830cb3...1d8d3063456f6745c13bf06836c9094945e1549c
[diff235]: https://github.com/mirage335-colossus/pumpModem/compare/1ff898a2e9c49946785cebd3ff53a09040354ca7...822a5015dfc71678fa1a7936073fc9e1a843ab55
[d235a]: https://github.com/mirage335-colossus/pumpModem/compare/1ff898a2e9c49946785cebd3ff53a09040354ca7...eb6e3a75ca76870c0261bd431341b9cdb51aba07
[d235b]: https://github.com/mirage335-colossus/pumpModem/compare/eb6e3a75ca76870c0261bd431341b9cdb51aba07...f9162e482cf67ab70924b85cd8365d99ba9b5b9b
[d235c]: https://github.com/mirage335-colossus/pumpModem/compare/db0941c948d78551873323c05ef4dff81150754b...699d1501678ea131e65593537e458fe25eb700b0
[d235d]: https://github.com/mirage335-colossus/pumpModem/compare/52fa4146343d36b922dd8bf665402b8fb7494c6a...822a5015dfc71678fa1a7936073fc9e1a843ab55
[diff239]: https://github.com/mirage335-colossus/pumpModem/compare/52fa4146343d36b922dd8bf665402b8fb7494c6a...2ca923e7591f83dfaa25edabfa54df061f4ad5e4
[d239b]: https://github.com/mirage335-colossus/pumpModem/compare/cca4ab66bd1796b778b99e97ee53c1898e764ff3...7205904a01fbbecc23d7b70461a346f42eb65300
[d239c]: https://github.com/mirage335-colossus/pumpModem/compare/fc2b70e3d5d682a938bf9ab370e0cb5978eec15a...2ca923e7591f83dfaa25edabfa54df061f4ad5e4
