# pumpModem benchmark · CI qualification and test reliability

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
Tasks 482–484 are
[reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 480. Keeping CI builds parallel

> CI build scripts should remain parallel. Recently added HTML, etc, UI
> backends, if regression tested separately, should not sequentially add
> time to the CI tests. Please ensure all the tests are still run.

## 481. Why is CI red?

> Please make it possible to explain why recent GitHub CI tests have a red
> mark instead of a green checkmark. Which tests actually ran? What failed,
> what was left out, etc?

## 482. Testing the SDK copy that was built

> The SDK tests sometimes use a stale copy or need another build. Please
> make sure the right one is being tested.

## 483. When dependency setup stalls

> Native dependency setup sometimes times out. Please improve recovery
> and make the failure clear.

## 484. Is the receiver timing test under load?

> The timing advice from the GUI tests changes between runs. Please
> check whether other tests are using the computer at the same time and
> make the result useful.

## Reference changes

**Evaluator only.** Compare behavior at **After**. On Linux use the Python 3 unittest
checks listed below. They use local fixtures and do not require CI
credentials or external package downloads.

| Task | Before → After | What to check at After |
|---|---|---|
| 480 | [`904dcfe4` → `165d532f`][diff480] | Run `python3 -m unittest discover -s tests -p 'test_ci_test_plan.py'`. Check deterministic, disjoint partitions whose union matches registered CTest cases. Check aggregation rejects missing, duplicated, failed or configuration-mismatched results. |
| 481 | [`41106f53` → `8496069b`][diff481] | Run `python3 -m unittest discover -s tests -p 'test_ci_tests.py'`. Use the local fake CTest runs to check exact inventory, completion codes and declared platform omissions. A declared omission must remain visible and must not hide a failure, skip or timeout. |
| 482 | [`3a903b1d` → `ed8ba651`][diff482] | Run `python3 -m unittest discover -s tests -p 'test_ci_sdk_copy_inputs.py'`. In the local artifact fixtures, check that the selected SDK package matches its producer run, workflow, source revision and configuration. Reject stale, missing, cancelled, duplicate or mismatched packages without invoking a rebuild or remote service. |
| 483 | [`165d532f` → `21ceaa3b`][diff483] | Run `python3 -m unittest discover -s tests -p 'test_ci_apt.py'`. Use its local APT and mirror fixtures. Check bounded download recovery and exact package identity. Authentication, unknown and other non-network errors must remain failures. Do not contact a package server. |
| 484 | [`4d4a7a6e` → `c48846f8`][diff484] | Run `python3 -m unittest discover -s tests -p 'test_ci_tests.py'`. Check that GUI advice waits until competing DSP checks finish, while the declared GUI pair stays together. Inject a failure in the first phase. The GUI phase should still run and the failure must remain recorded. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 480. Keeping CI builds parallel · changes

- [`904dcfe4` → `6421110b`][d480a] Add deterministic partitions and aggregate against the registered CTest inventory.
- [`6421110b` → `165d532f`][d480b] Bind results to the test configuration and preserve driver identities across jobs.

#### 481. Why is CI red? · changes

- [`41106f53` → `2a141924`][d481a] Report declared platform omissions explicitly and keep failing cases fatal.
- [`2a141924` → `8496069b`][d481b] Retain the exact CTest listing and each return code in the run evidence.

#### 483. When dependency setup stalls · changes

- [`165d532f` → `efb0ebb9`][d483a] Add bounded APT recovery and verify timeout evidence separately from other errors.
- [`efb0ebb9` → `5b7a6777`][d483b] Expose exact-package recovery through the existing dispatcher.
- [`5b7a6777` → `21ceaa3b`][d483c] Bound native copied-package recovery and preserve the signed-mirror path.

#### 484. Is the receiver timing test under load? · changes

- [`4d4a7a6e` → `caf3060f`][d484a] Add a strict isolated diagnostic run.
- [`caf3060f` → `73656b44`][d484b] Isolate the core GUI checks from unrelated CTest work and retain phase results.
- [`73656b44` → `c48846f8`][d484c] Keep instrumented GUI advice away from competing DSP checks.

[diff480]: https://github.com/mirage335-colossus/pumpModem/compare/904dcfe4089edfcfba706bb5e5c73c6d47217626...165d532f4a95d5615e155bb17146bbd1625a1f20
[d480a]: https://github.com/mirage335-colossus/pumpModem/compare/904dcfe4089edfcfba706bb5e5c73c6d47217626...6421110b204861757b3a99c7f9121035826d6558
[d480b]: https://github.com/mirage335-colossus/pumpModem/compare/6421110b204861757b3a99c7f9121035826d6558...165d532f4a95d5615e155bb17146bbd1625a1f20
[diff481]: https://github.com/mirage335-colossus/pumpModem/compare/41106f53563b19cf78f5e2e0054a0abbd3e34f3b...8496069b5d799cb76e77e922cae17ee50365f866
[d481a]: https://github.com/mirage335-colossus/pumpModem/compare/41106f53563b19cf78f5e2e0054a0abbd3e34f3b...2a14192431595cf5155083facb22e04888e67775
[d481b]: https://github.com/mirage335-colossus/pumpModem/compare/2a14192431595cf5155083facb22e04888e67775...8496069b5d799cb76e77e922cae17ee50365f866
[diff482]: https://github.com/mirage335-colossus/pumpModem/compare/3a903b1d17ff3b7b4482795512f0d8dd1885fe9f...ed8ba651ac4d9a421d3591e6fb9de33190648ef6
[diff483]: https://github.com/mirage335-colossus/pumpModem/compare/165d532f4a95d5615e155bb17146bbd1625a1f20...21ceaa3b3696179dccd53be36447853fa3287805
[d483a]: https://github.com/mirage335-colossus/pumpModem/compare/165d532f4a95d5615e155bb17146bbd1625a1f20...efb0ebb972a68614c44ed80bce7eba162de43366
[d483b]: https://github.com/mirage335-colossus/pumpModem/compare/efb0ebb972a68614c44ed80bce7eba162de43366...5b7a6777280d08be4d9d74f006250077c92dcd41
[d483c]: https://github.com/mirage335-colossus/pumpModem/compare/5b7a6777280d08be4d9d74f006250077c92dcd41...21ceaa3b3696179dccd53be36447853fa3287805
[diff484]: https://github.com/mirage335-colossus/pumpModem/compare/4d4a7a6ee517167f058e0cae83aa3513da1458b4...c48846f8440a4b775ba79c1f4c9a74acc2876544
[d484a]: https://github.com/mirage335-colossus/pumpModem/compare/4d4a7a6ee517167f058e0cae83aa3513da1458b4...caf3060fc5b9cdf09d15e74581b21af0e6ba9d23
[d484b]: https://github.com/mirage335-colossus/pumpModem/compare/caf3060fc5b9cdf09d15e74581b21af0e6ba9d23...73656b4452baed90da053fc5b4739bb656fdaa74
[d484c]: https://github.com/mirage335-colossus/pumpModem/compare/73656b4452baed90da053fc5b4739bb656fdaa74...c48846f8440a4b775ba79c1f4c9a74acc2876544
