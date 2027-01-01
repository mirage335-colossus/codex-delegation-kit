# pumpModem benchmark · Helper Carrier reception

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 522. What should the receiver wait for?

> If Helper Carrier is enabled, the ordinary Robust receiver should only
> begin listening after at least 36seconds. In no real Helper Carrier
> situation should a listener really be expected to begin Robust reception
> without the full frequency narrowing.
>
> Please ensure that works. Please document this and the quiet-spectrum
> assumption with enough prominence to prevent unnecessarily prioritizing
> implementation and testing of late receivers joining, more complicated
> high tone detection, etc.

## 523. What comes through on the auxiliary tone?

> Is the auxiliary APSK callsign, metadata, dwell timing, decoded if
> possible? Please improve the Helper Carrier auxiliary tone and
> simulation.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 522 | [`1e21a364` → `162d7660`][diff522] | Run `ctest -R '^helper_acquisition_admission$'` and `ctest -R '^helper_observation_live_'`. Compare early and late starts, hopping on and off, fades and inadequate observations. Check the 36-second wait within the 38-second lead. Verify that `docs/helper-carrier.md` explains when the strongest high tone may be trusted and why a late listener cannot identify onset from straight pilots alone. |
| 523 | [`162d7660` → `ec8a573d`][diff523] | Run `ctest -R '^(helper_carrier\|helper_measurement)$'` and `ctest -R '^helper_receiver_'`. Check the auxiliary waveform through a complete dwell, its metadata and the receiver’s ability to read it. Distinguish an ideal fixture from the failed or untested weak-signal cases. Earlier measurements cannot qualify the revised waveform. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 522. What should the receiver wait for? · changes

- [`1e21a364` → `f1a9cd1b`][d522a] Exercise the observation delay and admission checks in the live receiver.
- [`f1a9cd1b` → `162d7660`][d522b] Check the final operating requirements, quiet-spectrum assumption and receiver regressions.

#### 523. What comes through on the auxiliary tone? · changes

- [`162d7660` → `c23f28ce`][d523a] Check the revised auxiliary payload, timing and receiver together.
- [`c23f28ce` → `ec8a573d`][d523b] Compare the simplified waveform and simulation. Task 432 uses this revision to assess the straight pilots separately.

[diff522]: https://github.com/mirage335-colossus/pumpModem/compare/1e21a364bb09f602325e66027c926cbd70b2e9b6...162d7660366122232ccee6bb24a6e0c7fc432169
[d522a]: https://github.com/mirage335-colossus/pumpModem/compare/1e21a364bb09f602325e66027c926cbd70b2e9b6...f1a9cd1b81d56d0fe73759380ffb372dc7e0452b
[d522b]: https://github.com/mirage335-colossus/pumpModem/compare/f1a9cd1b81d56d0fe73759380ffb372dc7e0452b...162d7660366122232ccee6bb24a6e0c7fc432169
[diff523]: https://github.com/mirage335-colossus/pumpModem/compare/162d7660366122232ccee6bb24a6e0c7fc432169...ec8a573dd104f854475094cfbae87825855dbd47
[d523a]: https://github.com/mirage335-colossus/pumpModem/compare/162d7660366122232ccee6bb24a6e0c7fc432169...c23f28ce61fc8948445ac97e1d2cb95a7a3152e1
[d523b]: https://github.com/mirage335-colossus/pumpModem/compare/c23f28ce61fc8948445ac97e1d2cb95a7a3152e1...ec8a573dd104f854475094cfbae87825855dbd47
