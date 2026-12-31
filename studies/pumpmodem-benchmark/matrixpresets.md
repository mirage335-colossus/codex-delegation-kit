# pumpModem benchmark · Matrix Modem settings and displays

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 274. Sub-9 kHz suite coverage

> Please add a boxed test suites area for Sub-9kHz, and add all spreads
> (just the compatible Sub9 None, Sub9 Best, Sub9 Moderate spreads) buttons
> for Sub9kHz GPSDO TCXO and Sub9kHz GPSDO OCXO.
>
> Please use these console configuration dropdown options as the underlying
> basis. TX power 50mW, Loss 109dB, Noise -89dBm/Hz, Carrier frequency
> 8125.00Hz. Oscillator GPSDO TCXO (no oven) or GPSDO OCXO.
>
> Please also add 'HF - All Test Suites' and 'Sub9kHz - All Test Suites'
> buttons.

## 275. Choosing an RF shift at sea

> RF Shift dropdown should also have HF 30MHz, VHF 144MHz, UHF 450MHz,
> presets. The exponent notation is not helpful. Instead, 450,000kHz, would
> be better. Shift oscillators are usually tuned in terms of kHz.
>
> A fixed Doppler adjustment dropdown should be added with 0.000000c, +/-100
> knots, +/-100 mph, +/-100 kph.
>
> Doppler tracking should not be implemented. This is merely a fixed
> adjustment to the shift oscillator frequency. This is not used in the case
> of 0 Hz shift oscillator, which includes that this is not used in the
> Sub9kHz case. The intended purpose is very predictable stable doppler
> shift from very constant, usually slow, motion, such as being out at sea
> (eg. cruise ship).

## 276. Starting with a useful Matrix link

> Please set this as the default Matrix Modem configuration parameters.
>
> ```sh
> ./datapump-gui --modem matrix --tx-power 2mW --path-loss-db 130 \
>   --noise-dbm-hz -137 --extra-margin-db 10 --oscillator crystal \
>   --rf-oscillator ic-7100 --spread-preset ft8-disturbed --waveform auto \
>   --shift 1.4e+07 --carrier auto --oscillator-environment auto
> ```
>
> Please add 130dB and 140dB to the loss dropdown. Noise dropdown should
> have these preferred numbers (MHz and dBm/Hz).
>
> ```
>  1.8  -108      3.5  -118      5.3  -124      7.0  -127
> 10.1  -132     14.0  -137     18.0  -140     21.0  -143
> 24.0  -144     28.0  -146     50.0  -153    144.0  -165
>  420  -173
> ```
>
> These preferred numbers should be ordered earlier in the dropdown options
> than such presets as the EME 5.8GHz dropdown option.
>
> Please add these frequencies in order to the shift dropdown, after the
> preferred numbers, before the presets such as EME 5.8GHz. All in kHz.
>
> ```
> LowFER       164, 169, 172, 175, 177
> MedFER       525
> HiFER ISM    13,553.5, 13,563.5
> Limited ISM  32
> ISM          6,766.5, 6,790.5, 13,560, 26,968.5, 27,268.5,
>              40,664.5, 40,692.5
> EU ISM       169,423.5, 169,448.5
> ```

## 277. Scaling the tone scope across waveform rates

> For the future, it is important that the decoded tones scope view scale
> its downsampling with waveform profile frequency spacing, as keeping this
> at approximately two cycles per duration equivalent to tone spacing (maybe
> four cycles if the tone lasts twice as long as the spacing) is intuitive
> to read.

## 278. Showing the estimate with the Amateur key

> Regarding Matrix Modem...
>
> On the security, keyfile, etc, GUI row, the calculated observer/receiver
> ratio should be stated.
>
> The Observer/receiver ratio is still relevant with the non-private Amateur
> key, as an indication of what more casual observers may or may not
> perceive as interference.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 274 | [`c82444fd` → `63ce2088`][diff274] | Run `test_gui_matrix --sub9-suites`. Compare all six oscillator and spread combinations with Console plans at 50 mW, 109 dB loss, −89 dBm/Hz and 8125.00 Hz. Check the individual buttons, HF and Sub9 groups, overall All Test Suites and logged settings. |
| 275 | [`f261b556` → `cdf422c9`][diff275] | Run `test_gui_matrix` and `test_gui_launch_command`. Compare the displayed kHz, accepted shift and exported settings for each unit and sign. Try zero RF shift, including Sub9kHz. Check that the adjustment stays fixed. |
| 276 | [`ce3bc51b` → `a02790b4`][diff276] | Run `test_gui_matrix` and `test_gui_launch_command`. Compare a fresh launch with the supplied command. Check both new losses, all 13 noise pairs and all 18 added shifts in order. Select HiFER ISM 13,553.5 kHz and verify the accepted link and exported command preserve 13,553,500 Hz. |
| 277 | [`ef50b935` → `655edf54`][diff277] | Run `test_gui_matrix` and `test_matrix_simulation`. Compare profiles with different spacing and hold duration. Check for about two cycles per reciprocal-spacing interval, or about four when a tone lasts twice that interval. |
| 278 | [`5c1e13cb` → `476ce62d`][diff278] | Run `test_gui_matrix`. Compare the same link with Public Amateur and a temporary private key. Try a pending edit, an accepted link and a rejected edit. Check the estimate against `docs/matrix-modem.md` and confirm the key recovery action still fits. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 276. Starting with a useful Matrix link · changes

- [`ce3bc51b` → `1a3a96ac`][d276a] Add the frequency-based noise choices and the intermediate path losses.
- [`c7aab9f3` → `a02790b4`][d276b] Set the initial link and add the LowFER, MedFER, HiFER and ISM presets, retaining fractional kHz in the display and command.

#### 278. Showing the estimate with the Amateur key · changes

- [`5c1e13cb` → `4a459f47`][d278a] Calculate the estimate for the accepted link and display it beside the key status.
- [`4a459f47` → `476ce62d`][d278b] Keep the modeled ratio visible with the public Amateur key as well as a private key.

[diff274]: https://github.com/mirage335-colossus/pumpModem/compare/c82444fda9b97c42081f141d2ca4c0207695c1ca...63ce2088068573148f10d64dfee404b357163890
[diff275]: https://github.com/mirage335-colossus/pumpModem/compare/f261b556fa63fb0a6feffd088eb736642e33d7a6...cdf422c948244208b1761710592267341eb42f72
[diff276]: https://github.com/mirage335-colossus/pumpModem/compare/ce3bc51b5fd1c8a106abd0f0010b7dccbaaca3ed...a02790b4537c13eef904c3a8dde5c0d22d1f2c1f
[d276a]: https://github.com/mirage335-colossus/pumpModem/compare/ce3bc51b5fd1c8a106abd0f0010b7dccbaaca3ed...1a3a96acc454c95bce82abd1f812ad2e0906b7bf
[d276b]: https://github.com/mirage335-colossus/pumpModem/compare/c7aab9f3fd3d3685116e4ff6f2308711ca18a31d...a02790b4537c13eef904c3a8dde5c0d22d1f2c1f
[diff277]: https://github.com/mirage335-colossus/pumpModem/compare/ef50b935d5dd663cf3384802e0cb09e72b628d16...655edf54fdfc5c3b546c2e98c2bdce657fe0dfc7
[diff278]: https://github.com/mirage335-colossus/pumpModem/compare/5c1e13cbd3683f75d91d317a0878221b81c6140e...476ce62deb9a053c343a4feb5208c111492b18c9
[d278a]: https://github.com/mirage335-colossus/pumpModem/compare/5c1e13cbd3683f75d91d317a0878221b81c6140e...4a459f479f3d44426374945413c6f1851531f354
[d278b]: https://github.com/mirage335-colossus/pumpModem/compare/4a459f479f3d44426374945413c6f1851531f354...476ce62deb9a053c343a4feb5208c111492b18c9
