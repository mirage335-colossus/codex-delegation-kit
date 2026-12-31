# pumpModem benchmark · Matrix Modem

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 28. Reading noisy tones

> Regarding the Matrix Modem decoded tones scope view...
>
> I expect to see noisy decoded symbols - anything more than two cycles of
> sine wave curves - as a blue sine wave trace surrounded by an amber/red
> shaded area between the amplitude of that ideal blue trace, and the
> amplitude points on the actual trace.
>
> The color gradient represents distance from the blue line. The brightness
> gradient is weak vs strong signal. The difference between dim (low
> amplitude) and bright (high amplitude) shading should be much stronger.

## 29. Restarting a radio mid-word

> Regarding the Matrix Modem oscillator models... sheltered... warm... this
> may be optimistic. Upper bounds for minimal best effort with interruptions
> including power cycling the equipment may be a more reasonable assumption.
>
> At minimum, it might be reasonable that after power cycling the radio
> transceiver, a transmitter might continue the same transmission with a
> frequency offset anywhere in the tolerance for that oscillator.
>
> Such interruptions should preferably be tolerated by the receiver to a
> similar extent as interruptions which merely reduce transmitted signal
> energy. Please improve.

## 30. Interruptions in the Matrix test suites

> Test suites for Matrix Modem should include one random interruption up to
> 1/3 of the per 10-bit transmission energy and path loss, etc, margin, for
> each 10-bit transmitted. The amount of interruption in energy loss, duration
> of interruptions, etc, should be reported in the Matrix Modem test suites
> log. Processing assignments should be subject to the rebalancer.
>
> The tested interruption is supposed to be proportional to the decibels
> margin for transmitter energy loss, etc. Intuitively, it would seem that if
> the margins exist, failures should not occur. Please improve.

## 31. Transmitting below 9 kHz

> Please add the 25mHz Total Bandwidth, 5mHz FSK Spacing, 0.25mHz FSK Rate
> specifically and exclusively for Sub9kHz use. Sub9 Best, Sub9 Moderate. The
> 'None' spread declaration is also valid for Sub9kHz.
>
> Carrier frequency should be editable. The only dropdown options should be
> Auto and Sub9kHz 8125.00 through 8125.95 Hz in 0.05 Hz increments.
> Carrier frequency includes the shift frequency, which in the Sub9kHz case
> is usually 0Hz.
>
> TX power 50mW. Loss 109dB Night, 117dB Day. Noise -89dBm/Hz Night,
> -94dBm/Hz Day.
>
> Substantial SNR margins beyond what is requested are shown in the GUI. This
> suggests the automatic configuration may be able to transmit messages more
> quickly. Please improve.

## 32. A failure on round 35

> Sub9kHz GPSDO OCXO Sub9 best 0.001Hz 0.005ms · planned 109.0 dB loss · DATA
> 3.6 h · 0.0025 Hz rate · 0.005 Hz spacing · 2 cells per tone · modeled
> margin 11.13 dB · requested reserve 3 dB · Failed · DATA 0/1 · closure
> missing or unexpected.
>
> DATA opening Unix ns 1797163235328000000 · propagation seed
> 16610820567570022579.
>
> Scheduled RF interruption · DATA word 1 · tones 16–24 of 32 · starts at
> +1.667 h · duration 1.000 h · phase reset · no RF shift.
>
> Please improve.

## 33. Repeating a suite until cancelled

> Please add a 'Test to Fail' checkbox to the Matrix Modem Test Suites tab,
> which should only log failures (not successes) and which should continue
> running the test suite repeatedly until cancelled.

## 34. Finding a microwave transmission

> For Earth Moon Earth, supporting the IC-7100 and CB SSB / ATS Mini V4 SSB,
> etc, oscillator models, through a wide received frequency bandwidth, or
> shift tuning, etc, may be worthwhile.
>
> A +/-15Hz tuning is rather too good to expect an operator to manually
> achieve, much less maintain. What might make much more sense is for a
> transmitter to lead in with 'preamble the quick brown fox jumps over the
> lazy dog preamble - ' repeated many times, so a basic microwave transceiver
> operating at full 5.8GHz can tune to the correct frequency, and then receive
> the actual message. Simulation should include an automatic tuning process.

## 35. Using a synchronized clock

> Please add a Clock sync timing search tightening controls row to Matrix
> Modem Console, appropriately implemented for Matrix Modem. This should be
> used as guidance to the extent such information could already be helpful to
> improve computational ceiling, sensitivity, etc.
>
> Clock sync may be provided by GPS hardware connected to the computer, and
> unable to discipline the frequency shifting oscillator, baseband oscillator,
> etc.
>
> Clock sync, Region, Offset, Audio error. All four fields accept custom
> durations. Selecting Default in any one resets all four.

## 36. Making use of long dwells

> Regarding Matrix Modem FHSS...
>
> Very little transmission per dwell seems to actually happen, with longer
> dwells. With a 4-second dwell and more data queued, keep the 4-second hop
> cadence and send successive words on that frequency.
>
> Unnecessary shift oscillator retunes during a hop could break phase
> continuity more than necessary, possibly reducing receiver sensitivity more
> than necessary.
>
> Filling space between dwells with a tone instead of merely continuing with
> the next transmitted 10bit, etc, seems unnecessary and less than preferred.

## 37. Simulating a frequency hop

> FHSS simulation should model the oscillator error, proportionate to shift
> oscillator hop frequency, etc, and thus changing with hops. The phase change
> usual of most transceiver hardware switching frequency should be included in
> the FHSS simulations. An unrealistic simulation behavior could make the FHSS
> test suite results very misleading.

## 38. Tracking frequency across hops

> If appropriate, it may be helpful for the Matrix Modem receiver to, for the
> FHSS case, attempt to accumulate and use frequency offsets from previous
> hops to follow the shift oscillator frequency error.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 28 | [`19b06bed` → `52df8962`][diff28] | `test_gui_matrix` and `test_matrix_simulation`. Check the measured waveform against the ideal cycles. Equal excursions on weak and strong tones differ in brightness. Zooming past the strongest tone or adding one large sample must leave that comparison intact. |
| 29 | [`e6fb5d9d` → `373ba156`][diff29] | `test_matrix_simulation` and `test_gui_matrix`. Exercise the declared oscillator environments and a restart during DATA. Recover one word across opposite frequency offsets. A lone fragment must not supply the missing evidence. |
| 30 | [`373ba156` → `4982482a`][diff30] | `test_gui_matrix` and `test_matrix_simulation --sub9`. Compare logged energy loss with the available margin. Vary the position and duration of a single interruption per word. Check repeated tone visits, successful decoding and quiet closure. |
| 31 | [`50756929` → `c82444fd`][diff31] | `test_gui_matrix --sub9` and `test_matrix_simulation --sub9`. Check Auto and all 20 presets. Type 8.125175 kHz with a 100 Hz shift and verify 8025.175 Hz audio. Check spreads, infeasible links, Auto versus long holds at 50 mW, acquisition and quiet closure. |
| 32 | [`63ce2088` → `befe360e`][diff32] | `test_matrix_simulation --sub9`. Replay the reported seed with unknown start time. Recover the word and one quiet closure. Include the clipped Moderate case and reject noise, a carrier alone and a wrong key. |
| 33 | [`4982482a` → `f5b6f5a7`][diff33] | `test_gui_matrix --sub9-suites`. Continue past the first round with fresh inputs. Preserve failures, omit successes and keep settings fixed until cancellation. Cancel restores the controls without adding a spurious failure. |
| 34 | [`be250751` → `5ffe0f82`][diff34] | `test_matrix_audio --eme-wide` and `test_gui_matrix` with `--eme-lead-in`, `--eme-auto-tuning` and `--eme-suite`. Recover both ±5.75 kHz edges. Mask the first sweep. Keep partial lead-in separate from the exact payload and score both quiet intervals. |
| 35 | [`e7cbb8b0` → `f8804f3c`][diff35] | `test_gui_matrix` and `test_matrix_simulation`. Try the 2,564 ms Earth–Moon–Earth path and independent audio uncertainty. Confirm the guided search still recovers the message and retains the declared oscillator tolerances. Check custom values and reset. |
| 36 | [`e8722fa9` → `13775e38`][diff36] | `test_matrix_simulation --fhss`, `test_matrix_audio` and `test_gui_matrix`. Check 15 words across four 4 s dwells without retuning inside a dwell. The 40 s case reports 39.88 s active and 1,245 words per 32 dwells. Verify phase, guards and word order. |
| 37 | [`cce79ccb` → `ad6fd42c`][diff37] | `test_matrix_simulation --fhss` and `test_matrix_wire_vectors`. Check both signs of the oscillator error at the actual hop frequencies and a phase change at retune. Keep the transmitted data and receiver schedule aligned. |
| 38 | [`ad6fd42c` → `4918552f`][diff38] | `test_matrix_simulation --fhss`. Compare identical samples with and without tracking. Recover the weak second word, 173, and close on quiet. Prior history must leave an ordinary strong decision unchanged and produce no data with a wrong key. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 28. Reading noisy tones · changes

- [`19b06bed` → `ef50b935`][d28a] Show the measured error around the ideal tone and distinguish larger excursions.
- [`ef50b935` → `655edf54`][d28b] Keep the cycle count readable as tone spacing changes.
- [`655edf54` → `52df8962`][d28c] Separate signal strength from error size and stabilize the scale when zooming.

#### 29. Restarting a radio mid-word · changes

- [`e6fb5d9d` → `a9e6b166`][d29a] Model oscillator drift over the duration of the word.
- [`4b546b0b` → `373ba156`][d29b] Allow a single restart and verify that the matching fragments support the same word.

#### 30. Interruptions in the Matrix test suites · changes

- [`373ba156` → `8d0685d8`][d30a] Interrupt each ten-bit word and log the loss.
- [`d005fcdc` → `eb3daa10`][d30b] Limit interruptions by surplus energy instead of total energy.
- [`eb3daa10` → `4982482a`][d30c] Account for which visits to a tone an interruption can erase.

#### 32. A failure on round 35 · changes

- [`63ce2088` → `d005fcdc`][d32a] Recover clipped Moderate captures with energy outside the central bin.
- [`d005fcdc` → `4982482a`][d32b] Correct how the suites interrupt a word and how the planner budgets the loss.
- [`f5b6f5a7` → `befe360e`][d32c] Recover the reported Best case without lowering admission thresholds for the controls.

#### 34. Finding a microwave transmission · changes

- [`be250751` → `11421d64`][d34a] Acquire the full microwave oscillator error and tune during the lead-in.
- [`753e2795` → `5ffe0f82`][d34b] Allow a second sweep when the first crossing is obscured.

#### 36. Making use of long dwells · changes

- [`e8722fa9` → `83d47e54`][d36a] Allow several words to share a long dwell.
- [`83d47e54` → `603eeca7`][d36b] Keep the oscillator continuous inside each physical dwell.
- [`603eeca7` → `f6127876`][d36c] Remove pauses between queued words.
- [`f6127876` → `13775e38`][d36d] Replace filler with useful data and check fractional dwell boundaries.

[diff28]: https://github.com/mirage335-colossus/pumpModem/compare/19b06bed1652019ba460b02d3fc506b6542fab9c...52df89621606c532c7a2986aa1c61b9c6bee50e5
[diff29]: https://github.com/mirage335-colossus/pumpModem/compare/e6fb5d9ddd24e278296d36ae1e3a09656895e69a...373ba1566b21f470347c91842091d4b0297fe90f
[diff30]: https://github.com/mirage335-colossus/pumpModem/compare/373ba1566b21f470347c91842091d4b0297fe90f...4982482a62771fedc7722db56f94141f25364d7e
[diff31]: https://github.com/mirage335-colossus/pumpModem/compare/50756929fe15b51345a310bbbe3a541c9692e9fa...c82444fda9b97c42081f141d2ca4c0207695c1ca
[diff32]: https://github.com/mirage335-colossus/pumpModem/compare/63ce2088068573148f10d64dfee404b357163890...befe360e064bfd0859721e7c3397198b65dcfbfa
[diff33]: https://github.com/mirage335-colossus/pumpModem/compare/4982482a62771fedc7722db56f94141f25364d7e...f5b6f5a70f0c6b28a19b2062054328463a7e3796
[diff34]: https://github.com/mirage335-colossus/pumpModem/compare/be2507515c0a83052bd5865d00e150f0980145b8...5ffe0f822a00e886783c0f0e2a257f9d5393a96e
[diff35]: https://github.com/mirage335-colossus/pumpModem/compare/e7cbb8b0a186748b3ab4014d2d8f63b149715b15...f8804f3cb7334664050c127044ff38ff11351d96
[diff36]: https://github.com/mirage335-colossus/pumpModem/compare/e8722fa9f57b55024b5b17e69798585530c9d916...13775e38cc7a5dcd071f27445f4783f71e0a570c
[diff37]: https://github.com/mirage335-colossus/pumpModem/compare/cce79ccb7a50a41e298fab70bfa318690d4e81fd...ad6fd42c96f54872b238146529af8fa485c89774
[diff38]: https://github.com/mirage335-colossus/pumpModem/compare/ad6fd42c96f54872b238146529af8fa485c89774...4918552f6adb4239eb5e094d8f80d8daef46f609
[d28a]: https://github.com/mirage335-colossus/pumpModem/compare/19b06bed1652019ba460b02d3fc506b6542fab9c...ef50b935d5dd663cf3384802e0cb09e72b628d16
[d28b]: https://github.com/mirage335-colossus/pumpModem/compare/ef50b935d5dd663cf3384802e0cb09e72b628d16...655edf54fdfc5c3b546c2e98c2bdce657fe0dfc7
[d28c]: https://github.com/mirage335-colossus/pumpModem/compare/655edf54fdfc5c3b546c2e98c2bdce657fe0dfc7...52df89621606c532c7a2986aa1c61b9c6bee50e5
[d29a]: https://github.com/mirage335-colossus/pumpModem/compare/e6fb5d9ddd24e278296d36ae1e3a09656895e69a...a9e6b166de5ec364c3f62fa7448c3748131fdd3c
[d29b]: https://github.com/mirage335-colossus/pumpModem/compare/4b546b0b82dcef99fead3af535afaa418c6e90b1...373ba1566b21f470347c91842091d4b0297fe90f
[d30a]: https://github.com/mirage335-colossus/pumpModem/compare/373ba1566b21f470347c91842091d4b0297fe90f...8d0685d83281b2106617c860161fba52485a1f63
[d30b]: https://github.com/mirage335-colossus/pumpModem/compare/d005fcdc23ac15e1cb5100d7342f6dcf2ae85ebb...eb3daa1070a06b63ae2f8584a241d56490897e47
[d30c]: https://github.com/mirage335-colossus/pumpModem/compare/eb3daa1070a06b63ae2f8584a241d56490897e47...4982482a62771fedc7722db56f94141f25364d7e
[d32a]: https://github.com/mirage335-colossus/pumpModem/compare/63ce2088068573148f10d64dfee404b357163890...d005fcdc23ac15e1cb5100d7342f6dcf2ae85ebb
[d32b]: https://github.com/mirage335-colossus/pumpModem/compare/d005fcdc23ac15e1cb5100d7342f6dcf2ae85ebb...4982482a62771fedc7722db56f94141f25364d7e
[d32c]: https://github.com/mirage335-colossus/pumpModem/compare/f5b6f5a70f0c6b28a19b2062054328463a7e3796...befe360e064bfd0859721e7c3397198b65dcfbfa
[d34a]: https://github.com/mirage335-colossus/pumpModem/compare/be2507515c0a83052bd5865d00e150f0980145b8...11421d643567dcd8a0a411eaf9fb6c586a24b3b3
[d34b]: https://github.com/mirage335-colossus/pumpModem/compare/753e27956fabf5270246129fea4d42db77a5acdd...5ffe0f822a00e886783c0f0e2a257f9d5393a96e
[d36a]: https://github.com/mirage335-colossus/pumpModem/compare/e8722fa9f57b55024b5b17e69798585530c9d916...83d47e544c095a5c97a6237dbaef5e9bb4f26487
[d36b]: https://github.com/mirage335-colossus/pumpModem/compare/83d47e544c095a5c97a6237dbaef5e9bb4f26487...603eeca7e1aacfbac298fb3a44261cc63362809e
[d36c]: https://github.com/mirage335-colossus/pumpModem/compare/603eeca7e1aacfbac298fb3a44261cc63362809e...f6127876e2512ba0f17f45590088fce1abc9f3e4
[d36d]: https://github.com/mirage335-colossus/pumpModem/compare/f6127876e2512ba0f17f45590088fce1abc9f3e4...13775e38cc7a5dcd071f27445f4783f71e0a570c
