# pumpModem benchmark · zLab simulation

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
Use simulated providers, temporary storage and no real credentials or cloud
resources. Run the Python checks from `_zLab` with the rest of the source
tree present. The Tk tests need a display, which can be a virtual one.

## 175. Starting and ending a simulation

> The point of this developer tool is to automate the process of setting up a
> RunPod and doing simulation.
>
> The user needs to get a RunPod instance going, open the simulation program,
> then after closing the simulation program, get rid of the RunPod instance,
> etc. That's it. It's not complicated, and the user interface shouldn't be
> either.
>
> Terminating a pod should show up in the list of pods. End simulation from
> the standalone developer app GUI doesn't seem to terminate anything. The
> app hangs when attempting to close.

## 176. A CPU-only host

> The zLab simulator does not seem to work on CPU only hosts, with an error
> message about GPU not available.
>
> 'GPU reception unavailable: Vulkan 1.2 instance initialization failed'
>
> Whether to use GPU acceleration or not is supposed to be a runtime choice,
> not decided at compile time. GPU should be checked (enabled) by default if
> and only if a GPU is present. If at runtime a GPU is not available, then
> the GPU checkbox should grey out, unselectable, and off by default.

## 177. Choosing an instance

> Please adapt zLab to also offer Linode instances. The preferred instance
> should be the lowest rate 256 CPU Linode instance.
>
> Not every Linode instance region is needed. Please narrow this to US IAD,
> US LAX, the nearest to US Austin Texas, and the cheapest. Redundant
> instances should not be shown. Linode instances between 32 CPU or less, and
> more than 2 CPU, are not interesting.
>
> The zLab app should ask before terminating Linode instances, such as if
> an attempt is made to close the zLab app.
>
> Likewise, closing the browser, etc, should not end the Linode instance,
> and a button should be available to explicitly restart simulation on an
> already running Linode instance.

## 178. Which version is being simulated?

> The zLab capability will be used for simulating a new modem, other than
> Fast Modem or Robust Modem, and there will be other changes as well.
>
> I would prefer unifying the zLab web/wasm binary, code, etc, used, with
> that used by the more usual portable binaries built, etc, to ensure zLab is
> testing the latest functionality.
>
> RunPod instances should be strongly preferred for experiments. RunPod GPU
> and Linode 256 CPU instances remain available.

## 179. Waiting for the source upload

> zLab... uploading the source bundle to the compute host... sure takes
> longer than it used to...
>
> The other source code related steps... dependencies... compiling... also
> take longer, to the point it takes a long time even with ~100vCPUs

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 175 | [`d25df5e3` → `ea0368c3`][diff175] | Run `python3 -m unittest test_app test_runpod test_gui_integration`. Follow a fake instance through startup, opening the worker and termination. Cancel during creation, lose a reply and stall a close request. Check ownership, visible state and cleanup. |
| 176 | [`ad09fe13` → `ba33fb29`][diff176] | Run `python3 -m unittest test_app test_deploy` and the native `test_gui_native`. Check the common build, explicit CPU selection, worker options and unavailable-device fallback. Compare default and forced choices with the GUI state. |
| 177 | [`a19605bf` → `d547b69b`][diff177] | Run `python3 -m unittest test_linode test_linode_ownership test_gui_integration`. Check stock, price ties, duplicate regions and size fallback. Close the browser and restart on the same simulated instance. Close zLab with two instances running. Cancel and keep-and-quit must preserve both. Terminate only explicitly approved, owned instances. |
| 178 | [`d547b69b` → `c0c1e459`][diff178] | Run `python3 -m unittest test_portable test_gui_integration`. Check a matching package, mismatched browser and worker, interrupted transfer and reuse of a verified installation. Confirm the preferred provider and explicit alternatives survive refresh. |
| 179 | [`f7b45b39` → `1adb0331`][diff179] | Run `python3 -m unittest test_deploy`. Measure source bytes sent on the first simulated upload, a verified repeat and a damaged cache. Expect no source upload on the repeat. Check invalidation and the generated build commands. This does not measure remote wall time. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 175. Starting and ending a simulation · changes

- [`d25df5e3` → `e7c8b815`][d175a] Introduce the standalone simulation application and worker launch.
- [`e7c8b815` → `6d7487b5`][d175b] Simplify startup and handle queued, terminating and missing instances.
- [`6d7487b5` → `ea0368c3`][d175c] Reconcile late replies, interrupted sessions and shutdown with stalled requests.

#### 176. A CPU-only host · changes

- [`ad09fe13` → `11dabf96`][d176a] Allow the same build to run with and without a GPU.
- [`a7846929` → `4468e6c6`][d176b] Handle runtime discovery and disable unavailable controls.
- [`9199554e` → `ba33fb29`][d176c] Distinguish the automatic startup choice from a saved or explicit CPU preference.

#### 177. Choosing an instance · changes

- [`a19605bf` → `0c8444df`][d177a] Add Linode selection, lifecycle handling and reconnect support.
- [`0c8444df` → `d547b69b`][d177b] Correct the shortlist and selection behavior across catalog refreshes.

[diff175]: https://github.com/mirage335-colossus/pumpModem/compare/d25df5e3bdd956c8f1eccba76b090a27bb37848d...ea0368c3d1ae31a0e4535373baf33233677e6f41
[diff176]: https://github.com/mirage335-colossus/pumpModem/compare/ad09fe134dc0b47637a93cb847d01abfdac2d47c...ba33fb29b1e2074f013acb99c0aa6c2ff6c1bd42
[diff177]: https://github.com/mirage335-colossus/pumpModem/compare/a19605bf6da16816870e12bdafdc31c64d8964e2...d547b69b0a12f46b29d28cc54ad53fd0e7a1d559
[diff178]: https://github.com/mirage335-colossus/pumpModem/compare/d547b69b0a12f46b29d28cc54ad53fd0e7a1d559...c0c1e4596cf2b20c549d5385e26eaa70d9eaf7d9
[diff179]: https://github.com/mirage335-colossus/pumpModem/compare/f7b45b39f48dcbafe1172990686b14af7c027e0b...1adb033182a4d0408208dfb67742e1e75737ec43
[d175a]: https://github.com/mirage335-colossus/pumpModem/compare/d25df5e3bdd956c8f1eccba76b090a27bb37848d...e7c8b815ffe9cbcd7433ed56ef6a65848a83d5ae
[d175b]: https://github.com/mirage335-colossus/pumpModem/compare/e7c8b815ffe9cbcd7433ed56ef6a65848a83d5ae...6d7487b5f1a4f6289245b8e1304005e7c3f05683
[d175c]: https://github.com/mirage335-colossus/pumpModem/compare/6d7487b5f1a4f6289245b8e1304005e7c3f05683...ea0368c3d1ae31a0e4535373baf33233677e6f41
[d176a]: https://github.com/mirage335-colossus/pumpModem/compare/ad09fe134dc0b47637a93cb847d01abfdac2d47c...11dabf96c147ed555fc2f4edfcf4f97a4c2d5adc
[d176b]: https://github.com/mirage335-colossus/pumpModem/compare/a7846929c459f3882e97a0cf93fe821ab77aeceb...4468e6c66c04b144d1f534b7c3f8a83de20c8738
[d176c]: https://github.com/mirage335-colossus/pumpModem/compare/9199554e641284e553785b51929be5255c6291b0...ba33fb29b1e2074f013acb99c0aa6c2ff6c1bd42
[d177a]: https://github.com/mirage335-colossus/pumpModem/compare/a19605bf6da16816870e12bdafdc31c64d8964e2...0c8444df218202c9f15b67164b8cd7f18f91c42d
[d177b]: https://github.com/mirage335-colossus/pumpModem/compare/0c8444df218202c9f15b67164b8cd7f18f91c42d...d547b69b0a12f46b29d28cc54ad53fd0e7a1d559
