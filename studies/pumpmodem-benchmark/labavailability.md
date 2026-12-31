# pumpModem benchmark · Choosing and closing a zLab simulation

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
Use only the fake providers and temporary state from the local tests.
Never supply account credentials or start a cloud instance.

## 374. An instance I cannot use

> Regarding zLab...
>
> Please hide compute dropdown options for which stock is none.
>
> I see an entry with “no longer visible”. Old stuff should be cleaned up.
> End simulation from the standalone developer app GUI doesn't seem to
> terminate anything.

## 375. A long CPU simulation

> The zLab simulation RunPod instance timeout should be 36 hours. Some
> simulations need to run rather long, and for a developer manually running
> the simulation, simply forgetting and having automatic termination end the
> costs, is already a last resort.
>
> The faster CPU only instance, 5GHz instead of 3GHz, should be the default.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 374 | [`91dd2fe7` → `d3482db2`][diff374] | From `_zLab` run `python3 -m unittest test_gui_integration` with Tk on a virtual display. Withdraw an offer after selection, restore a seemingly missing machine, then mix stale records with an active simulation. Check which entry is dismissed and which machine End simulation actually targets. Try ending during setup. |
| 375 | [`a58c1ba2` → `ba33fb29`][diff375] | From `_zLab` run `python3 -m unittest test_gui_integration.TkControllerIntegration.test_default_cpu_selection_prefers_cpu5_and_creates_with_36_hour_deadline` with Tk on a virtual display. Compare the smaller CPU5 with the larger CPU3 offer, refresh the quote and inspect the fake request and saved deadline. Try an explicit shorter duration. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 374. An instance I cannot use · changes

- [`91dd2fe7` → `26df83a2`][d374a] Filter unavailable offers and recheck availability before creation.
- [`26df83a2` → `6d7487b5`][d374b] Reconcile missing requests with the provider before dismissing them.
- [`6d7487b5` → `d3482db2`][d374c] Keep stale history from hiding an active session and handle late startup results.

#### 375. A long CPU simulation · changes

- [`a58c1ba2` → `4468e6c6`][d375a] Quote available CPU sizes individually and retain the chosen count.
- [`9199554e` → `ba33fb29`][d375b] Prefer the faster CPU family and carry the revised deadline through creation.

[diff374]: https://github.com/mirage335-colossus/pumpModem/compare/91dd2fe746ed511d1523d7b02a436898863278e3...d3482db2a029e40ee5a4b6b39e9e61ee1218e1a4
[d374a]: https://github.com/mirage335-colossus/pumpModem/compare/91dd2fe746ed511d1523d7b02a436898863278e3...26df83a20044d59e65dbe8826e46dc3c98abfcf3
[d374b]: https://github.com/mirage335-colossus/pumpModem/compare/26df83a20044d59e65dbe8826e46dc3c98abfcf3...6d7487b5f1a4f6289245b8e1304005e7c3f05683
[d374c]: https://github.com/mirage335-colossus/pumpModem/compare/6d7487b5f1a4f6289245b8e1304005e7c3f05683...d3482db2a029e40ee5a4b6b39e9e61ee1218e1a4
[diff375]: https://github.com/mirage335-colossus/pumpModem/compare/a58c1ba21293396cee07ef5a4f4febdad394d75a...ba33fb29b1e2074f013acb99c0aa6c2ff6c1bd42
[d375a]: https://github.com/mirage335-colossus/pumpModem/compare/a58c1ba21293396cee07ef5a4f4febdad394d75a...4468e6c66c04b144d1f534b7c3f8a83de20c8738
[d375b]: https://github.com/mirage335-colossus/pumpModem/compare/9199554e641284e553785b51929be5255c6291b0...ba33fb29b1e2074f013acb99c0aa6c2ff6c1bd42
