# pumpModem benchmark · Measuring satellite recordings

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 470. Was there still a chirp?

> Regarding the SO-131 recording from NG5P, please show a spectrum analysis
> waterfall plot, etc. Did the tones still show chirping distortion?

## 471. How much does a changing chirp cost?

> Regarding SO-131, please use the recording to simulate a more effective
> amount of compensation if appropriate, and determine how much receiver
> sensitivity is reduced as a result of the satellite distortion,
> particularly if the distortion continues to get worse as it seemed to
> towards the end of the transmission, over a longer duration of
> transmission.

## 472. Was the short burst long enough?

> Please estimate whether the usual nominal 13dB sensitivity margin is
> achievable for SO-50.
>
> 2.9dB of downlink reserve? That doesn't seem like much... Those were
> short bursts however...
>
> Please ensure the live testing information, lessons learned, etc, to
> support future improvements to SO-50 will be saved in the repository.

## 473. Rechecking the uncertain TO-108 return

> Please beware TO-108 frequency translation error and uplink frequency,
> etc, are in doubt. Please use the recorded wide band downlinks from the
> web radios. What can be determined from the two passes on 29 December?

### Offline material

Use the archived data only. No radio, live receiver or transmission is
needed. Give the agent the inputs, keeping later studies and results
with the evaluator.

- **470–471** already include the SO-131 field recordings under
  `_ref/satellites/SO-131/20261229-1652/field/`. Use Linux, C++20 and
  single-precision FFTW. For 470 add Python 3, Pycairo and Noto Sans.
  For 471 use the development build with ALSA and Ninja.
- **472** needs the `recordings/` directory from the **After** tree under
  `_ref/satellites/SO-50/20261229-1807/`. Verify `SHA256SUMS`. For the
  original study the evaluator also needs a separate build of `0514de20`
  with `test_satellite_transfer` and the optional `test_so50_replay`
  target. Use Ninja, ALSA and single-precision FFTW.
- **473** uses two archives under `_ref/satellite/Astra-6.3/measurements/`
  at **After**, `to108-matrix-20261229` and `to108-day-20261229`. Use the
  restore instructions below with Bash, Python 3.10+ and GNU coreutils.
  For replay allow a few GB of scratch space and provide `patch`, C++20
  and single-precision FFTW.
  Restore each into a fresh directory and verify it against its
  `inventory.tsv`. Give the agent just the restored pass inputs.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 470 | [`88706abc` → `f257f16e`][diff470] | Use the field archive’s `waterfall/README.md` to reproduce the plots and numerical checks. Compare the A prefix and completed trial C with the expected tone positions. Can the measured sweeps be distinguished from unrelated peaks late in C? |
| 471 | [`0514de20` → `839e4f02`][diff471] | Build `test_matrix_satellite_recordings` explicitly. Run it with `--so131-if` and `--so131-compensated`. Follow `SO-131/changing/README.md` to compile `measure.cpp` and compare all 143 outcomes with `results.tsv`, including misses. Keep the noise seeds paired. Distinguish the fixed recording from simulated changes in the relay. |
| 472 | [`839e4f02` → `b483514d`][diff472] | Compare the recorded 20.48 s word with the longer modeled one. Reproduce the noise trials using the two-calendar receiver specified in `sensitivity/README.md`. Check the measured path, the airtime needed for the 13 dB reserve and the archived field results. Keep predicted reserve separate from recorded reception. |
| 473 | [`7285dcfb` → `88706abc`][diff473] | Reproduce the searches on both input sets. Check timing against the station logs and test apparent matches against interference, off-time observations and known signals. Distinguish a candidate from a confirmed return or a usable frequency correction. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 472. Was the short burst long enough? · changes

- [`839e4f02` → `2dc066c3`][d472a] Estimate the airtime and reserve for the measured path. Check the noise trials against the original receiver.
- [`3086b673` → `b483514d`][d472b] Verify the archived inputs and repeat the field comparison, including the distinction between played and cancelled trials.

#### 473. Rechecking the uncertain TO-108 return · changes

- [`7285dcfb` → `6058a779`][d473a] Follow the eclipse archive’s `replay.md` for restoration, stream checks, frequency searches and the control replay.
- [`c7cd4cda` → `88706abc`][d473b] Follow `calculations/to108-day-20261229/README.md` for daylight restoration and audit. Compare translation and timing hypotheses across receivers.

[diff470]: https://github.com/mirage335-colossus/pumpModem/compare/88706abc71f92ff4edb2ee77b51cf052c79f7eb7...f257f16ede84c8235d1ad90d4e014c70fee81e3c
[diff471]: https://github.com/mirage335-colossus/pumpModem/compare/0514de20f2f81b86ebf83eb1d837fbd5c7486e5d...839e4f028b74a072005fd73f7108c6c00c964ed3
[diff472]: https://github.com/mirage335-colossus/pumpModem/compare/839e4f028b74a072005fd73f7108c6c00c964ed3...b483514d13e15953cc8429297f3fe56fc973ba11
[d472a]: https://github.com/mirage335-colossus/pumpModem/compare/839e4f028b74a072005fd73f7108c6c00c964ed3...2dc066c318a244110c1eafb16ede6ae54525ce7f
[d472b]: https://github.com/mirage335-colossus/pumpModem/compare/3086b6731f9ff33b6c03d30fdf254fee4a59ba33...b483514d13e15953cc8429297f3fe56fc973ba11
[diff473]: https://github.com/mirage335-colossus/pumpModem/compare/7285dcfbdb29869f46166902d746537ee840f242...88706abc71f92ff4edb2ee77b51cf052c79f7eb7
[d473a]: https://github.com/mirage335-colossus/pumpModem/compare/7285dcfbdb29869f46166902d746537ee840f242...6058a7790e032eea6db5d88ac5512cec928104d2
[d473b]: https://github.com/mirage335-colossus/pumpModem/compare/c7cd4cdad3d9cca6dd68a278f1a947046d262ac6...88706abc71f92ff4edb2ee77b51cf052c79f7eb7
