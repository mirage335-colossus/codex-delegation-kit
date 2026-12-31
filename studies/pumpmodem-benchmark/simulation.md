# pumpModem benchmark · Radio tests and zLab simulation

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
Use simulated loopback audio, temporary files and fake providers. Run Python
commands from the repository root. A skipped worker test gives no replay evidence.

## 240. Fast Modem over HF and the Moon

> Please test the manually specified `_tests_FastModem.md` configurations
> with Simulation and appropriately short Live testing by loopback audio
> cable.
>
> Defaults for Channel profile IC-7100 SSB 2.4 kHz should resiliently
> support the manually specified somewhat worst case radio propagation
> conditions. The bandwidth used should fall within typical HF transceiver
> SSB filters, including roll off. For simplicity, this usual 'SSB Voice'
> and filtering bandwidth should be assumed, even for the Earth-Moon-Earth
> case.
>
> Encryption should be tested in simulations and live tests following the
> list.

## 241. Starting zLab with fresh settings

> Audio error dropdown should default to 'Default', not 70ms. It would not
> be helpful if this inappropriately used short timing bounds historical
> search unless specifically desired.
>
> Setting this to Default and then restarting the web app resulted in this
> staying at default... reloading the page or starting a new such web server
> and using that, etc, should reset settings to default similarly to freshly
> opening the GUI app natively.

## 242. Choosing a compute host and building the worker

> The compute dropdown should by default select if available in order, RTX
> PRO 6000 x2, RTX PRO 6000 x1, RTX 5090 x3, RTX 5090 x2, RTX 5090.
>
> GUI compute dropdown should be loaded at startup of the developer app. It
> should not be necessary to click the down arrow at every start. A small
> refresh arrow pointing to itself icon without text on the right side of
> the compute dropdown could refresh the list.
>
> Compiling the native worker on the RunPod seems to take a while. Parallel
> compiling speedup up to the number of cores or memory near exhaustion
> seems appropriate.

## 243. What is the simulator using?

> Robust Setup tab should include a CPU utilization, GPU utilization, RAM,
> and VRAM, usage chart.
>
> GPU workspace... 0/96120 MiB ... occasionally shows a very small nonzero
> number... during intensive simulation not sure why this would be
> unoccupied.
>
> GPU utilization seemed negligible, doesn't seem like GPU acceleration was
> used.

## 244. Replay a simulation without recomputing

> A 'Replay sim' button next to 'Clear waterfall' to quickly replay for
> visualization, etc, without recomputation, the previous simulation, could
> be useful.
>
> The pattern evidence plot goes away if clicked. Replay sim should also
> replay the pattern evidence plot. Pattern evidence plot looks cut off, not
> well sized to the available GUI area.

## 245. Whose waveform is on the screen?

> Although the simulator runs faster than real-time, it may still be helpful
> to see the waterfall plot, etc, update during the simulator run.
>
> The waterfall, waveform, etc, plots, seem to show transmitted waveform
> rather than received waveform during simulation before the automatic
> replay. Better to show what the receiver is getting.
>
> Left half of the waveform plot shows flatline during both simulation and
> replay, which suggests a defect and is a waste of GUI real estate. It is
> preferred and important the simulation run as fast as possible.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 240 | [`d6921a51` → `7b31fde9`][diff240] | With `build/dev/fast_channel_probe` available, run `python3 tools/fast_manual_cases.py --output report.json` in a fresh tree. Check the encrypted 384-byte attachment at seed 417 for exact bytes, authentication and physical completion in both rows. CTest `fast_manual_cases` checks only the runner. Use `test_gui_fast_live --loopback` for simulated audio and `docs/fast-radio-capacity.md` for the separate short cable trials. |
| 241 | [`26df83a2` → `43ef7421`][diff241] | Run `python3 -m unittest discover -s _zLab -p test_browser_bridge.py` and `test_gui_native`. Change the setting and reload in the same tab. Verify native defaults, rejection of the old browser session and continued availability of the simulated host. Deliberately saved timing choices should still round-trip. |
| 242 | [`e0e48f33` → `43ef7421`][d241c] | Run `python3 -m unittest discover -s _zLab -p test_app.py` and repeat with `test_deploy.py`. Change availability in the fake catalog. Check startup order, refresh and explicit choice. Compare the parallel job count in the generated CPU, CUDA and Vulkan commands with their reports. |
| 243 | [`e0e48f33` → `4629135c`][diff243] | Run `test_gui_bitmaps` and `test_gui_native`. Vary the compute host's CPU quota and memory limit. Compare visible device usage with receiver workspace and recorded GPU work. Check missing measurements, multiple devices and the selected device. |
| 244 | [`e0e48f33` → `4629135c`][diff243] | With `build/dev-cli-web/datapump-worker` available on Linux, run `LAB_RUN_SIMULATION=1 python3 -m unittest discover -s _zLab -p test_simulation.py`. Check Pattern evidence is visible, progresses in order and can replay again without another decode. Compare Pattern steps, messages and calendar before and after. |
| 245 | [`43ef7421` → `4629135c`][diff245] | Run `test_gui_robust_live --simulation-rx-preview` and `test_gui_bitmaps`. Change the channel while keeping the transmitted bits fixed. Check the preview changes before playback and matches received samples, including the first half of the plot. Separate modeled input time from elapsed computation. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 240. Fast Modem over HF and the Moon · changes

- [`d6921a51` → `8f725cc2`][d240a] Introduce the manual case runner and measure both SSB profiles.
- [`8f725cc2` → `7b31fde9`][d240b] Correct acquisition, timing and completion and check the encrypted short transfers.

#### 241. Starting zLab with fresh settings · changes

- [`26df83a2` → `6d7487b5`][d241a] Track the attached browser. Reload still reused the previous snapshot.
- [`6d7487b5` → `d3482db2`][d241b] Start a fresh simulation on reload while retaining the host.
- [`e0e48f33` → `43ef7421`][d241c] Restore the automatic audio timing choice and preserve explicit settings.

#### 243. What is the simulator using? · changes

- [`e0e48f33` → `43ef7421`][d241c] Add histories for the worker host and distinguish temporary receiver allocations.
- [`d408fd3a` → `4629135c`][d243b] Separate CPU-time capacity from thread count and show measured device work.

#### 244. Replay a simulation without recomputing · changes

- [`e0e48f33` → `43ef7421`][d241c] Capture completed simulation output for replay.
- [`43ef7421` → `d408fd3a`][d244b] Advance saved evidence during playback without changing results.
- [`d408fd3a` → `4629135c`][d243b] Keep the evidence visible and check the full plot geometry.

#### 245. Whose waveform is on the screen? · changes

- [`43ef7421` → `d408fd3a`][d244b] Display samples during the run and separate finite processing from playback.
- [`d408fd3a` → `4629135c`][d243b] Use the latest receiver input, correct the trace and distinguish modeled and compute time.

[diff240]: https://github.com/mirage335-colossus/pumpModem/compare/d6921a513b1e96d5fc8003f3e7f4366490c6e7a9...7b31fde984ba416016319560c2a67d147cbeb8d6
[d240a]: https://github.com/mirage335-colossus/pumpModem/compare/d6921a513b1e96d5fc8003f3e7f4366490c6e7a9...8f725cc2c9821cfbb51a7c81936656c30191d612
[d240b]: https://github.com/mirage335-colossus/pumpModem/compare/8f725cc2c9821cfbb51a7c81936656c30191d612...7b31fde984ba416016319560c2a67d147cbeb8d6
[diff241]: https://github.com/mirage335-colossus/pumpModem/compare/26df83a20044d59e65dbe8826e46dc3c98abfcf3...43ef742106c8d30b776406c87b03d7059e690a05
[d241a]: https://github.com/mirage335-colossus/pumpModem/compare/26df83a20044d59e65dbe8826e46dc3c98abfcf3...6d7487b5f1a4f6289245b8e1304005e7c3f05683
[d241b]: https://github.com/mirage335-colossus/pumpModem/compare/6d7487b5f1a4f6289245b8e1304005e7c3f05683...d3482db2a029e40ee5a4b6b39e9e61ee1218e1a4
[d241c]: https://github.com/mirage335-colossus/pumpModem/compare/e0e48f336ad972e89f3a5d89b7725410ccc62a9d...43ef742106c8d30b776406c87b03d7059e690a05
[diff243]: https://github.com/mirage335-colossus/pumpModem/compare/e0e48f336ad972e89f3a5d89b7725410ccc62a9d...4629135cc820d1cd4ba1392dd21f356e56cb7152
[d243b]: https://github.com/mirage335-colossus/pumpModem/compare/d408fd3a5af64efa401d019b46717a756b2775f7...4629135cc820d1cd4ba1392dd21f356e56cb7152
[d244b]: https://github.com/mirage335-colossus/pumpModem/compare/43ef742106c8d30b776406c87b03d7059e690a05...d408fd3a5af64efa401d019b46717a756b2775f7
[diff245]: https://github.com/mirage335-colossus/pumpModem/compare/43ef742106c8d30b776406c87b03d7059e690a05...4629135cc820d1cd4ba1392dd21f356e56cb7152
