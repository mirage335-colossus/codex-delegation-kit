# pumpModem benchmark · Fast transmission and reception

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 127. Which FSK choices are left?

> The GUI apparently still shows other FSK constellations available.
>
> Please add and reduce the FSK tones/rate/spacing constellations for Fast
> Modem to only the following...
>
> 4-31.25spacing_31.25rate-FSK, 2-62.5spacing_31.25rate-FSK.
>
> Other FSK constellations are not considered worth the processing, coherent
> SNR, etc.

## 128. Trying more spread

> Expected bitrate throughput seems low in many cases. OFDM may be helpful
> and worth testing. Any declared spread disables Expected SNR.
>
> OFDM should adapt appropriately with declared spread. Apparently spread
> more than HF common is not supported. Please appropriately extrapolate,
> simulate, test, etc, configuration changes needed at higher amounts of
> spread.
>
> HF moderate is still not supported for Speakers / microphone channel
> profile. Again, FSK is a last resort, faster QAM is preferred.

## 129. Reacquiring constellation lock

> Please remove the 8b/10b, EFM, and EFMPlus line codes, as the Arbitrary
> Line coding is apparently efficient, well developed, and well used.
>
> Please remove the force disable option for differential encoding, and
> mention in documentation that this is because differential encoding is a
> needed assurance for (re)acquiring correct constellation lock
> unambiguously.

## 130. A recording on a cassette

> Someone might connect a tape recorder to a radio receiver, and carry the
> tape recorder over to the desktop PC needing the file, etc.
>
> Please add a randomly generated confidentiality shredding key for Fast
> Modem. Use a new key for each transmission, only at the beginning. The
> transmission must remain pure ciphertext. This must not reduce the entropy
> from the keyfile.
>
> The GUI should show the epoch as YYYY-MM-DD followed by the remaining
> base10 digits of seconds, so the user can write that on the tape cassette
> with a pencil, and enter that same time on the receiver side.

## 131. Signing a short message

> Fast Modem AMATEUR signing keys should no longer use ECC. Signing keys must
> not use up or otherwise reduce entropy needed for Serpent.
>
> Private keyfiles should include symmetric signing keys. Keyfile generation
> should now also generate a '.pub' keyfile, which would only include
> signature verification authentication public keys.
>
> For smaller messages, up to 128bytes, symmetric signature alone may be
> transmitted. For messages larger than 128bytes, and for files, SQIsign-I
> signature must always be transmitted.
>
> SQIsign-V, Falcon-1024, ML-DSA-44 signatures should each be transmitted,
> in addition to the other signatures, if all signatures together increase
> transmit duration by no more than 10% over the transmit duration without
> signatures. RSA-4096 only if all four of the other asymmetric signatures
> would also have been transmitted and the same 10% limit is still met.
>
> Encrypted non-AMATEUR transmissions may rely on the symmetric signature.
> The receiver should also use these signatures if transmitted.

## 132. A message arrived despite a gain problem

> The Fast Modem GUI provided test suite log needs to provide at least the
> diagnostic information about Exclusive mode volume control mentioned in the
> signal browser. It is important to be able to run the entire test suite and
> effectively include the list of failures in which messages were still
> received but volume control did not work as intended.

## 133. Exclusive recording on Windows

> Regarding Fast Modem Exclusive mode...
>
> Please diligently ensure the volume control corrections are all
> appropriately applied for MSWindows as well...

## 134. Waiting to transmit

> Before Fast Modem transmits, this is quite slow... 'Preparing fast
> transmission...' .
>
> Exclusive mode (or at least Audio cable) fails with 'cannot open exclusive
> output' .
>
> Please improve as appropriate. Exclusive mode volume control is important
> for audio cable use, given the unusually important need to maximize dynamic
> range to maximize bitrate throughput.

## 135. Switching channel profiles

> For Fast Modem...
>
> Default upon opening app should be Fast Modem, Speakers / mic - short,
> Acoustic worst 0.5Hz 35ms declared spread, Auto: Generous -20%bw 10dB SNR
> 17.5kHz bw. Speakers / mic should be Acoustic worst, 10dB. IC-7100 FM and
> SSB should be HF Best, 30dB. Audio cable should be 40dB.
>
> Search margin (ie. 1x/3x) should be hidden unless Developer mode is checked.
>
> Shift frequency should be hidden if Audio cable, Speakers / microphone,
> or Speakers / microphone - short Channel profile is selected unless
> Developer mode is checked.
>
> Doppler spread for Audio cable Channel profile should be hidden.
>
> Mark tape should be forced disabled and greyed out unless Developer mode
> is checked.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 127 | [`b64fb966` → `15ea4780`][diff127] | Run `test_fast_fsk_profile_contract`, `test_gui_fast` and `ctest -R ^fast_cli$`. Check the two mode IDs, bandwidths and bit rates. Reject a retired selection through the command line as well as the profile parser. |
| 128 | [`dbbf6ed3` → `d0849058`][diff128] | Run `test_fast_presets`, `test_fast_acoustic_moving_ofdm`, `test_fast_parallel_fsk` and `ctest -R ^fast_fsk_acoustic_short_diffuse_4$`. Verify selection at multiple spreads, throughput and exact recovery under multipath. Include a spread where QAM is no longer usable. |
| 129 | [`b1164bd6` → `bdd863f8`][diff129] | Run `test_fast_line_code`, `test_gui_fast` and `ctest -R ^fast_cli$`. Round-trip arbitrary coding, reject retired wire identities and verify the old differential override cannot take effect. Check the explanation given to operators. |
| 130 | [`bdd863f8` → `94692b63`][diff130] | Run `test_fast_session --tape-replay`, `test_fast_source_bootstrap_contract` and `test_gui_fast`. Recover the authenticated file from recorded audio at the entered epoch. Check fresh opening material, rejection of incomplete openings, invalid dates and return to automatic live reception. Review the documented limits of tape erasure. |
| 131 | [`c6904dd9` → `3fb5806b`][diff131] | Run `test_fast_amateur_key`, `test_fast_public_security` and, on Linux, `test_keyfile_entropy`. Check 128 and 129 original bytes, a small file, verification-only keys, damaged signatures, private transfers and independent entropy. Also test additions just below and above 110% of the same unsigned airtime. Count preamble, coding, padding and terminal. Exclude silent drain. Keep mandatory SQIsign-I even over budget. |
| 132 | [`20a29b1c` → `088e92ab`][diff132] | Run `test_gui_fast_live --suite-loopback`, `test_fast_capture_gain_policy` and `test_gui_fast`. Compare the signal record and suite log when gain is unavailable or control is relinquished. Keep the received text. Shared input must avoid a spurious gain failure. |
| 133 | [`a015f2ac` → `0b0c6279`][diff133] | On Windows run `test_windows_wasapi_contract`. Use its simulated endpoints to check paired channel changes, gain limits, missing readback, restoration and preamble decisions when old samples are still buffered. |
| 134 | [`063fe16c` → `d6ee3c2e`][diff134] | Run `test_gui_fast_live --audio-reconfiguration`, `test_fast_session --receive-time-reference` and `test_gui_fast`. Check blocked output, recovery, independent input selection and restoration of gain. Compare the start delay and timestamp with and without tape marks. |
| 135 | [`27807d25` → `aea680b5`][diff135] | Run `test_gui_fast` and `test_fast_presets`. Check launch and switch through all five profiles with Developer mode on and off. Normally only SSB and FM show Shift frequency and none show Search margin. Cable Doppler stays hidden in both modes. Try editing hidden settings and leave Developer mode with Mark tape checked. Verify the next transmission honors the controls. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 128. Trying more spread · changes

- [`dbbf6ed3` → `633ae735`][d128a] Restore throughput on the acoustic path.
- [`633ae735` → `1625aece`][d128b] Adapt the OFDM path and its acquisition checks.
- [`1625aece` → `d0849058`][d128c] Extend the supported spread range through the transition to parallel FSK.

#### 129. Reacquiring constellation lock · changes

- [`b1164bd6` → `079b07f3`][d129a] Retire the three line codes and reject obsolete identifiers.
- [`079b07f3` → `bdd863f8`][d129b] Remove the forced disable option and document the reacquisition requirement.

#### 133. Exclusive recording on Windows · changes

- [`a015f2ac` → `174e77f3`][d133a] Correct how exclusive capture discovers and adjusts gain on Windows.
- [`174e77f3` → `0b0c6279`][d133b] Exercise edge cases in channel control and the timing of gain changes.

[diff127]: https://github.com/mirage335-colossus/pumpModem/compare/b64fb9667d097796890b46d044f3f659e78b6ae3...15ea478005483df589ecdee15c5a979b95e89900
[diff128]: https://github.com/mirage335-colossus/pumpModem/compare/dbbf6ed33f3b8bab633e792be320f3ae93f8c4c8...d08490582489271962990f4422f3b7834abce5e0
[diff129]: https://github.com/mirage335-colossus/pumpModem/compare/b1164bd65c6d80a85b1a05664ebea0448f677801...bdd863f85aee3ec2d68dd136fab39ceb59c9e192
[diff130]: https://github.com/mirage335-colossus/pumpModem/compare/bdd863f85aee3ec2d68dd136fab39ceb59c9e192...94692b6343cf622af20ddcb0b2b6d16c316d9265
[diff131]: https://github.com/mirage335-colossus/pumpModem/compare/c6904dd9d99577007e82123ce70f3c09bbd2d26e...3fb5806b9fca1b75f3c898b62edff2d3ba969847
[diff132]: https://github.com/mirage335-colossus/pumpModem/compare/20a29b1c8ca38ab8880e84719440fb2807e23f3f...088e92ab0d25149a051c3bed56817a8261bac677
[diff133]: https://github.com/mirage335-colossus/pumpModem/compare/a015f2ac762bf8737e407db0c7fdfa73627a1080...0b0c62798ed3836cc126b4ededc4512b35cfe35a
[diff134]: https://github.com/mirage335-colossus/pumpModem/compare/063fe16c27e403bbb0960fd971db820910807c71...d6ee3c2ed43c254cf7f3bf1b2105043c0b38dd09
[diff135]: https://github.com/mirage335-colossus/pumpModem/compare/27807d252b9f69afa96e979043a26a31937b98d2...aea680b5aadd6f326b470d05257c56b472c7686e
[d128a]: https://github.com/mirage335-colossus/pumpModem/compare/dbbf6ed33f3b8bab633e792be320f3ae93f8c4c8...633ae735110ce788fd7d424927db52e416612198
[d128b]: https://github.com/mirage335-colossus/pumpModem/compare/633ae735110ce788fd7d424927db52e416612198...1625aecec2fbcefe8ed7b8d3b37ff8ed261e8576
[d128c]: https://github.com/mirage335-colossus/pumpModem/compare/1625aecec2fbcefe8ed7b8d3b37ff8ed261e8576...d08490582489271962990f4422f3b7834abce5e0
[d129a]: https://github.com/mirage335-colossus/pumpModem/compare/b1164bd65c6d80a85b1a05664ebea0448f677801...079b07f32047d1395527fb0229b03ff4742ef13a
[d129b]: https://github.com/mirage335-colossus/pumpModem/compare/079b07f32047d1395527fb0229b03ff4742ef13a...bdd863f85aee3ec2d68dd136fab39ceb59c9e192
[d133a]: https://github.com/mirage335-colossus/pumpModem/compare/a015f2ac762bf8737e407db0c7fdfa73627a1080...174e77f39a207167f2f7d1f638845aae28ffe405
[d133b]: https://github.com/mirage335-colossus/pumpModem/compare/174e77f39a207167f2f7d1f638845aae28ffe405...0b0c62798ed3836cc126b4ededc4512b35cfe35a
