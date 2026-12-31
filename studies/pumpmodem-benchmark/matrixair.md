# pumpModem benchmark · Matrix Modem signals on the air

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 279. Receiving under a wrong-key overlap

> In a crowded office space, very sensitive FSK might pick up on distant
> transmissions, as well as the intended nearby transmissions, as multiple
> users with different keys attempt to transfer files, clipboard content,
> etc, simultaneously.
>
> Please test and quantify the ability of Matrix Modem to receive the
> intended transmission, with overlapping wrong-key transmissions of varying
> relative signal strength, given varying path loss Margin (db) and
> sensitivity, etc.
>
> Please add three dropdowns to the Test Suites to test wrong-key
> overlapping transmissions. Dropdown options are 'skip', 'no overlap',
> '+3dB', '-3dB', '-10dB', '-20dB'. Each dropdown controls whether to do an
> overlap test on the first, second, or third run. First dropdown default is
> '-20db'. Second dropdown default is '-3dB'. Third dropdown default is 'no
> overlap'.
>
> The background noise false admissions tests should ignore these dropdowns.

## 280. Following a hop without losing coherent tones

> Regarding Matrix Modem FSK with FHSS...
>
> This is apparently bouncing between tones, which is strangely not correct.
> Rather, I would expect this to transmit more like regular MFSK at
> something like a 6.25Hz rate using coherent adding of tones. And
> intuitively I would expect that would improve LPI, especially with FHSS
> enabled.

## 281. Avoiding key clicks at the edge of the band

> Regarding Matrix Modem FSK...
>
> Keyclicking sounds may have been heard at some FSK rates. A slightly
> slower transition between FSK tones may be needed to slightly reduce very
> far off-frequency emissions.
>
> It would be best if the FSK generally followed 26dB attenuation outside of
> a 2.8kHz limit for HF by design to minimize off-frequency interference
> caused.
>
> The keyed phase transitions stay in Matrix Modem FSK.

## 282. How much of the message is interleaved?

> In particular, it was found that strong interleaving was not broadly
> implemented, and additional computational ceiling may be needed.
>
> Strong interleaving at least for 50bit messages is quite important. This
> stronger interleaving should be completed for console Matrix Modem FSK,
> etc, as well.
>
> Please improve to use full interleaving for all HF transmissions. Preserve
> explicit settings and show any reduced protection.

## 283. Rechecking the Observer/RX estimate

> Regarding Matrix Modem FSK...
>
> Although the fault (lack of keyed phase transitions) has been eliminated,
> there is some lingering concern the Observer/RX estimator may be
> inaccurate, possibly due to incomplete modeling.
>
> Please implement comprehensive improvements.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 279 | [`1c4e9678` → `3d66ec0f`][diff279] | Run `test_gui_matrix --overlap`, `test_matrix_simulation --overlap` and `test_matrix_simulation --coherent-openings`. Check the three run selections, selected noise-only test behavior and logged cases. Verify the intended word and quiet closure survive a stronger asynchronous wrong-key signal. An unrelated wrong-key pair must not open a message. |
| 280 | [`29126c19` → `cce79ccb`][diff280] | Run `test_matrix_simulation` and `test_matrix_simulation --fhss`. Check short coherent MFSK, retained phase over same-frequency gaps, loss of coherence at actual RF changes, received word order, wrong-key rejection and quiet completion. |
| 281 | [`0c0d1eb9` → `6a27b95a`][diff281] | Run `test_matrix_audio --hf-fsk-spectrum`, `test_matrix_audio --average-power` and `test_matrix_wire_vectors`. Check the software spectrum and power at each rate, keyed phase at changes of tone and reception across word boundaries. These checks cover the generated signal only. |
| 282 | [`12095c4c` → `50d07fb9`][diff282] | Run `test_matrix_interleave --long-fades`, `test_matrix_interleave --late-hf`, `test_matrix_wire_vectors --console-interleave-census` and `test_gui_matrix`. Try 50 bits and longer messages. Check manual choices, warnings about reduced protection and recovery through fades. |
| 283 | [`a52ea2fb` → `ac0c562f`][diff283] | Run `test_matrix_observer` and `test_matrix_wire_vectors`. Compare the estimate with independently rendered samples for ordinary and TO-108 transmissions. Include the diffuse hopping case. The TO-108 comparison uses simulated signals. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 279. Receiving under a wrong-key overlap · changes

- [`1c4e9678` → `7ae6c50f`][d279a] Mix a wrong-key station into the simulated channel at selected relative levels and expose per-run suite choices.
- [`7ae6c50f` → `3d66ec0f`][d279b] Check wanted-message recovery and wrong-key rejection during strong asynchronous FSK overlap.

#### 280. Following a hop without losing coherent tones · changes

- [`29126c19` → `2cd15364`][d280a] Explore shorter symbol windows while keeping the link's existing constraints.
- [`2cd15364` → `d24a88b2`][d280b] Integrate shorter FSK with coherent tone scoring.
- [`d24a88b2` → `37ea4a89`][d280c] Select practical rates for the planned link and improve hopping support.
- [`37ea4a89` → `cce79ccb`][d280d] Add receive checks for coherent phase within a hop, real RF changes and quiet closure.

#### 281. Avoiding key clicks at the edge of the band · changes

- [`0c0d1eb9` → `9f1d1f4a`][d281a] Address the audible clicks and measure the spectrum across HF rates.
- [`366989ee` → `9602649f`][d281b] Adapt the transition to the change in tone frequency.
- [`9602649f` → `6a27b95a`][d281c] Restore keyed phase changes, including on satellites and across interleaved words.

#### 282. How much of the message is interleaved? · changes

- [`12095c4c` → `1400f6e5`][d282a] Interleave longer messages and apply the choice on satellite links.
- [`1400f6e5` → `1a227cc9`][d282b] Handle delayed reception and longer HF pages.
- [`9602649f` → `6a27b95a`][d281c] Carry deeper protection across more Console configurations.
- [`6a27b95a` → `50d07fb9`][d282d] Extend automatic coverage and validate the remaining HF cases.

[diff279]: https://github.com/mirage335-colossus/pumpModem/compare/1c4e9678f49235e411cce815978eae8c338d0f32...3d66ec0ff9bcdcf90364f0e7c5f5439a3aefb7e9
[d279a]: https://github.com/mirage335-colossus/pumpModem/compare/1c4e9678f49235e411cce815978eae8c338d0f32...7ae6c50fd843189de67e6ddd21381acc82e500e8
[d279b]: https://github.com/mirage335-colossus/pumpModem/compare/7ae6c50fd843189de67e6ddd21381acc82e500e8...3d66ec0ff9bcdcf90364f0e7c5f5439a3aefb7e9
[diff280]: https://github.com/mirage335-colossus/pumpModem/compare/29126c19d8e971b1a504023a3e21a95b2c94a8ac...cce79ccb7a50a41e298fab70bfa318690d4e81fd
[d280a]: https://github.com/mirage335-colossus/pumpModem/compare/29126c19d8e971b1a504023a3e21a95b2c94a8ac...2cd1536497a6382ca5681e0002ea42f41d6a6e7a
[d280b]: https://github.com/mirage335-colossus/pumpModem/compare/2cd1536497a6382ca5681e0002ea42f41d6a6e7a...d24a88b273fcc9b9a4443a7e494125afe9abaf75
[d280c]: https://github.com/mirage335-colossus/pumpModem/compare/d24a88b273fcc9b9a4443a7e494125afe9abaf75...37ea4a89ad1a69d79410dd5325b1a096c3c4e864
[d280d]: https://github.com/mirage335-colossus/pumpModem/compare/37ea4a89ad1a69d79410dd5325b1a096c3c4e864...cce79ccb7a50a41e298fab70bfa318690d4e81fd
[diff281]: https://github.com/mirage335-colossus/pumpModem/compare/0c0d1eb945b6d8940f6202871672c02d1d60a8a7...6a27b95adb27829d97bc712540b196609a0d7eb3
[d281a]: https://github.com/mirage335-colossus/pumpModem/compare/0c0d1eb945b6d8940f6202871672c02d1d60a8a7...9f1d1f4a75092124265716fdc551e63b06cbce8e
[d281b]: https://github.com/mirage335-colossus/pumpModem/compare/366989eeee04febba10f6589fa7f789eb6e7200e...9602649f60421190d770f7054486e81e7b20d9f5
[d281c]: https://github.com/mirage335-colossus/pumpModem/compare/9602649f60421190d770f7054486e81e7b20d9f5...6a27b95adb27829d97bc712540b196609a0d7eb3
[diff282]: https://github.com/mirage335-colossus/pumpModem/compare/12095c4cc37dc5e311332fc8c812a7b2ea6df706...50d07fb929076add0dcac44124d1915f031cd666
[d282a]: https://github.com/mirage335-colossus/pumpModem/compare/12095c4cc37dc5e311332fc8c812a7b2ea6df706...1400f6e5047db3eec7bf23095d9337917564a180
[d282b]: https://github.com/mirage335-colossus/pumpModem/compare/1400f6e5047db3eec7bf23095d9337917564a180...1a227cc9ae142bbd01e3efa00f91e625400e1595
[d282d]: https://github.com/mirage335-colossus/pumpModem/compare/6a27b95adb27829d97bc712540b196609a0d7eb3...50d07fb929076add0dcac44124d1915f031cd666
[diff283]: https://github.com/mirage335-colossus/pumpModem/compare/a52ea2fb9cd662929acba5610a57c654b786443f...ac0c562fd52c16d6ee7c9b60b7896ca47833efb4
