# pumpModem benchmark · High-fidelity channel studies

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 526. Where will the link fail?

> Please develop the high fidelity test suite for triple Robust Modem.
> Identifying, if needed, improvements to avoid disproportionate tradeoffs,
> unnecessary pitfalls, etc, in realistic situations, is the purpose of the
> high-fidelity tests.
>
> Please especially work on the HF skywave case with the most concerningly
> serious ionospheric effects.

## 527. Which findings still apply?

> Are the known failures documented in the repository?
>
> There have been some small changes to triple Robust Modem corresponding
> to a user-configurable dropdown threshold for wrong key admissions, and
> different keystreams for adjacent frequencies.
>
> Please ensure documentation of suggested, recommended, tested, or
> otherwise contemplated implementations is sufficient to use known
> information to work with these changes.

## 528. Does more time per bit help?

> Regarding triple Robust Modem... As SNR decreases, or conditions
> deteriorate, more time/energy is required, with computation getting
> closer to the computational ceiling of the processor, etc.
>
> How much does allowing more time per bit help with the same message?
>
> Please continue to work towards this, especially for the HF skywave case
> with the most concerningly serious ionospheric effects. Please cross-check
> and reconcile the implementation findings.

## 529. Are the other links adequately tested?

> Is the high fidelity test suite now sufficiently comprehensive to catch
> other such communications failure cases? Were the challenges of
> communications links other than HF skywave adequately tested?
>
> Sub-9kHz 200ft Antenna, Groundwave 1MHz, Groundwave 30MHz, Skywave
> 1-30MHz, Earth-Moon-Earth.
>
> Please cross-check and reconcile the implementation findings.

### Offline setup

Use a disposable copy of the complete repository. Keep the matching
research in `_ref/` available. Work in
`_appraisal/highFidelity-triple_Robust_Modem/` with its scenarios and
records. Run the Python checks there with Python 3. For 526 and 528
use `./build.sh test` there at **After** for the native checks. This links
the production receiver. Keep campaigns local. Identify gaps left by
untracked trial logs.

For 528 supply the oblique HF case with the continuing tone, RS20 message
`e`, 30 dB-Hz, path seed 70501, noise seed 80501 and 60 s recurrence.
Compare 8 and 16 s requested per bit. Withhold the later campaign files,
controls and results.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 526 | [`5f2cc949` → `2ffbb0f4`][diff526] | Run `tests/test_runner.py`. Check that a reproducible native trial can distinguish channel behavior, receiver failure and resource limits. Distinguish the complete messages in `hf-history-trend` from the first slots in `hf-measured-replay`. This is the first runnable suite with HF campaigns. |
| 527 | [`f048f9fb` → `baa28d53`][diff527] | Use the applicability section in `coverage.md`. Trace a failure through the revised receiver and history display. Check what changed at adjacent frequencies, which remedies were rejected, and which earlier results would require reruns. |
| 528 | [`baa28d53` → `0d336936`][diff528] | Run `tests/test_current_admission.py`, `tests/test_protected_oblique_audit.py` and `tests/test_runner.py`. In `hf-current-admission.md` compare the same protected `e` at 8 and 16 s requested per bit (11.6 and 23.2 s active). Check energy, receiver time, missing bits and completion separately. Only Maximum passes the longer four-capture comparison. Strict still admits one false DATA decision. This is a simulated result. |
| 529 | [`0d336936` → `f739158e`][diff529] | Compare the five-link audit in `coverage.md` with `research-reconciliation.md`. Check complete weak messages, single-slot observations, missing controls and physical coverage per link. Distinguish finding failures from qualifying a link. No new campaign is needed. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 526. Where will the link fail? · changes

- [`5f2cc949` → `2c648af1`][d526a] Exercise the first standalone runner and noise controls.
- [`2c648af1` → `d37df41e`][d526b] Check integration across paths including Earth–Moon–Earth.
- [`d37df41e` → `2ffbb0f4`][d526c] Compare the HF scenarios, measurements, controls and trial records.

[diff526]: https://github.com/mirage335-colossus/pumpModem/compare/5f2cc949e4adb9a185b3cc0a64ef49e2ec3f7e89...2ffbb0f4e5ffe59bcb94191280d4c020c3b9f628
[d526a]: https://github.com/mirage335-colossus/pumpModem/compare/5f2cc949e4adb9a185b3cc0a64ef49e2ec3f7e89...2c648af11d64c55c71e1220b21298de3deaf89f5
[d526b]: https://github.com/mirage335-colossus/pumpModem/compare/2c648af11d64c55c71e1220b21298de3deaf89f5...d37df41e33e49ef70b4d09b1dbebd81e17c93b8b
[d526c]: https://github.com/mirage335-colossus/pumpModem/compare/d37df41e33e49ef70b4d09b1dbebd81e17c93b8b...2ffbb0f4e5ffe59bcb94191280d4c020c3b9f628
[diff527]: https://github.com/mirage335-colossus/pumpModem/compare/f048f9fbf75b46a7a7754fb88e95ba305117e101...baa28d5358a748cde76669568a7956c4d8abf0f9
[diff528]: https://github.com/mirage335-colossus/pumpModem/compare/baa28d5358a748cde76669568a7956c4d8abf0f9...0d3369366798190e900d9d61000fced53a5a2931
[diff529]: https://github.com/mirage335-colossus/pumpModem/compare/0d3369366798190e900d9d61000fced53a5a2931...f739158ec591f748b18dead768061cbd23f09163
