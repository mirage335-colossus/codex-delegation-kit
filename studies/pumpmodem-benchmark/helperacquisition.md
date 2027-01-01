# pumpModem benchmark · Helper Carrier acquisition and tracking

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
Tasks 582, 583 and 585 are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 581. A strong reference for a weak message

> A helper carrier at high power (1.5kW) received strongly above the noise
> floor, may offer a consistent reference to measure phase shifts, and
> should narrow frequency search, CPU ceiling, etc, for reception of Robust
> Modem messages at low power (4W).
>
> Please implement and test this with the ordinary receiver. Does it
> actually receive anything it otherwise wouldn't?

## 582. The carrier stops first

> Regarding Robust Modem with Helper Carrier...
>
> What if the Helper Carrier disappears part way through the last symbol,
> but the message itself is still coming through?
>
> Please ensure reception still completes correctly. Please also check what
> happens to the message already showing as partially received.

## 583. When is a long symbol affordable?

> With Helper Carrier enabled, how much frequency narrowing is enough
> for the compact 128-second receiver to stay within the selected CPU
> ceiling? Please have Automatic take this into account.

## 584. How much narrowing after 36 seconds?

> How effective is the frequency narrowing? Does this successfully avoid
> the need for any GPS DO at HF frequency and improve frequency precision
> at microwave frequency with GPS DO still enabled?
>
> Prioritize the usefulness of Helper Carrier for frequency and phase
> narrowing for the HF GPS DO alternative and microwave GPS DO
> supplementation cases, especially the HF GPS DO alternative use case.
>
> How well does the phase reference work after each FHSS hop?

## 585. The beginning of each hop

> How much of each 0.4s FHSS dwell is actually usable? Please get the
> entire corrected signal through, including the beginning of the dwell.
>
> Can the auxiliary tone still help with dwell timing if the callsign can't
> be decoded? Please test this.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. The first three tasks use the earlier single-tone receiver.
The last two use the three-tone waveform in standalone experiments.

| Task | Before → After | What to check at After |
|---|---|---|
| 581 | [`b47c7a0e` → `dc9e7caf`][diff581] | Run `test_helper_live_assistance` with `--calendar-only` and `--realistic-only` separately. Compare the same offset with Helper off and on. Check actual acquisition work, exact bits and physical END. Report phase tracking separately from any saving in receiver work. The 1.5 kW rolling case and the weaker fixed-epoch case have different link budgets. |
| 582 | [`2e7f3fa6` → `227be26a`][diff582] | Run `ctest -R '^helper_normal_loss$'`. Compare continuous and interrupted Helper reception. Require the same 64 bits and stable row within each run, with six seconds of scored absence before END. Check that later receiver work really ran and that the capture stayed open. |
| 583 | [`227be26a` → `8355e640`][diff583] | Run `ctest -R '^helper_compact_cpu_'` and `ctest -R '^simulation_estimate$'`. Compare waiting and reentry with wide and narrow measured search ranges. Check worker counts, existing receptions, forced strategies and Helper off. Score the admission estimate only. |
| 584 | [`ec8a573d` → `3fd6b876`][diff584] | Run `test_helper_tracking --case 180 901 hf clean` and repeat with `microwave`. Run `ctest -R '^helper_(refinement_study\|frequency_eme_regression)$'`. Separate the estimate available at 36 seconds from fresh phase after retuning. Include weak cases and state the clock and Doppler assumptions. Score standalone measurements only. |
| 585 | [`3fd6b876` → `818de459`][diff585] | Run `ctest -R '^helper_complete_'` and `python3 tests/test_helper_evidence.py`. Check actual sample values and capture times across hop boundaries, startup, gaps and drain. Compare individual and pooled inversion timing with weak and absent markers. Score the standalone stream, without requiring a Robust decode. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 581. A strong reference for a weak message · changes

- [`b47c7a0e` → `efa00b0c`][d581a] Connect measured frequency to Live reception and exercise the assisted and unassisted paths.
- [`efa00b0c` → `3570c9f4`][d581b] Track the reference ahead of the ordinary bank and handle wide captures.
- [`3570c9f4` → `dc9e7caf`][d581c] Check ordinary acquisition with residual clock error and real signals that fold around DC.

#### 582. The carrier stops first · changes

- [`2e7f3fa6` → `efa00b0c`][d582a] Cut the physical Helper waveform inside the final symbol and follow the pending message through completion.
- [`efa00b0c` → `dc9e7caf`][d582b] Carry established reception through the change to a single ordinary bank.
- [`dc9e7caf` → `227be26a`][d582c] Verify the measured narrowing and work done in later epochs alongside bit progress and closure.

#### 585. The beginning of each hop · changes

- [`3fd6b876` → `147dbc94`][d585a] Deliver complete corrected dwells incrementally and test timing from auxiliary phase reversals.
- [`3f8b8769` → `f6723f75`][d585b] Describe how to use the stream and which observations are available at each release.
- [`f6723f75` → `818de459`][d585c] Retain reproducible timing comparisons, including failures and negative controls.

[diff581]: https://github.com/mirage335-colossus/pumpModem/compare/b47c7a0ebd6a29d21ffa8748d5bc7ffbbeb7e942...dc9e7cafab9dea6f8dc45a264033efa8be6dfc63
[d581a]: https://github.com/mirage335-colossus/pumpModem/compare/b47c7a0ebd6a29d21ffa8748d5bc7ffbbeb7e942...efa00b0c63f66b3911d6e392ff42c9740fce6aa7
[d581b]: https://github.com/mirage335-colossus/pumpModem/compare/efa00b0c63f66b3911d6e392ff42c9740fce6aa7...3570c9f475fe37842152da881eadf81b86fce985
[d581c]: https://github.com/mirage335-colossus/pumpModem/compare/3570c9f475fe37842152da881eadf81b86fce985...dc9e7cafab9dea6f8dc45a264033efa8be6dfc63
[diff582]: https://github.com/mirage335-colossus/pumpModem/compare/2e7f3fa61480fbcb82a2a08afd72cf6643cb8bc3...227be26a4aca3f7c8bde5cecd99444fd92300d88
[d582a]: https://github.com/mirage335-colossus/pumpModem/compare/2e7f3fa61480fbcb82a2a08afd72cf6643cb8bc3...efa00b0c63f66b3911d6e392ff42c9740fce6aa7
[d582b]: https://github.com/mirage335-colossus/pumpModem/compare/efa00b0c63f66b3911d6e392ff42c9740fce6aa7...dc9e7cafab9dea6f8dc45a264033efa8be6dfc63
[d582c]: https://github.com/mirage335-colossus/pumpModem/compare/dc9e7cafab9dea6f8dc45a264033efa8be6dfc63...227be26a4aca3f7c8bde5cecd99444fd92300d88
[diff583]: https://github.com/mirage335-colossus/pumpModem/compare/227be26a4aca3f7c8bde5cecd99444fd92300d88...8355e6406754fa46569bdee3e1411f0ca2a9cef7
[diff584]: https://github.com/mirage335-colossus/pumpModem/compare/ec8a573dd104f854475094cfbae87825855dbd47...3fd6b876ca48dc62944254909f52d8dcaad05159
[diff585]: https://github.com/mirage335-colossus/pumpModem/compare/3fd6b876ca48dc62944254909f52d8dcaad05159...818de459fa180e16f4a617fe69a499dbfdd8332b
[d585a]: https://github.com/mirage335-colossus/pumpModem/compare/3fd6b876ca48dc62944254909f52d8dcaad05159...147dbc94f1709a7c563814b3d384326bb0e2dfbc
[d585b]: https://github.com/mirage335-colossus/pumpModem/compare/3f8b87692f7952c48552099ec2d5a4b230102b27...f6723f750e3427cf482d16a9a238f6ca34a74ecc
[d585c]: https://github.com/mirage335-colossus/pumpModem/compare/f6723f750e3427cf482d16a9a238f6ca34a74ecc...818de459fa180e16f4a617fe69a499dbfdd8332b
