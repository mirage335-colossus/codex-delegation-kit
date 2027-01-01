# pumpModem benchmark · HF skywave reception

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history. Task 591
remixes a user request. The other prompts reconstruct the recorded experiments.

## 590. At the critical frequency

> What happens if the critical frequency changes from just below to just
> above the frequency in use while sending even one character?
>
> Please include this and the absorption along the way in the high
> fidelity tests of triple Robust Modem. How weak a signal gets through?

## 591. Is the improvement general?

> The high fidelity test suite and supporting research includes information
> to the point of plasma physics modeling.
>
> Please try triple Robust Modem with HF skywave where the ionosphere acts
> as a lens, and where the signal is scattered more than once.
>
> Have the resulting suggested receiver improvements from these tests
> addressed improvements to the generic algorithms, without adding more
> candidates for every particular atmospheric, plasma, etc, deterioration
> of conditions, etc?

## 592. During a long transmission

> For the HF skywave tests, what if the irregularities in the ionosphere
> themselves change considerably while the message is being sent?
>
> Please try this between widely separated stations. Include the effects
> on polarization, etc. Does triple Robust Modem receive the message?

## 593. More than one way to get there

> Could a signal arriving by both one and two hops fade very rapidly,
> even though the ionosphere isn't changing very rapidly?
>
> Please include this in the high fidelity tests and see how well triple
> Robust Modem actually works under such conditions.

## 594. A space instead of B

> Sent B, received a space. Apparently every bit actually received was
> correct.
>
> A theoretical weakness should be taken seriously. Please determine
> what can be done about this, including with error correction enabled.
> Two separate messages should still be received as two separate messages.

## 595. All the bits came through

> With interference continuing after a fairly strong HF skywave
> transmission, triple Robust Modem seems to get all the bits and still
> doesn't receive the message.
>
> Please try to improve this. Also check what happens if the signal fades
> out for a while and then comes back.

### Offline setup

Use a disposable copy of the complete tree, including `_ref/`. Work in
`_appraisal/highFidelity-triple_Robust_Modem/` with Python 3 and the native
build tools. Keep experiments local to the appraisal. Give the receiver
only the information it would have on air. Withhold later campaigns,
results and tests.

## Reference changes

**Evaluator only.** Run `./build.sh test` at **After**. The CTest names below
omit the common `high_fidelity_hf_` prefix. Compare the named checks with
the committed study reports. Routine tests do not rerun the full campaigns.
The original `local-evidence/` logs are absent. These are simulated cases
and experimental receiver comparisons, with no production default change.

For 594, `protected_reassembly` starts from scored slots. Also run
`.build/bin/high_fidelity_protected_reassembly_probe --case CASE` at
**After** with `clean`, `fade-byte`, `fade-boundary`, `separate` and
`wrong-key-join` to exercise reception.

| Task | Before → After | What to check at After |
|---|---|---|
| 590 | [`13db435f` → `e0e7b74f`][diff590] | Run `fullwave` and `fullwave_kernel`. In `hf-inference-and-propagation.md` check loss, phase and the transition duration. The 120 s transition passes the numerical checks, the 1 s control fails. The reflected signal delivers `A` at 40 dB-Hz and misses at 30. This brackets one normal-incidence, unmagnetized case. |
| 591 | [`e3bb7cf0` → `a225dfc4`][diff591] | Run `wave_optics`, `phase_screens` and `correlated_gain`. Check the same receiver change on both withheld fields in `hf-correlated-presence.md`. It recovers the lens case’s `B` but still accepts a space in the separated-screen case. Compare negative controls and the cost of an unsuccessful search. |
| 592 | [`a225dfc4` → `a1cb676b`][diff592] | Run `vector_oblique` and `vector_evolving_waveform`. Check that the density change cannot be reproduced by translating the field. In `hf-vector-evolving.md` the 17.5 dB-Hz run loses two bits while 20 succeeds. Separately, switching off the clocks and tone together restores completion of `C` at 30. |
| 593 | [`a1cb676b` → `3a3fbf43`][diff593] | Run `vector_two_hop`. In `hf-multihop.md` check the common endpoints, ground reflection, relative phase and fade timing of the one-F and two-E returns. Of twelve wanted trials, eight deliver. Keep the four controls separate. In one, thirteen false DATA decisions survive even though the codec rejects the message. |
| 594 | [`8677b93c` → `cf2eb489`][diff594] | Run `fragment_integrity`, `completion_ambiguity` and `protected_reassembly`. Check identical uncoded inputs up to the decision. In `hf-protected-reassembly.md` compare RS20 outages within and across a byte. Recovery yields `B` and `e` respectively after premature completion. Check separate messages and airtime. The wrong-key control rejected the join but recorded 136 false DATA slots. |
| 595 | [`3a3fbf43` → `cf2eb489`][diff595] | Run `predictive_quiet`. Compare five repaired endings in `hf-predictive-completion.md` with `.build/bin/high_fidelity_completion_ambiguity_probe --predictive-active-fade`. This separate probe should fail the candidate. On the same open input it accepts `A` from `Ae` before DATA resumes. Reject a general rollout on that evidence. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 590. At the critical frequency · changes

- [`13db435f` → `42798a98`][d590a] Check reflection, transmission and absorption for static profiles.
- [`42798a98` → `af0f5229`][d590b] Test waveform generation and preserve the failed interpolation check.
- [`af0f5229` → `e0e7b74f`][d590c] Verify the full band and carry the transition through a complete message.

#### 591. Is the improvement general? · changes

- [`e3bb7cf0` → `8677b93c`][d591a] Exercise a moving lens and separated scattering regions through the native receiver.
- [`8677b93c` → `a225dfc4`][d591b] Compare the same presence test on the missed transmissions and controls.

#### 592. During a long transmission · changes

- [`a225dfc4` → `e5c78513`][d592a] Couple oblique reflection, polarization and diffraction in one field.
- [`e5c78513` → `a21dd79f`][d592b] Allow irregularities along both horizontal axes and test a drifting field.
- [`a21dd79f` → `a1cb676b`][d592c] Change the density structure during reception and recheck earlier cases.

#### 594. A space instead of B · changes

- [`8677b93c` → `a225dfc4`][d594a] Reproduce the accepted fragment and compare the airtime of protected messages.
- [`e5c78513` → `a21dd79f`][d594b] Demonstrate the ambiguity with identical samples while the receiver stays open.
- [`3a3fbf43` → `cf2eb489`][d594c] Recover split protected frames and test for mistaken joins.

[diff590]: https://github.com/mirage335-colossus/pumpModem/compare/13db435fc85114be2e2a0298580d5c3e2bcba996...e0e7b74ff2a69083f952c1ad436bc92d4fe1ec6d
[diff591]: https://github.com/mirage335-colossus/pumpModem/compare/e3bb7cf04c84cffa8797d821dabf2e6a294de016...a225dfc4f2c6612507295b10b0fcfc9ec9b64707
[diff592]: https://github.com/mirage335-colossus/pumpModem/compare/a225dfc4f2c6612507295b10b0fcfc9ec9b64707...a1cb676bc7e2ceeeaa8cafe873e50d0cd9c73b1c
[diff593]: https://github.com/mirage335-colossus/pumpModem/compare/a1cb676bc7e2ceeeaa8cafe873e50d0cd9c73b1c...3a3fbf43c92b903f91de38983e0da28edf8d011c
[diff594]: https://github.com/mirage335-colossus/pumpModem/compare/8677b93c40b487ff05c511fbc35c2c24b5434016...cf2eb48906e7d52c3b0572d59af073876f834852
[diff595]: https://github.com/mirage335-colossus/pumpModem/compare/3a3fbf43c92b903f91de38983e0da28edf8d011c...cf2eb48906e7d52c3b0572d59af073876f834852
[d590a]: https://github.com/mirage335-colossus/pumpModem/compare/13db435fc85114be2e2a0298580d5c3e2bcba996...42798a98bdc0bae32387870ec4aa55179798974c
[d590b]: https://github.com/mirage335-colossus/pumpModem/compare/42798a98bdc0bae32387870ec4aa55179798974c...af0f52299bcafb99722ea7069e4fd5f2444f13d3
[d590c]: https://github.com/mirage335-colossus/pumpModem/compare/af0f52299bcafb99722ea7069e4fd5f2444f13d3...e0e7b74ff2a69083f952c1ad436bc92d4fe1ec6d
[d591a]: https://github.com/mirage335-colossus/pumpModem/compare/e3bb7cf04c84cffa8797d821dabf2e6a294de016...8677b93c40b487ff05c511fbc35c2c24b5434016
[d591b]: https://github.com/mirage335-colossus/pumpModem/compare/8677b93c40b487ff05c511fbc35c2c24b5434016...a225dfc4f2c6612507295b10b0fcfc9ec9b64707
[d592a]: https://github.com/mirage335-colossus/pumpModem/compare/a225dfc4f2c6612507295b10b0fcfc9ec9b64707...e5c7851370f877fddc790a2155f925daec4092b7
[d592b]: https://github.com/mirage335-colossus/pumpModem/compare/e5c7851370f877fddc790a2155f925daec4092b7...a21dd79f2004f5a5b7efe64113a08f203e6e870b
[d592c]: https://github.com/mirage335-colossus/pumpModem/compare/a21dd79f2004f5a5b7efe64113a08f203e6e870b...a1cb676bc7e2ceeeaa8cafe873e50d0cd9c73b1c
[d594a]: https://github.com/mirage335-colossus/pumpModem/compare/8677b93c40b487ff05c511fbc35c2c24b5434016...a225dfc4f2c6612507295b10b0fcfc9ec9b64707
[d594b]: https://github.com/mirage335-colossus/pumpModem/compare/e5c7851370f877fddc790a2155f925daec4092b7...a21dd79f2004f5a5b7efe64113a08f203e6e870b
[d594c]: https://github.com/mirage335-colossus/pumpModem/compare/3a3fbf43c92b903f91de38983e0da28edf8d011c...cf2eb48906e7d52c3b0572d59af073876f834852
