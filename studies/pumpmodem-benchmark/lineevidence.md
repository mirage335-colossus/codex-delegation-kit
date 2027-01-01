# pumpModem benchmark · Interference in the satellite recordings

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 530. Is that a steady carrier?

> Regarding the live Matrix Modem FSK satellite testing...
>
> Such interference was easily distinguishable as irrelevant. Bright high
> amplitude, possibly a steady carrier, definitely not at the expected FSK
> rate/spacing, etc.
>
> Please check the recordings. How steady are these, actually? Is the
> situation much the same at the different receivers?

## 531. How much sensitivity are we losing?

> Although quiet channel is a good assumption, live Matrix Modem FSK
> satellite testing has had to use additional filtering without which the
> standard Matrix Modem FSK decoder apparently cannot receive with good
> sensitivity.
>
> That may have something to do with overwhelming lower precision
> arithmetic, or other issues. Please determine how much difference this
> makes, and why, using the actual decoder.

## 532. Would one filter do?

> A truly all-purpose filter to automatically remove such noise as birdies,
> power supply harmonics, pulses, etc, before more sensitive,
> computationally intense processing, seems plausible, and would be very
> beneficial for Matrix Modem FSK.
>
> Please compare possible implementations. How well would that work on a
> quiet channel? Please do not overstate the implementations. Better
> implementations may still be found.

### Offline setup

Use a disposable Linux copy. For 530–531 retain the audio, dial logs, packet
times and orbits in `_ref/satellite/Astra-6.3/measurements/` at **Before**.
For 531 use the historical development build with Ninja. For 532 synthetic
inputs suffice. No live radio or network is needed.

## Reference changes

**Evaluator only.** These are three investigations in one research commit.
Score them separately as alternatives, or use them together as one study.
The subsequent receiver change is [task 332](matrixobservations.md#332-an-overwhelming-carrier).
Paths below are under `_ref/interference_distortion-matrixModem/Opus-5.6/`.

| Task | Before → After | What to check at After |
|---|---|---|
| 530 | [`5d4f09ea` → `9ac8d684`][diff530] | Build `measurements/line_census.cpp` and `line_profile.cpp` with C++20. From the repository root use `run_census.sh` and `run_profiles.sh` with the matching binary. Compare audio and radio frequency across 25 recordings. Check width and phase memory for the four lines. Stable power alone establishes neither a pure tone nor its source. |
| 531 | [`5d4f09ea` → `9ac8d684`][diff530] | Use `measurements/build_harness.sh` and run `decoder_threshold` with `white 16 4`, `NM 16 4`, `live` and `live-checks` separately. Check both tone rates. The recorded penalty was 14–18 dB in FP32. Explain how the line affects scoring and why the centred JO-97 replay differs between one and six search windows. Keep injected signals separate from off-air results. |
| 532 | [`5d4f09ea` → `9ac8d684`][diff530] | Follow `calc/README.md` for `candidate_chains.cpp`, including the `holds` case. Compare isolated pulses, a strong wide line, simultaneous interference and the fate of long wanted tones in clean noise. Account for known timing and motion, the small sample and the failures. These are model comparisons only. |

[diff530]: https://github.com/mirage335-colossus/pumpModem/compare/5d4f09ea67904d7e91b59024bbe23d72a8f84dce...9ac8d68470c4b52e4012fb08eafaadc001c054fd
