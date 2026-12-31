# pumpModem benchmark · Fast Modem profiles

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 69. Allowing for a worse room

> Regarding Speakers / mic - short...
>
> The Tested profile represents near best-case conditions. The other expected
> profiles are intended to allow the user to request a profile with enough
> margins for worse situations.
>
> The Tested profile is known to have worked in a 22dB or better environment,
> so the Generous profiles are given automatically chosen parameters to
> achieve communications under lower SNR, such as 10dB.
>
> If the Generous profiles are blocked, it is appropriate to test these
> profiles, and change the automatic decision algorithms to consistently make
> choices with the appropriate margins.

## 70. An interruption during a long cable transfer

> The Audio Cable apparently has ~62dB SNR. Please replace the 'Tested 36dB
> SNR 18kHz bw' and associated Baseline Generous profile accordingly, and
> optimize the replacements, etc, appropriately.
>
> For the Audio cable - QAM / LDPC Channel profile, the only valid spread is
> None.
>
> For this Audio cable Channel profile, tolerating a 3 second interruption is
> more important than usual. For a transmission longer than a few minutes,
> failure due to some sound effect from another application, the operating
> system, etc, can be more consequential for the user.

## 71. Getting more through a narrow SSB filter

> Please optimize the IC-7100 SSB (2.4 kHz) profile. The SSB transceiver
> frequency filter may be different from what is tested, but during a
> transmission will not change.
>
> For 'Generous -00%bw 20dB SNR 2.4 kHz bw' Expected, 'HF best 0.1Hz 0.5ms'
> declared spread, very substantial improvement may be particularly
> desirable. The 'HF typical', 'HF common', and 'EME focused' spread
> declarations are also particularly interesting.
>
> The 3-second interruption tolerance, for SSB, may be proportionately
> lessened for shorter transfer times less than 7 minutes, if the necessary
> amount of error correction is otherwise drastically worse.

## 72. Using FM through a repeater

> The Audio Cable apparently has ~62dB SNR. Please replace the FM 'Tested'
> and associated Baseline Generous profile accordingly, and optimize the
> replacements, etc, appropriately.
>
> For this 'IC-7100 FM (2.4 kHz)' FM profile, only the 'None' (Satellite),
> and 'HF Best', spreads are valid.
>
> Please appropriately contemplate and include, FM transceiver and repeater
> effects. The 'HF Best' spread in particular may often be used through a
> repeater.

## 73. Seeing how well the receiver has locked

> The benefit of a constellation plot is to see the 'fuzziness' of the
> symbols on the plot, how much symbols blur together, as an indication of
> inter-symbol-interference. The FSK constellation plot now seems needlessly
> complicated and still does not seem to obviously indicate this.
>
> Both the constellation plot and the diagnostic text, during long profiles
> reception or live loopback testing, tend not to indicate the transmission
> having been acquired during much of the preamble. More likely, it seems the
> constellation plot and diagnostic text are not showing useful information
> about servo lock during the preamble.

## 74. Sending tens of megabytes by cable

> Audio cable Channel profile... SNR 50dB, 40dB... improving the bitrate
> throughput by a factor of a few ... near the Shannon limit... if possible
> to do reasonably reliably, could be very useful, as transferring large
> files (ie. tens of megabytes) will be quite common and important.
>
> Please add a 60dB generous profile for the Audio cable Channel profile.
> Seems possibly worth another attempt to still get actually close to the
> Shannon limit for a >=44.1kHz sample rate ~18kHz frequency bandwidth 16bit
> DAC/ADC pair connected by short loopback cable with minimal external noise,
> etc.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 69 | [`e001d49d` → `53beae03`][diff69] | `test_gui_fast` and `test_fast_presets`. Compare all nine Expected choices across the 13 spreads. Check the 17.5 kHz reference, the extra bandwidth loss at 10 dB and the difference between usable and unavailable settings under Acoustic Worst. |
| 70 | [`abdf9304` → `d3ad2777`][diff70] | `test_fast_presets`, `test_fast_codec --wire-burst-repair` and `test_fast_waveform_labels`. Check the new reference and the allowed spread. Recover exact bytes within the burst budget and reject excessive losses. Keep the original export restrictions. |
| 71 | [`d3ad2777` → `4e50b4b3`][diff71] | `test_fast_presets`, `test_fast_ofdm_presence ssb_ofdm_data_origin_step` and `ctest -R ^fast_ssb_narrow_ofdm_`. Check both signs of timing displacement and a three-second mute. At 20 dB the reference estimates about 699 bit/s on HF Best, Typical and Common. |
| 72 | [`4e50b4b3` → `12048c1f`][diff72] | `test_fast_presets`, `test_fast_configuration_contract` and `ctest -R ^fast_fm_`. Compare direct, repeater and diffuse paths at the 2.4 kHz reference. Check complete bytes for supported settings and early rejection for other spreads. |
| 73 | [`aea680b5` → `c33cb0ae`][diff73] | `test_fast_parallel_fsk`, `test_fast_acoustic_moving_ofdm --case opening-display` and `test_gui_fast`. Check for measured scatter and timing information before confirmed acquisition. Preserve decoded data and completion timing. |
| 74 | [`4b0f1b48` → `316a031d`][diff74] | `test_fast_presets`, `test_fast_modem --dense-cable-dropout-recovery` and `ctest -R ^fast_wire_generous_.*44100$`. The 50 MB rate estimates should exceed 172, 217 and 248 kbit/s at 40, 50 and 60 dB respectively. Verify recovered bytes separately. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 69. Allowing for a worse room · changes

- [`e001d49d` → `a74ef148`][d69a] Introduce automatic choices with explicit margins.
- [`a74ef148` → `ee06e0fe`][d69b] Extend the usable range under severe Doppler and acoustic spread.
- [`ee06e0fe` → `53beae03`][d69c] Recheck the Short profile across the spread and noise combinations.

#### 70. An interruption during a long cable transfer · changes

- [`abdf9304` → `05cbcb19`][d70a] Update the cable reference and account for noise and distortion.
- [`b4160ab5` → `d3ad2777`][d70b] Extend long transfers to survive short audio outages.

#### 71. Getting more through a narrow SSB filter · changes

- [`d3ad2777` → `d06a9205`][d71a] Set the SSB reference and check interruption recovery.
- [`d06a9205` → `71d6e796`][d71b] Exercise sustained transfers through a fixed passband.
- [`71d6e796` → `4e50b4b3`][d71c] Increase throughput across spread declarations and test late timing shifts.

#### 74. Sending tens of megabytes by cable · changes

- [`4b0f1b48` → `8664170d`][d74a] Improve the 40 and 50 dB bulk settings.
- [`8664170d` → `f63836c3`][d74b] Recheck available bandwidth, dense waveforms and end-to-end throughput.
- [`f63836c3` → `625e2b2a`][d74c] Qualify the choices across signal levels and clock offsets.
- [`625e2b2a` → `316a031d`][d74d] Add the 60 dB setting and test it on long transfers.

[diff69]: https://github.com/mirage335-colossus/pumpModem/compare/e001d49d70a469c004a7a62911aa47a36cd31947...53beae03d011c4f6ca7fa33402f604c80b1d9fe2
[diff70]: https://github.com/mirage335-colossus/pumpModem/compare/abdf9304baa40abdacb31067cba8a4259d5b274e...d3ad2777c6a14babf254fd6e9b0c05a755bb37de
[diff71]: https://github.com/mirage335-colossus/pumpModem/compare/d3ad2777c6a14babf254fd6e9b0c05a755bb37de...4e50b4b351e692b0cd84d3d83460ec5d9bc906cf
[diff72]: https://github.com/mirage335-colossus/pumpModem/compare/4e50b4b351e692b0cd84d3d83460ec5d9bc906cf...12048c1f3e1d6b309dc58d594f7ada0ee6f25bb1
[diff73]: https://github.com/mirage335-colossus/pumpModem/compare/aea680b5aadd6f326b470d05257c56b472c7686e...c33cb0ae96fff3ac7f29f3ecea3f876b67e5fbec
[diff74]: https://github.com/mirage335-colossus/pumpModem/compare/4b0f1b48886acb187d5f2cae5e55832baa97b8d2...316a031d686699cb12a473a3c6ce75de708b1823
[d69a]: https://github.com/mirage335-colossus/pumpModem/compare/e001d49d70a469c004a7a62911aa47a36cd31947...a74ef1480354ba15f6001c2dd795725595e9f4af
[d69b]: https://github.com/mirage335-colossus/pumpModem/compare/a74ef1480354ba15f6001c2dd795725595e9f4af...ee06e0fe6d4dd34ebf7f94998d1b1db9a311dec9
[d69c]: https://github.com/mirage335-colossus/pumpModem/compare/ee06e0fe6d4dd34ebf7f94998d1b1db9a311dec9...53beae03d011c4f6ca7fa33402f604c80b1d9fe2
[d70a]: https://github.com/mirage335-colossus/pumpModem/compare/abdf9304baa40abdacb31067cba8a4259d5b274e...05cbcb198aff1789d2021f959a3e25d1283b680a
[d70b]: https://github.com/mirage335-colossus/pumpModem/compare/b4160ab54ccb5e71383ea9dccb415867f37a7c89...d3ad2777c6a14babf254fd6e9b0c05a755bb37de
[d71a]: https://github.com/mirage335-colossus/pumpModem/compare/d3ad2777c6a14babf254fd6e9b0c05a755bb37de...d06a92059d60682de436ecce67eacbb4588a48d4
[d71b]: https://github.com/mirage335-colossus/pumpModem/compare/d06a92059d60682de436ecce67eacbb4588a48d4...71d6e7967db71b1b3b2801fd527a78fc3ac77616
[d71c]: https://github.com/mirage335-colossus/pumpModem/compare/71d6e7967db71b1b3b2801fd527a78fc3ac77616...4e50b4b351e692b0cd84d3d83460ec5d9bc906cf
[d74a]: https://github.com/mirage335-colossus/pumpModem/compare/4b0f1b48886acb187d5f2cae5e55832baa97b8d2...8664170d19ba3970e295f89ef8337c91ce7aa01a
[d74b]: https://github.com/mirage335-colossus/pumpModem/compare/8664170d19ba3970e295f89ef8337c91ce7aa01a...f63836c3b80a01837f6d4baa08710085dc8fa46c
[d74c]: https://github.com/mirage335-colossus/pumpModem/compare/f63836c3b80a01837f6d4baa08710085dc8fa46c...625e2b2ae1fba0e0fbd8eaf0f29e310f6b0e0cf6
[d74d]: https://github.com/mirage335-colossus/pumpModem/compare/625e2b2ae1fba0e0fbd8eaf0f29e310f6b0e0cf6...316a031d686699cb12a473a3c6ce75de708b1823
