# pumpModem benchmark · Matrix reception and channels

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 136. Receiving a later transmission

> For Matrix, later transmissions should be receivable after a restart or
> missed message, without saved history or extra on-air bits.
>
> The transmitter should use its scheduled UTC time. The receiver should
> search at least several seconds of clock mismatch in both directions, and
> let the received DATA establish the exact alignment.

## 137. Hearing the adjacent channel

> For Matrix Modem, it may be undesirably possible for a receiver's
> oscillator drift, etc, search, to pick up a transmission that was
> specifically intended not to interfere from an adjacent frequency.
>
> This could be particularly problematic for AMATEUR key users, as everyone
> using the same public key could send confusing messages into the chats of
> users on adjacent frequencies.
>
> Please consider the carrier or shift frequency configured, rounded to the
> nearest interval of the lesser of 40% of the nominal total bandwidth of
> the modulation, or 25Hz. Different rounded frequencies should be different
> FDMA channels. Scheduled FHSS hops would still be on essentially the same
> FDMA channel.
>
> Also, it may be worth adding a CDMA Channels dropdown with options '0
> (default)', '1', '2', up to '10', to similarly keep the chats separate.
> Please implement appropriately.

## 138. Transmitting Matrix test noise

> A 'Transmit noise' button should be added. This should use random
> keystreams and random message content, etc, generated with a temporary key.
> Due to wrong-key, this is not receivable (except that if Helper Carrier is
> used that may be received and shown in the signal browser).
>
> The 'Transmit message' button should be just 'Transmit'.

## 139. What can an observer hear?

> Seems FHSS made the EME transmission more visible to observers... That may
> be a modeling artifact. If so, it would be potentially useful to have a
> more accurate estimate calculated instead.
>
> The FHSS Observer/RX ratio does not seem to change with the number of hops
> as would be expected. Switching between Fake EU and Fake FCC, or switching
> to Fake List with nothing in the list. This correction seems not to have
> been applied to the other presets, etc.

## 140. Naming a channel

> The CDMA Channel dropdown should be editable. This should allow users to
> use, in addition to the recommended channels, their own channel with a
> human readable colloquial name.
>
> Lowercase and numbers only. The CDMA channels should be reduced to
> 5characters max. Might also be helpful to enforce either all alphabetic or
> all numeric. Suggest should provide only random numbered channels, above
> 11, and fill in a random 5characters.

## 141. Trying an SSB radio filter

> Matrix Modem Test suites should have a dropdown for SSB filter...
> equivalent to IC-7100 wide sharp filter having at least a typical ~2.2kHz
> bandwidth. IC-7100 soft filters should be included as well. These should be
> realistic passbands for the IC-7100.
>
> SSB Filter IC-7100 Soft should be the Test Suites default, as many commonly
> available otherwise high quality SSB radios will likely have less than
> ideal, often low order, analog, filters.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 136 | [`987d4ecc` → `fc725095`][diff136] | Run `test_matrix_wire_vectors`, `test_matrix_simulation` and `test_matrix_audio`. Try both clock offsets with and without hopping. After a gap, check each word arrives once at the right address and the next quiet opportunity ends the message. Time alone must never produce DATA. |
| 137 | [`3d66ec0f` → `38b90ba4`][diff137] | Run `test_matrix_simulation --channel-identity`, `test_matrix_wire_vectors`, `test_gui_matrix` and `test_gui_launch_command`. At the same physical offset, recover the intended channel and reject an adjacent one inside the search window. Check narrow and wide frequency boundaries, scheduled hops and matching and mismatched CDMA selections. |
| 138 | [`38b90ba4` → `eb11f0d0`][diff138] | Run `test_matrix_audio --noise`, `test_gui_matrix` and `test_gui_layout`. Check fresh simulated playback across runs, cancellation, the ordinary message draft and the distinction between noise and a receivable message. The public helper may still be detectable. |
| 139 | [`f8804f3c` → `e8722fa9`][diff139] | Run `test_matrix_wire_vectors` and `test_gui_matrix`. Compare EME and terrestrial presets with hopping off, both preset lists and a three-frequency list. Check the displayed ratio against actual DATA and guard times. An unfinished list edit must preserve the last accepted schedule. |
| 140 | [`3d9ae3ba` → `8418fe30`][diff140] | Run `test_gui_matrix --cdma-channel`, `test_gui_launch_command`, `test_gui_layout` and `test_matrix_wire_vectors`. Check 0–10, a name and a five-digit suggestion across editing, launch and reception. Reject mixed names such as `dog25`. Confirm that changing the channel distinguishes transmissions. |
| 141 | [`8418fe30` → `ecb2827e`][diff141] | Run `test_matrix_simulation --ssb-filter` and `test_gui_matrix`. Check the default, bypass and measured edges of the soft and sharp filters at different sample rates. Verify the filter affects signal and noise together, with correct in-band counts, and stays out of Sub9 IQ. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 140. Naming a channel · changes

- [`3d9ae3ba` → `5f994f73`][d140a] Carry editable channel names through the console, launch options and modem.
- [`5f994f73` → `8418fe30`][d140b] Limit the two name formats and make repeated suggestions usable even after an invalid edit.

[diff136]: https://github.com/mirage335-colossus/pumpModem/compare/987d4ecc32cb8e013d08fa0a063bb8596d0496be...fc7250959395fb1f612c715226000c91ad753595
[diff137]: https://github.com/mirage335-colossus/pumpModem/compare/3d66ec0ff9bcdcf90364f0e7c5f5439a3aefb7e9...38b90ba4038d4afc2f7ba9f58f3adae8193a1c31
[diff138]: https://github.com/mirage335-colossus/pumpModem/compare/38b90ba4038d4afc2f7ba9f58f3adae8193a1c31...eb11f0d07926fcbe75606b5df6b8695a2032a7a3
[diff139]: https://github.com/mirage335-colossus/pumpModem/compare/f8804f3cb7334664050c127044ff38ff11351d96...e8722fa9f57b55024b5b17e69798585530c9d916
[diff140]: https://github.com/mirage335-colossus/pumpModem/compare/3d9ae3ba3e16bd647a76cc313ff98bca2593a8b2...8418fe3043321363e4ebf89402292a0f4099c1b1
[diff141]: https://github.com/mirage335-colossus/pumpModem/compare/8418fe3043321363e4ebf89402292a0f4099c1b1...ecb2827eed3a3a13330ed553bcf465d731e7d607
[d140a]: https://github.com/mirage335-colossus/pumpModem/compare/3d9ae3ba3e16bd647a76cc313ff98bca2593a8b2...5f994f73fd5056708c02387a09f07b82341ebb73
[d140b]: https://github.com/mirage335-colossus/pumpModem/compare/5f994f73fd5056708c02387a09f07b82341ebb73...8418fe3043321363e4ebf89402292a0f4099c1b1
