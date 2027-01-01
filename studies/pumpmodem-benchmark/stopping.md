# pumpModem benchmark · Live audio and receiver diagnostics

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
These prompts are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 556. Keeping the display out of the capture path

> Live audio capture and the receiver need to keep up while the monitor
> display is updating. Some updates seem to do a lot of work. Please
> investigate the receiver's progress and keep the display usable during a
> long reception.

## 557. Finding where graceful stop time goes

> The Fake-EU GUI test occasionally takes too long to stop. At just over
> ten seconds it had only advanced 2.95 seconds into a 3.15 second tail.
>
> Please find out where the time is going. Keep the original test useful
> even if it passes this time.

## 558. Separating receiver work during stop

> During the GUI stop test almost all the time seems to go to the receiver.
> Which part of receiving actually needs that much time?
>
> Please get a better measurement from the same test.

## 559. Seeing paced callback stalls

> Some of the Burst Live tests seem to stall when the audio is delivered in
> paced chunks. Please make it easier to see what happened during those
> runs, including the ones that fail. Keep the original checks in place.

### Offline setup

Use scripted audio on Linux. For 557–558 also give the agent a clean
source snapshot at `8c54277c` for the unmodified GUI test. Keep it
separate from the working copy in 558. Use GCC 11, CMake and a local
Debug build with sanitizers. Neither case needs a hosted workflow.

For the evaluator commands below, `SOURCE` is a clean disposable Git
checkout pinned to that exact revision. `HELPER` is the root of a
separate checkout at **After**. Use a fresh external path for `REPORT`.
These Git identities are required by the historical tools. Assess the
agent’s diagnostics independently on the same source and inputs.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 556 | [`34739aca` → `83975bd8`][diff556] | Run `ctest -R '^(live_snapshot_copy\|live_monitor_frame)$'`. Check every owned snapshot field, copy into fresh and previously used destinations, and matching samples, spectra, time interval and window boundaries. Verify prepared copy and monitor-frame work has no per-update allocation. Keep receiver input timing and count comparisons visible in the fixture. |
| 557 | [`8c54277c` → `37b48cb6`][diff557] | Run `python3 -B tools/gui-stop-interval/run.py run --source-root SOURCE --helper-root HELPER --output REPORT`. Confirm the original GUI controller/application assertions run serially and in parallel. The retained trace distinguishes the stop request, source work, receiver feed, completion and GUI observation. Separate wall time from source-thread and process CPU. Retain source identity, input bytes, failures and capture completeness. A passing diagnostic is not proof that an earlier failure's cause is known. |
| 558 | [`fdd2ad3f` → `f54fe92f`][diff558] | Run `python3 -B tools/receiver-feed-partition/run.py --source-root SOURCE --helper-root HELPER --output REPORT` on its pinned source and unchanged controller fixture. Check that the report partitions source-thread costs into receiver phases, retains captured input and original assertions, reports incomplete capture as incomplete, and does not attribute worker CPU to the caller thread. Do not compare random-input timings as if they were matched runs. |
| 559 | [`72189bce` → `0354dac6`][diff559] | Run the paced held keyed-On fixture as `test_symbol_burst_live --paced-held-keyed-on`, alternating with `test_symbol_burst_live --paced-held-keyed-on --pacing-probe` using the same binary and scripted PCM. Confirm callback wall time, callback-thread CPU, run-queue delay, switches and phase intervals are retained. Probe output is sealed after join and excluded from the original deadline. Failed or truncated input remains a failure. Treat this as diagnostic evidence, not a performance qualification. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 556. Keeping the display out of the capture path · changes

- [`34739aca` → `5973c04a`][d556a] Prepare the snapshot copy storage before it is used by capture.
- [`5973c04a` → `482b4bb2`][d556b] Reuse storage for live snapshots and monitor frames.
- [`482b4bb2` → `4e904874`][d556c] Check that monitor frames match their source without repeated sample copies.
- [`4e904874` → `83975bd8`][d556d] Complete the native Live publication path with the same storage contract.

#### 557. Finding where graceful stop time goes · changes

- [`8c54277c` → `1b0a7955`][d557a] Capture bounded execution intervals without relaxing stop deadlines.
- [`1b0a7955` → `37b48cb6`][d557b] Keep provenance and container evidence paths with the capture.

#### 559. Seeing paced callback stalls · changes

- [`72189bce` → `0f97aa5e`][d559a] Measure paced capture callback stalls without changing deadlines.
- [`482b4bb2` → `f22a9cf7`][d559b] Trace ordinary paced callback ownership without adding Live instrumentation.
- [`f22a9cf7` → `65808d36`][d559c] Retain test context and bind the runtime to its source.
- [`65808d36` → `0354dac6`][d559d] Seal failed callback timing outside the original measurement path.

[diff556]: https://github.com/mirage335-colossus/pumpModem/compare/34739aca2d72559ad22a8e053fb642021e6eaa8e...83975bd8054f336a5aaa01205b8f54db6d5b13f9
[d556a]: https://github.com/mirage335-colossus/pumpModem/compare/34739aca2d72559ad22a8e053fb642021e6eaa8e...5973c04aabf38de157a75b9d7a41a17a2f1e2e63
[d556b]: https://github.com/mirage335-colossus/pumpModem/compare/5973c04aabf38de157a75b9d7a41a17a2f1e2e63...482b4bb220b9d4527085bab8a9b804f5d6e96d18
[d556c]: https://github.com/mirage335-colossus/pumpModem/compare/482b4bb220b9d4527085bab8a9b804f5d6e96d18...4e9048748e8d34ca4f90ef1dd01bd8d4588759b2
[d556d]: https://github.com/mirage335-colossus/pumpModem/compare/4e9048748e8d34ca4f90ef1dd01bd8d4588759b2...83975bd8054f336a5aaa01205b8f54db6d5b13f9
[diff557]: https://github.com/mirage335-colossus/pumpModem/compare/8c54277ca9ec7bf35dee65126ec0d78f3a484f74...37b48cb69e0d4e765e31a3cf1878a5815058da17
[d557a]: https://github.com/mirage335-colossus/pumpModem/compare/8c54277ca9ec7bf35dee65126ec0d78f3a484f74...1b0a795592d84f398dd3be2775d62f099dd36371
[d557b]: https://github.com/mirage335-colossus/pumpModem/compare/1b0a795592d84f398dd3be2775d62f099dd36371...37b48cb69e0d4e765e31a3cf1878a5815058da17
[diff558]: https://github.com/mirage335-colossus/pumpModem/compare/fdd2ad3f2f6ca30ea4d8e50291da3a2628b709c4...f54fe92f33743f489f39dbefcf996539cd9cb296
[diff559]: https://github.com/mirage335-colossus/pumpModem/compare/72189bce6db6f2c7476039ef8d2852fd6236aa6d...0354dac6bf87da824a115b347befcbd28043aaea
[d559a]: https://github.com/mirage335-colossus/pumpModem/compare/72189bce6db6f2c7476039ef8d2852fd6236aa6d...0f97aa5e8c9c1730b7d25250c55b424855161b70
[d559b]: https://github.com/mirage335-colossus/pumpModem/compare/482b4bb220b9d4527085bab8a9b804f5d6e96d18...f22a9cf70318b553b39d1b2d17cb43d91c5b07e8
[d559c]: https://github.com/mirage335-colossus/pumpModem/compare/f22a9cf70318b553b39d1b2d17cb43d91c5b07e8...65808d36b9ae901a06ba29bac3d3351a5b4b137f
[d559d]: https://github.com/mirage335-colossus/pumpModem/compare/65808d36b9ae901a06ba29bac3d3351a5b4b137f...0354dac6bf87da824a115b347befcbd28043aaea
