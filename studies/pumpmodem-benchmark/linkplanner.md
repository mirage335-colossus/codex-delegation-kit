# pumpModem benchmark · Robust Modem simulation and planning

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 204. Watching a very slow transmission

> Regarding triple Robust Modem simulation at 0.1Hz, HF worst, Each 65%,
> Target SNR 32...
>
> I am interested to know if the 0.1Hz rate has slow varying amplitude
> changes that might persist visibly on a waterfall plot through ionospheric
> turbulence modulation, etc. The waterfall plot during transmission doesn't
> seem to show slowly varying amplitudes.
>
> The waterfall plot, in realtime use, has a time scale which does not
> change. Also, after the smaller waterfall plot fills up, it does not
> scroll. As a result, only the initial transmission is shown in the smaller
> waterfall plot.

## 205. Planning a weak link

> Please proceed to develop the new Link planner for triple Robust Modem.
> The CPU estimate, RX success probability, time per bit, should be on one
> line graph. DSP workspace capacity, preferably, should also be on the same
> graph.
>
> The 'stronger/weaker' buttons for target SNR adjustment, etc, should skip
> over exceeding DSP workspace. If -50dB is requested, but only -45.1dB fits
> within workspace capacity, that should be selected.
>
> The Stronger/Weaker buttons are greyed out and the line graph does not
> seem quite appropriately calculated until after the Target SNR dropdown is
> adjusted. The line graph is not labeled on the axes, the intercept point
> is not marked.

## 206. Waiting for a Link Planner sample

> Temporarily using simulation mode is pretty much implied by 'Sample
> selected target', so changing that dropdown should not be necessary.
> Preferably, changing Target SNR on the Link planner page should imply
> running the simulation.
>
> The 'Sample selected target' should be renamed and used as a cancel button
> during simulation, and the 'Cancel TX' button on the console tab should
> also cancel simulation.
>
> 'The 30-second probe budget was reached after 0 complete trials.' Then
> 'The 120-second probe budget was reached after 0 complete trials. Trial 1
> - Finishing receiver scoring - 9.18 min of 9.18 min modeled input accepted
> - 0/3 public slots scored - 119.9 s elapsed.'
>
> Abbreviation of the testing is important, but there seems no reason for a
> hard cutoff.

## 207. Which curve is which?

> The zLab simulator does not seem to show color coding on the Link planner
> tab. That apparently leaves the line graph unlabeled as to which lines
> correspond to what.
>
> It might be better if the web/wasm, etc, used by Link planner did not
> diverge from the usual compiled binaries otherwise used more generally,
> etc.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 204 | [`08f7a8ea` → `cc5ef9ba`][diff204] | Run `test_gui_bitmaps --waterfall-only` and `test_gui_robust_live --modeled-waterfall`. Check noise brightness versus fades, time coverage as the first long bit fills the view, later DATA and quiet, clearing and replay after retuning. |
| 205 | [`27950e9f` → `a5bd5f0e`][diff205] | Run `test_gui_native` and `test_gui_layout`. On first opening, check the axes, selected and budget targets, crossings and which estimates have actual samples. Try a target just beyond the workspace limit. Verify the checked choice on Console and after reload. |
| 206 | [`8b903407` → `e8d9d65e`][diff206] | Run `test_gui_native` and `test_gui_robust_live`. Start from Live. Try both cancel buttons and a settings change. Let a slow sample pass 120 seconds. Check progress through scoring, both bit values and actual quiet completion. Verify Live resumes and an interrupted sample gives no success estimate. |
| 207 | [`0c8444df` → `d547b69b`][diff207] | Run `test_gui_native` and `test_web_bridge`. Compare the native, local zLab and standalone browser legends. Each sample should match its curve by color and stroke. The standalone browser must distinguish unavailable receiver measurements from zero. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 205. Planning a weak link · changes

- [`27950e9f` → `8b903407`][d205a] Plot the native estimates and let the operator navigate feasible targets.
- [`8b903407` → `a5bd5f0e`][d205b] Correct the initial state, axes, crossings and visible target budget.

#### 206. Waiting for a Link Planner sample · changes

- [`8b903407` → `a5bd5f0e`][d205b] Start and cancel temporary simulation from the operator controls.
- [`a5bd5f0e` → `74668161`][d206b] Expose progress and allow a longer retry. The retry could still time out.
- [`74668161` → `e8d9d65e`][d206c] Finish a balanced pair without an elapsed-time cutoff.

[diff204]: https://github.com/mirage335-colossus/pumpModem/compare/08f7a8ea8c13723acf8cafec5a9634ea58db307d...cc5ef9ba6fcb7ecc3206948d157e5acf45abf306
[diff205]: https://github.com/mirage335-colossus/pumpModem/compare/27950e9ffddc9d211c87b098a81be7ef0f09d847...a5bd5f0e4631f4fb6af583909775a1c690776525
[d205a]: https://github.com/mirage335-colossus/pumpModem/compare/27950e9ffddc9d211c87b098a81be7ef0f09d847...8b9034072a30e0fc9faef4de7115446da6084127
[d205b]: https://github.com/mirage335-colossus/pumpModem/compare/8b9034072a30e0fc9faef4de7115446da6084127...a5bd5f0e4631f4fb6af583909775a1c690776525
[diff206]: https://github.com/mirage335-colossus/pumpModem/compare/8b9034072a30e0fc9faef4de7115446da6084127...e8d9d65ec6916a3e23c0b59387e853b97e4ed024
[d206b]: https://github.com/mirage335-colossus/pumpModem/compare/a5bd5f0e4631f4fb6af583909775a1c690776525...74668161d5581cb85fa7b6813396290b8c02492d
[d206c]: https://github.com/mirage335-colossus/pumpModem/compare/74668161d5581cb85fa7b6813396290b8c02492d...e8d9d65ec6916a3e23c0b59387e853b97e4ed024
[diff207]: https://github.com/mirage335-colossus/pumpModem/compare/0c8444df218202c9f15b67164b8cd7f18f91c42d...d547b69b0a12f46b29d28cc54ad53fd0e7a1d559
