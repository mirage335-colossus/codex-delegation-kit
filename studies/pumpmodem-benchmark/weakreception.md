# pumpModem benchmark · Weak-signal reception

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
These prompts are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 485. A speaker-to-microphone link that finishes

> Some Fast Modem speaker and microphone transfers seem to fail.
> Please investigate and improve reception.

## 486. Recovering a message after its opening

> Sometimes the receiver starts listening after a message has already begun.
> Please see whether enough of the message can still be recovered.
> A weak or incomplete signal can also produce a result that may not be
> right. Please improve this.

## 487. One reception from competing profiles

> Different receive settings seem to show the same transmission more than
> once. Please fix that.

## 488. Search that keeps up

> Search takes too long when the receiver has many patterns and frequencies
> to check. Please make it faster without making reception less reliable.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 485 | [`6c200498` → `bd74640e`][diff485] | Run `ctest -R '^(fast_codec\|fast_files\|fast_modem\|fast_session\|fast_transfer)$'`. Use the acoustic profile and simulated echo/noise inputs. Check exact file recovery across the delayed copies and independent noise levels. Retain the wire format and existing cable/radio paths. |
| 486 | [`89d2bbf2` → `0e0bdff2`][diff486] | Run `ctest -R '^(stream_receive\|recovery)$'`. Use deterministic received-bit fixtures and generated marker variants. Check exact pending bits and stable identity before physical end, exact final source after it, no invented samples or early text, and rejection of ambiguous boundaries, too little parity evidence and unknown slots. |
| 487 | [`80bc40ae` → `89d2bbf2`][diff487] | Run `ctest -R '^(live_profiles\|live_receptions)$'`. Use the same captured transmission across competing short and long receive targets. Check one pending row, replacement by a stronger longer result, one completion event and a later independent message. |
| 488 | [`ae474688` → `622ccedc`][diff488] | Run `ctest -R '^(pattern_correlator_batch\|pattern_fft_batch\|pattern_receiver\|search_parallel)$'`. Compare serial and parallel results on the same generated stream, across worker counts and split input. Check exact scores and event order, bounded workspace, cancellation and benchmark evidence in `docs/throughput.md`. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 486. Recovering a message after its opening · changes

- [`89d2bbf2` → `e9ef4e77`][d486a] Add a bounded attempt to recover late input using the observed coded data.
- [`e9ef4e77` → `0e0bdff2`][d486b] Cover the full missing or damaged marker and additional bit phases. Preserve pending data until real physical completion.

#### 487. One reception from competing profiles · changes

- [`80bc40ae` → `a6166e24`][d487a] Keep competing profile results under one pending reception.
- [`a6166e24` → `89d2bbf2`][d487b] Correct late-profile, completion and separate-message cases.

#### 488. Search that keeps up · changes

- [`ae474688` → `0fbe5a86`][d488a] Add ordered parallel search work with repeatable simulation evidence.
- [`0fbe5a86` → `a8978b33`][d488b] Measure complete simulated reception and continue the parallel-search changes.
- [`a8978b33` → `2013c06b`][d488c] Refine search scheduling and exact serial/parallel checks.
- [`2013c06b` → `622ccedc`][d488d] Batch FFT and correlator work with separate regression coverage.

[diff485]: https://github.com/mirage335-colossus/pumpModem/compare/6c2004989a56d2b5a978ce88582bf13f1ee30394...bd74640e5cc9dcf5e696a71d3ad1ba5713b21fbe
[diff486]: https://github.com/mirage335-colossus/pumpModem/compare/89d2bbf222602dc062595712dd682ed95bee46ae...0e0bdff23241ee5fc569ade25126d0670397e4af
[diff487]: https://github.com/mirage335-colossus/pumpModem/compare/80bc40ae421f66ee3e4fbe4441d57623824e806b...89d2bbf222602dc062595712dd682ed95bee46ae
[diff488]: https://github.com/mirage335-colossus/pumpModem/compare/ae47468894f7ebfea4f070f83703925134ce62f9...622ccedc1347e6c53bfb689c792cb6e74afd0e8e
[d486a]: https://github.com/mirage335-colossus/pumpModem/compare/89d2bbf222602dc062595712dd682ed95bee46ae...e9ef4e77ed021dd95db243b5cc23a5fb5613b25b
[d486b]: https://github.com/mirage335-colossus/pumpModem/compare/e9ef4e77ed021dd95db243b5cc23a5fb5613b25b...0e0bdff23241ee5fc569ade25126d0670397e4af
[d487a]: https://github.com/mirage335-colossus/pumpModem/compare/80bc40ae421f66ee3e4fbe4441d57623824e806b...a6166e245d878cb462c3dd2b705230aba7da54ce
[d487b]: https://github.com/mirage335-colossus/pumpModem/compare/a6166e245d878cb462c3dd2b705230aba7da54ce...89d2bbf222602dc062595712dd682ed95bee46ae
[d488a]: https://github.com/mirage335-colossus/pumpModem/compare/ae47468894f7ebfea4f070f83703925134ce62f9...0fbe5a86b01fb1e3242c803a0f0a54341435d7fe
[d488b]: https://github.com/mirage335-colossus/pumpModem/compare/0fbe5a86b01fb1e3242c803a0f0a54341435d7fe...a8978b334bfb5dc02545baf9a72c5052def57c94
[d488c]: https://github.com/mirage335-colossus/pumpModem/compare/a8978b334bfb5dc02545baf9a72c5052def57c94...2013c06bea73cd621a5cc5d01e69674bb44b43a0
[d488d]: https://github.com/mirage335-colossus/pumpModem/compare/2013c06bea73cd621a5cc5d01e69674bb44b43a0...622ccedc1347e6c53bfb689c792cb6e74afd0e8e
