# pumpModem benchmark · Interference in the satellite recordings

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 530. Is that a steady carrier?

> Although quiet channel is a good assumption, live Matrix Modem FSK
> satellite testing has had to use additional filtering.
>
> Such interference however, is not a comparable strength Matrix Modem FSK
> signal, but was easily distinguishable as irrelevant. Bright high
> amplitude, possibly a steady carrier, definitely not at the expected FSK
> rate/spacing, etc.
>
> Please check the recordings. How steady is it? Is this much the same at
> the different receivers?

## 531. How much sensitivity are we losing?

> Although quiet channel is a good assumption, live Matrix Modem FSK
> satellite testing has had to use additional filtering without which the
> standard Matrix Modem FSK decoder apparently cannot receive with good
> sensitivity.
>
> That may have something to do with overwhelming lower precision
> arithmetic, or other issues. Lower precision arithmetic compatibility is
> generally good, so the solution should not be to throw that out.
>
> Please determine how much difference this makes to receiver sensitivity
> with the actual decoder, and why.

## 532. Would one filter do?

> Regarding Matrix Modem FSK... A truly all-purpose filter to automatically
> remove such noise before more sensitive, computationally intense
> processing, seems plausible, and would be very beneficial. This should
> help with both natural background interference, as well as with common
> sources of unintended interference, such as 'birdies' built in from the
> radio local oscillator, power supplies for lighting devices, etc.
>
> Please compare possible implementations. What happens on a quiet channel?

### Offline setup

Use a disposable Linux copy. For 530–531 retain the audio, dial logs, packet
times and orbits in `_ref/satellite/Astra-6.3/measurements/` at **Before**.
For 531 use the historical Ninja build in `build/dev` with the libraries
for `matrix_rs44_replay`. For 532 synthetic inputs suffice. No live radio
or network is needed.

## Reference changes

**Evaluator only.** These are three investigations in one research commit.
Score them separately as alternatives, or use them together as one study.
The subsequent receiver change is [task 332](matrixobservations.md#332-an-overwhelming-carrier).
Use `_ref/interference_distortion-matrixModem/Opus-5.6/` at **After**.
Run the measurement scripts from the repository root. Let `M` be the
path to that study’s `measurements/` directory and `OUT` an existing,
empty directory outside the tree.

| Task | Before → After | What to check at After |
|---|---|---|
| 530 | [`5d4f09ea` → `9ac8d684`][diff530] | Build `line_census.cpp` and `line_profile.cpp` in `M` with C++20. Pass the matching binary to `run_census.sh` and `run_profiles.sh`. Compare audio and radio frequency across 25 recordings, then width and phase memory for the four lines. Stable power alone cannot identify a source. |
| 531 | [`5d4f09ea` → `9ac8d684`][diff530] | Run `sh M/build_harness.sh OUT`, then `OUT/decoder_threshold` with `white 16 4`, `NM 16 4`, `live` and `live-checks` separately. Compare both tone rates and the 14–18 dB penalty recorded in FP32. Distinguish injected signals from the JO-97 replay. Check the uncorrected input, then compare one and six search windows at the fitted centre. |
| 532 | [`5d4f09ea` → `9ac8d684`][diff530] | Follow `calc/README.md` for `candidate_chains.cpp`, including the `holds` case. Compare isolated pulses, a strong wide line, simultaneous interference and the fate of long wanted tones in clean noise. Account for known timing and motion, the small sample and the failures. These are model comparisons only. |

[diff530]: https://github.com/mirage335-colossus/pumpModem/compare/5d4f09ea67904d7e91b59024bbe23d72a8f84dce...9ac8d68470c4b52e4012fb08eafaadc001c054fd
