# pumpModem benchmark · Matrix FSK detector prototype

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
Use the standalone experiment in a disposable copy of
`_appraisal/algorithms-matrixModem/detector-ui` within the starting tree.
Follow its README for the native FLTK build. Supply OpenSSL 3 locally.
Run each option below with `matrix-detector-mockup` from that build.
Use a virtual display for the UI checks. Task 354 also has an optional
Vulkan path. Keep the experiment separate from the application.

## 350. A beacon alongside the FSK

> Regarding the Matrix Modem FSK prototype...
>
> It should be possible to add a noise floor to the transmission. This also
> has the benefit of creating a multi-frequency beacon, transmitting the
> auxiliary tone metadata, with optional FSK tones that may or may not carry
> data.
>
> Extreme power ratios are what Helper Carrier is supposed to use to the
> extent possible. Was FSK reception successful with Helper Carrier? All of
> the interesting use cases for cover, especially HF, involve diffuse
> reflection. Please improve.

## 351. What does the extra airtime buy?

> Regarding the Matrix Modem FSK prototype...
>
> Sensitivity without Helper Carrier, transmitted noise, etc, is more
> important. Please ensure this works about as well as possible, in terms of
> sensitivity, computational ceiling, and versatility for such use cases as
> 2mW 150dB path loss HF, etc.
>
> Hours of transmit time required at such path loss under deleterious
> conditions is expected. Does the sensitivity improve appropriately with
> more transmit time at fixed power?

## 352. Who knows when the signal arrives?

> Regarding the Matrix Modem FSK prototype...
>
> Simulation should be realistic.
>
> The prototype supplies the receiver with nominal slot boundaries and block
> ordinals. A realistic end-to-end test would start from an unknown arrival
> time and require the receiver to acquire and track the Helper Carrier from
> the same noisy samples.
>
> Please correct this and other simulation realism issues.

## 353. Setting the transmitter without a beacon

> Regarding the Matrix Modem FSK prototype...
>
> Without Helper Carrier enabled, it may still be useful to set the Noise
> and FSK powers in terms of (milli)watts, dBm, etc, and have the algorithm
> set the relative amplitudes, and show what the radio transmitter PEP
> should be set to to result in those two power outputs.

## 354. Which processor is doing the work?

> Regarding the Matrix Modem FSK prototype...
>
> Assignment time for tasks that can be delegated to different CPU and GPU
> strategies should be measured, enumerated, for each of the few most
> bottlenecking processing tasks. Preferably a top-like view of CPU and GPU
> processing assignment utilization should also be shown.
>
> Please ensure GPUs are supported, that the rebalancing is used properly,
> etc.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 350 | [`696b3903` → `2d3506d3`][diff350] | Run `--check-radio-power`, `--check-keyed-cover`, `--check-diffuse-cover` and `--check-soft-cover`. Try a strong beacon with milliwatt DATA, then idle DATA. Compare recovered words, false openings and quiet closure as transmitted noise rises. Retain the failing high-noise comparisons. |
| 351 | [`1b09db41` → `c3e98f98`][diff351] | Run `--check-unassisted-link`, `--check-unassisted-arrival`, `--check-unassisted-clock`, `--check-long-fsk-link` and `--check-long-capture`. Compare word and quiet decisions as the observation length grows. Check processing cost and partial input. Report the modeled channel, clock assumptions and measured limits separately from projections. |
| 352 | [`c3e98f98` → `3afa5a2d`][diff352] | Run `--check-blind-fsk`. Vary the hidden start and initial word within the search bounds, with and without Helper. Check the two words and following quiet, including a capture beginning mid-message. Verify that the receiver gets no true arrival time, ordinal or channel realization. |
| 353 | [`4248f8b5` → `2054db52`][diff353] | Run `--check-radio-power` and `--check-ui`. Change units without changing power. Try zero noise and the 25 mW signal plus 6 mW noise case against a 100 mW reference. Check the component means and a peak between samples, including the warning when the reference is too low. |
| 354 | [`9e8e0927` → `3572a504`][diff354] | Run `--check-blind-fsk`, `--check-word-search` and `--check-ui`. Compare the same candidates and decisions on CPU, Auto and available Vulkan hardware. Inspect assignment times, transfer costs, failure recovery and the completed run during replay. Report CPU-only coverage separately. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 350. A beacon alongside the FSK · changes

- [`696b3903` → `2a94c7e7`][d350a] Add an optional transmitted noise component.
- [`2a94c7e7` → `3c3d5436`][d350b] Set beacon and data power against one radio reference.
- [`3c3d5436` → `b3d96e7b`][d350c] Check leakage from strong pilots and limit auxiliary power.
- [`b3d96e7b` → `1e9c9045`][d350d] Measure reception with the combined signal.
- [`1e9c9045` → `4149d06e`][d350e] Compare the same words on diffuse channels.
- [`1b09db41` → `2d3506d3`][d350f] Check reception with weak or missing pilot evidence.

#### 351. What does the extra airtime buy? · changes

- [`1b09db41` → `2d3506d3`][d350f] Compare repeated observations at fixed tone dwell and power.
- [`2d3506d3` → `4fb3c158`][d351b] Test unaided reception with arrival and clock offsets.
- [`4fb3c158` → `c3e98f98`][d351c] Carry the comparison through long streams of captured samples.

#### 354. Which processor is doing the work? · changes

- [`9e8e0927` → `04bc0f6c`][d354a] Show active and completed processing assignments.
- [`04bc0f6c` → `b8b90581`][d354b] Compare CPU and Vulkan work on the same word search.
- [`b546dea7` → `3572a504`][d354c] Account for transfers, mapped memory and the complete cost of an assignment.

[diff350]: https://github.com/mirage335-colossus/pumpModem/compare/696b39035b2f5b384d8dc453a08c631783c2cfe2...2d3506d306c2fb1c59492e1167c010d6774eeb9c
[d350a]: https://github.com/mirage335-colossus/pumpModem/compare/696b39035b2f5b384d8dc453a08c631783c2cfe2...2a94c7e76c7c41eaea9c7a99aaebdc935f0f0141
[d350b]: https://github.com/mirage335-colossus/pumpModem/compare/2a94c7e76c7c41eaea9c7a99aaebdc935f0f0141...3c3d54369f0a12fb03f65aff147699df06df7317
[d350c]: https://github.com/mirage335-colossus/pumpModem/compare/3c3d54369f0a12fb03f65aff147699df06df7317...b3d96e7ba2ed8d5f7f2bd1eab09d314aa63ae9a4
[d350d]: https://github.com/mirage335-colossus/pumpModem/compare/b3d96e7ba2ed8d5f7f2bd1eab09d314aa63ae9a4...1e9c9045f24f784879b8a950a172f9ed0fc7835e
[d350e]: https://github.com/mirage335-colossus/pumpModem/compare/1e9c9045f24f784879b8a950a172f9ed0fc7835e...4149d06e476a59002d372f7fd1c0f980a8c2abd1
[d350f]: https://github.com/mirage335-colossus/pumpModem/compare/1b09db41b73af52634294c6ab55dd71a40e953e2...2d3506d306c2fb1c59492e1167c010d6774eeb9c
[diff351]: https://github.com/mirage335-colossus/pumpModem/compare/1b09db41b73af52634294c6ab55dd71a40e953e2...c3e98f981731efd59205d6d8cf3c28c3527960a2
[d351b]: https://github.com/mirage335-colossus/pumpModem/compare/2d3506d306c2fb1c59492e1167c010d6774eeb9c...4fb3c1586ace3aa23fa39b2f28237499f4597f7d
[d351c]: https://github.com/mirage335-colossus/pumpModem/compare/4fb3c1586ace3aa23fa39b2f28237499f4597f7d...c3e98f981731efd59205d6d8cf3c28c3527960a2
[diff352]: https://github.com/mirage335-colossus/pumpModem/compare/c3e98f981731efd59205d6d8cf3c28c3527960a2...3afa5a2dbf1f8439197009de4337d2c64983b066
[diff353]: https://github.com/mirage335-colossus/pumpModem/compare/4248f8b5dd76046727fc7b980fa6989e931e4022...2054db52f0fc12d3e2196363bd3dac315b455619
[diff354]: https://github.com/mirage335-colossus/pumpModem/compare/9e8e0927d512166a2de99b6ee58137cdd29cb6f1...3572a5046b5127c4984be237c35a63ea93907d28
[d354a]: https://github.com/mirage335-colossus/pumpModem/compare/9e8e0927d512166a2de99b6ee58137cdd29cb6f1...04bc0f6c570f1c61ac17c7a95df056f28cfc1a4d
[d354b]: https://github.com/mirage335-colossus/pumpModem/compare/04bc0f6c570f1c61ac17c7a95df056f28cfc1a4d...b8b90581ed4951781ea11ff50dd435f7bbf5ef2a
[d354c]: https://github.com/mirage335-colossus/pumpModem/compare/b546dea7774b45cdbb24877421eaa2343f75b510...3572a5046b5127c4984be237c35a63ea93907d28
