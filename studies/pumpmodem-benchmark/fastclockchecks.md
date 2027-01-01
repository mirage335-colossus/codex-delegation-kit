# pumpModem benchmark · Fast Modem clock checks

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 533. Receive time and the Windows audio route

> If Exclusive mode is needed for Receive time under MSWindows, then in
> that situation checking Receive time should automatically enable
> Exclusive mode as well.
>
> Please also do sufficient diligence to ensure MSWindows will also be able
> to achieve such system clock sync.

## 534. A clock check I can run

> Regarding Fast Modem Receive time... Please ensure the system time can
> indeed be set on Linux. Please create a test script and suggest a command
> for me to run that. Use a simulated clock for your tests.

### Offline setup

Use simulated audio, a fake clock and a stubbed setter. Never run the
setter against the host. These are alternatives within the final change for
[task 67](fastops.md). Score only the selected behavior.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 533 | [`2cc50737` → `7e339e7a`][diff533] | On the Windows UI fixture, check Receive time and verify Exclusive mode and the system-default device are selected. Check that a denied permission check leaves the route usable, and that turning Exclusive off disarms Receive time and restores the shared device. Run `test_gui_fast_live --receive-time-permission` and `test_windows_wasapi_contract`. |
| 534 | [`2cc50737` → `7e339e7a`][diff533] | Inspect and exercise `tools/test_fast_receive_time_clock.py` with a fake clock/setter. Verify its documented Linux invocation, permission failure, bounded command wait, setter result and readback error path. The fixture must prove behavior without changing the host clock. |

[diff533]: https://github.com/mirage335-colossus/pumpModem/compare/2cc50737b20cfbad705df8190d5de982ef0b89bd...7e339e7aa7b9888cf48d6aecac60db290688afa8
