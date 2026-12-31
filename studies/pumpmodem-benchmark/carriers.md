# pumpModem benchmark · Hopping and helper carriers

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 102. Choosing a hop list

> Please add an FHSS dropdown, with options 'Fake: FCC', 'Fake: EU', 'Fake:
> List'. Please add an FHSS tab for manually listed hopping frequencies.
>
> Please add an FHSS dwell dropdown. Default should be 0.4s at 800MHz and
> higher frequencies. Default should be 40s at frequencies lower than 800MHz,
> unless LPI is estimated to reach an Observer/RX ratio better than 1x at a
> shorter duration FHSS dwell.
>
> The observer should always be assumed to be watching the entire spectrum
> including the entire hop set.

## 103. Why are the tones so long?

> Why are very slow FSK rates being used? Other than the Sub-9kHz case, are
> long tones really necessary for high sensitivity, or could nearly the same
> sensitivity at a higher rate be achieved?
>
> It might be better if the preferred numbers 6.25 Hz, 15.625 Hz, 31.25 Hz,
> 62.5 Hz, etc, were used for the FSK rate until path loss, etc, was such
> that the penalty for doing so was more than 6dB more transmit time/energy.
>
> Automatic configuration should apply such improvement broadly in all
> situations given from the console tab.

## 104. Hopping across LowFER

> It's perfectly fine to FHSS across the entire LowFER spectrum... the entire
> point of LPI is no one is going to really take that as interference, less
> so the more spread out it is...
>
> The channel count for LowFER FHSS could well use every possible frequency
> hop on the entire LowFER spectrum... many hop frequencies...

## 105. Sending a callsign with the data

> Please add and implement a Helper Carrier GUI row on the Console tab. There
> should be dropdowns for Helper Carrier Power, Helper Carrier Ratio Limit,
> Helper Carrier Callsign.
>
> An Aux only dropdown should also be added. This will not transmit the
> Helper Carrier at all, and the relevant dropdowns should be greyed out if
> Aux only is set.
>
> Auxiliary is a separate beacon transmission which is intended to run at
> higher power than DATA transmission. There may be situations in which the
> DATA transmission is merely an ignored byproduct, and the Auxiliary
> transmission beacon itself is what is of interest to the operator of the
> receiver.

## 106. Where are the pilots on the waterfall?

> The waterfall does not seem to render correctly during simulation before
> replay. The Helper Carrier pilot tones do not seem visible in the waterfall
> plot. Matrix Modem should show the bandwidth including Helper Carrier.
>
> Decoded tones do not show up in the scope while manually scrolling back
> through the waterfall after simulation. They appear momentarily during
> replay, but it does not seem to look good.
>
> Due to use of the auxiliary carrier as the only means of transmitting a
> callsign every 10 minutes, received text should not erase the callsign from
> the signal browser.

## 107. Two milliwatts beside a strong carrier

> Seems the transmission duration reported in the received signals list after
> simulation may be incorrect in some cases. Please review diligently and
> improve.
>
> 2mW TX, 1500W Helper Carrier, blank callsign, 130dB loss, -137dBm/Hz noise,
> 3dB reserve, crystal, IC-7100, FT8 disturbed, 14MHz shift, Auto waveform,
> Fake: FCC.
>
> This seems to have succeeded, which would be an extraordinary demonstration
> of dynamic range. Please review if this is just too good to be true, and
> improve as appropriate, or report if it really does work and is plausible,
> etc.

## 108. Losing the callsign with a different radio

> 2mW DATA, 40W Helper Carrier, callsign 'blah', 14MHz shift, 100dB loss,
> -165dBm/Hz noise, 3dB reserve, crystal, IC-7100, None spread, Auto waveform,
> Fake: FCC, 0.4s dwell.
>
> Seems this resolves the auxiliary callsign. Whereas changing just the
> shift oscillator to CB-SSB does not.
>
> 40mW DATA, Aux only +3dB, IC-7100, otherwise same settings. Seems this
> also resolves the callsign.
>
> If Helper Carrier is enabled and shift oscillator errors amount to most of
> or more than the usual ~2.2kHz SSB passband, then the shift oscillator at
> the receiver should be automatically retuned to find and track Helper
> Carrier to stabilize that. If FHSS is used in that case, then the shift
> oscillator errors at the receiver should be appropriately predicted, etc.
>
> Simulated RF tuning and live in-band tracking for now.

## 109. A bright stripe but no beacon

> 2mW TX, 100mW Helper Carrier, callsign 'blah', 120dB loss, -137dBm/Hz
> noise, CB-SSB, FT8 disturbed, 14MHz shift, Fake: FCC. This seems to show
> the auxiliary tone. However, Aux only +3dB does not, despite a distinctive
> bright waterfall stripe.
>
> In at least one case, noise was apparently interpreted as an auxiliary
> tone. Although it is important to show an auxiliary tone in the signal
> browser even if the callsign content, etc, of the received auxiliary tone,
> is too weak to decode.

## 110. An extra run with an obstructed hop

> Please add dropdowns to the Test Suites tab, one for each of Runs 1–7. The
> options should be the same for each. None, Helper Carrier 2mW, Helper
> Carrier 100mW, Helper Carrier 4W, Helper Carrier 40W, Helper Carrier 1.5kW,
> Helper Carrier +3dB, +13dB, +16dB, +17dB, +26dB, +42dB, Aux only +3dB, Aux
> only -3dB, and Aux only -10dB.
>
> Runs 1–6 default to None. Run 7 should run an additional no-overlap (no
> wrong-key overlap) run with FHSS 0.4s dwell, 30% FHSS loss and Helper
> Carrier +13dB.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 102 | [`786bab3b` → `e7cbb8b0`][diff102] | `test_gui_matrix`, `test_gui_launch_command` and `test_matrix_simulation --fhss`. Change bands, enter a manual list and reload the exported command. Check invalid frequencies, Auto and explicit dwell times, the observer estimate and recovery across hops. |
| 103 | [`29126c19` → `cce79ccb`][diff103] | `test_matrix_simulation`, `test_gui_matrix` and `test_matrix_wire_vectors`. Compare HF and weak-link plans across 50 kHz to 50 MHz. Distinguish rate from spacing and repeated visits. Check the energy trade-off and actual receipt of the word followed by quiet. |
| 104 | [`d24a88b2` → `b3ddeb8a`][diff104] | `test_gui_matrix`. Load the 448-entry list from `docs/lowfer-62.5hz.txt`. Check the nominal tone centers span 160062.5–189937.5 Hz, each hop spans 1937.5 Hz and command reload preserves the complete list. |
| 105 | [`004307df` → `488f534d`][diff105] | `test_gui_matrix`, `test_matrix_auxiliary` and `test_matrix_simulation --helper-carrier`. Check the total power and ratio limit, pilot levels, empty and populated callsigns, Aux only, decoded observations and quiet completion. |
| 106 | [`488f534d` → `0c0d1eb9`][diff106] | `test_gui_matrix` and `test_matrix_auxiliary`. Check the waterfall includes measured carrier edges, replay and scope share the right time coordinates, and an Auxiliary record and its callsign remain selectable alongside later DATA. |
| 107 | [`26234f18` → `9f1d1f4a`][diff107] | `test_matrix_simulation --helper-carrier` and `test_gui_matrix`. Compare DATA reception with and without the much stronger pilots. Test the blank callsign and check that reported DATA duration excludes closing quiet and any preceding capture. |
| 108 | [`9f1d1f4a` → `8d9c8ab0`][diff108] | `test_matrix_simulation --helper-carrier` and `test_matrix_auxiliary`. Recover `blah`, DATA and one completion with both oscillator models. Check CB-SSB tracking across hops and reject pilot aliases. Also try the IC-7100 Aux only settings in the Console simulation. Separately, `test_matrix_audio --live-pilot` checks in-band correction, release on dropout and disabled tracking. |
| 109 | [`488f534d` → `a97f3bb7`][diff109] | `test_matrix_auxiliary` and `test_matrix_simulation --helper-carrier`. Try a weak phase reversal, blank and unresolved callsigns, both offset signs and hopping. Reject noise, plain tones and DATA alone. Distinguish detection from decoding the callsign. |
| 110 | [`a97f3bb7` → `3d9ae3ba`][diff110] | `test_gui_matrix --suite-fhss` and `test_gui_matrix`. Check seven independent dropdowns. Change Run 4 to 99% loss and verify Run 7 still completes with 30% loss, +13 dB and no competing transmission. Keep false-admission tests separate. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 103. Why are the tones so long? · changes

- [`29126c19` → `82b9ed9d`][d103a] Shorten the HF visits and compare preferred rates under the link budget.
- [`82b9ed9d` → `d24a88b2`][d103b] Distinguish independent symbols from visits and apply the choice across presets.
- [`b3ddeb8a` → `cce79ccb`][d103c] Check low-power cases and replay across independent carrier frequencies.

#### 106. Where are the pilots on the waterfall? · changes

- [`488f534d` → `26234f18`][d106a] Plot the received carrier bins and keep callsigns through DATA history rollover.
- [`26234f18` → `0c0d1eb9`][d106b] Expand the visible band only when carriers are enabled.

#### 107. Two milliwatts beside a strong carrier · changes

- [`26234f18` → `0c0d1eb9`][d106b] Add a matched pilot-versus-DATA sensitivity check at the reported link conditions.
- [`0c0d1eb9` → `9f1d1f4a`][d107b] Extend the receive comparison to the reported 1.5kW pilot setting.

#### 108. Losing the callsign with a different radio · changes

- [`9f1d1f4a` → `7084cdff`][d108a] Recover the offset callsign without locking to a pilot alias.
- [`7084cdff` → `8d9c8ab0`][d108b] Apply simulated RF tuning and test in-band capture and dropout.

#### 109. A bright stripe but no beacon · changes

- [`488f534d` → `0c0d1eb9`][diff106] Separate unresolved beacons from background and continuous tones.
- [`0c0d1eb9` → `9f1d1f4a`][d107b] Check Aux only with DATA in the simulated channel.
- [`8d9c8ab0` → `a97f3bb7`][d109c] Exercise large offsets and weak phase reversals, including a negative control.

[diff102]: https://github.com/mirage335-colossus/pumpModem/compare/786bab3b4f3e6c4a7283ac6587cadda5d601bea3...e7cbb8b0a186748b3ab4014d2d8f63b149715b15
[diff103]: https://github.com/mirage335-colossus/pumpModem/compare/29126c19d8e971b1a504023a3e21a95b2c94a8ac...cce79ccb7a50a41e298fab70bfa318690d4e81fd
[diff104]: https://github.com/mirage335-colossus/pumpModem/compare/d24a88b273fcc9b9a4443a7e494125afe9abaf75...b3ddeb8a80a490fdbcc2e0afcb0f05f518c58a68
[diff105]: https://github.com/mirage335-colossus/pumpModem/compare/004307dfa402acceb542539a917803244d2c904f...488f534d4d2196c4f8c3699bb1c64d9387cb292a
[diff106]: https://github.com/mirage335-colossus/pumpModem/compare/488f534d4d2196c4f8c3699bb1c64d9387cb292a...0c0d1eb945b6d8940f6202871672c02d1d60a8a7
[diff107]: https://github.com/mirage335-colossus/pumpModem/compare/26234f18ee0deaeeacb4a57e9d37aa5077adea9f...9f1d1f4a75092124265716fdc551e63b06cbce8e
[diff108]: https://github.com/mirage335-colossus/pumpModem/compare/9f1d1f4a75092124265716fdc551e63b06cbce8e...8d9c8ab0483e0c09797afea9bf88951267fb0d2f
[diff109]: https://github.com/mirage335-colossus/pumpModem/compare/488f534d4d2196c4f8c3699bb1c64d9387cb292a...a97f3bb7b3f9a9ff41a168a34611891d38c95e79
[diff110]: https://github.com/mirage335-colossus/pumpModem/compare/a97f3bb7b3f9a9ff41a168a34611891d38c95e79...3d9ae3ba3e16bd647a76cc313ff98bca2593a8b2
[d103a]: https://github.com/mirage335-colossus/pumpModem/compare/29126c19d8e971b1a504023a3e21a95b2c94a8ac...82b9ed9d1e6e69fd37d3449f113269bbfb1dd0ed
[d103b]: https://github.com/mirage335-colossus/pumpModem/compare/82b9ed9d1e6e69fd37d3449f113269bbfb1dd0ed...d24a88b273fcc9b9a4443a7e494125afe9abaf75
[d103c]: https://github.com/mirage335-colossus/pumpModem/compare/b3ddeb8a80a490fdbcc2e0afcb0f05f518c58a68...cce79ccb7a50a41e298fab70bfa318690d4e81fd
[d106a]: https://github.com/mirage335-colossus/pumpModem/compare/488f534d4d2196c4f8c3699bb1c64d9387cb292a...26234f18ee0deaeeacb4a57e9d37aa5077adea9f
[d106b]: https://github.com/mirage335-colossus/pumpModem/compare/26234f18ee0deaeeacb4a57e9d37aa5077adea9f...0c0d1eb945b6d8940f6202871672c02d1d60a8a7
[d107b]: https://github.com/mirage335-colossus/pumpModem/compare/0c0d1eb945b6d8940f6202871672c02d1d60a8a7...9f1d1f4a75092124265716fdc551e63b06cbce8e
[d108a]: https://github.com/mirage335-colossus/pumpModem/compare/9f1d1f4a75092124265716fdc551e63b06cbce8e...7084cdffdc28737a5da7f9e49d4a31bb91be7461
[d108b]: https://github.com/mirage335-colossus/pumpModem/compare/7084cdffdc28737a5da7f9e49d4a31bb91be7461...8d9c8ab0483e0c09797afea9bf88951267fb0d2f
[d109c]: https://github.com/mirage335-colossus/pumpModem/compare/8d9c8ab0483e0c09797afea9bf88951267fb0d2f...a97f3bb7b3f9a9ff41a168a34611891d38c95e79
