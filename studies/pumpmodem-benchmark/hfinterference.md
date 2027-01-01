# pumpModem benchmark · HF interference and recorded reception

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the
agent only the quoted prompt and the **Before** tree without Git history.

## 535. Could the repeating interference be detected?

> There is a momentary interference on shortwave frequencies approximately
> every two seconds.
>
> Please use the two minute recording from the IC-7100 wide IF over USB.
> Please create a simulation to determine whether this or similar
> interference if regular enough could be detected far below the noise
> floor, after 150dB of path loss and on a typical 10MHz HF noise floor, at
> long distance, if transmitted at maybe 2mW power.
>
> Please include receiving this through HF Worst spread as well.

## 536. Can the 30 m recordings be received?

> Please revisit weak, low-rate HF reception with these later 30 m
> recordings. Does Matrix FSK receive the messages through this kind of
> path? It may be useful to see the lowest practical transmission power,
> as close to the noise floor as practical, to see how the receiver copes
> with a particularly difficult situation. Please make the offline replays
> useful and repeatable.

Task 536 is a [reconstructed brief](../pumpmodem-benchmark.md#historical-prompts).

## Reference changes

**Evaluator only.** For 535, supply only the archived lossless recording
listed below. Keep its capture notes and study with the evaluator.
For 536, supply only the raw archive inputs listed below. Keep the field
report and analysis out of the agent's copy. Do not connect a radio or
transmit.

| Task | Before → After | What to check at After |
|---|---|---|
| 535 | [`f09a7b5a` → `bc0b4abe`][diff535] | Reproduce the standalone HF interference study against the supplied recording. Check event times and controls, then review the periodic-energy detector and known-waveform cases under flat and HF Worst channel settings. Assess whether detection is supported for this captured background, assumed 10 MHz noise floor, 150 dB path loss and stated power cases. Separate modeled detection from identification of the captured interferer or proof of an over-the-air link. |
| 536 | [`53f06479` → `684ad72a`][diff536] | Follow the stages below. At the final tree build `test_matrix_interference` and `test_matrix_hf_recordings` explicitly. Run `test_matrix_interference --section-sensitivity`, `test_matrix_hf_recordings --archive PATH --sections` and `test_matrix_hf_recordings --archive PATH --sections-all` against the supplied archive. Compare matched controls and every field replay. Check message identity and quiet-slot closure only after each receive decision. Keep calibrated RF power and wideband site noise claims outside the result. |

### Offline setup for task 535

Use Linux, C++20, GCC 14.2, FFTW 3.3.10 and libsndfile 1.2.2 to reproduce
the saved tables. Compile the study with the command in
`_appraisal/interference-examples/README.md` at **After**, but do not give
that README or any files from `_appraisal/interference-examples/` to the
agent. Supply only
`_ref/interferece-examples/ic7100-20261229T062929Z-10136000Hz.flac`.
The captured 120-second stereo IF file is 14,683,818 bytes. Other C++
standard libraries may draw different random samples. In that case compare
the method and supported conclusions instead of requiring identical tables.

### Offline setup for task 536

Build the native tests with `BUILD_TESTING=ON`, libsndfile and
double-precision FFTW3. From
`_ref/interference_distortion-matrixModem/measurements/cedar-park-hf-20261229/`
at **After**, copy `recordings.tsv` and the 15 lossless files in `air/`
for A, B, B2 and A2 at ak, ca, rose and va. There is no A-va trial.
Give the agent the first five columns from `timing/runs.tsv` for those
runs. The reference is 1,550 Hz, compact 16 positions at 31.25 Hz,
Public Amateur, FEC 0, ordinal zero. A and A2 use eight copies with
640 ms tones. B and B2 use two with 2,560 ms tones. Take 339 seconds
from +24 seconds in each recording.

Use this archive directory as `PATH`. Withhold the message, timing fits,
analysis and expected outcomes. The December 28 controls are in **Before**.

### Development stages

Task 536 starts after [task 2](../pumpmodem-benchmark.md#2-weak-signal-hf-reception).
Use the same recordings throughout.

#### 536. Can the 30 m recordings be received? · changes

- [`53f06479` → `8bcf52ee`][d536a] Check the initial receiver and synthetic interference tests.
- [`8bcf52ee` → `db0941c9`][d536b] Check the later phase and timing cases alongside the interference regression.
- [`db0941c9` → `684ad72a`][d536c] Use the raw 29 December 30 m recordings above. Verify that the receiver checks can be repeated against the real captured samples.

[diff535]: https://github.com/mirage335-colossus/pumpModem/compare/f09a7b5a15156c5e5b20080fa7c598dcf80023de...bc0b4abeef68094c7b58c43a91cebafa1179a35a
[diff536]: https://github.com/mirage335-colossus/pumpModem/compare/53f064795e6931fd960bc59c6150e9bf4203a870...684ad72a03b1b398ad5d9edd3b8b79600e3daa31
[d536a]: https://github.com/mirage335-colossus/pumpModem/compare/53f064795e6931fd960bc59c6150e9bf4203a870...8bcf52ee625a33ebd49747916e03e498b1c4fbb7
[d536b]: https://github.com/mirage335-colossus/pumpModem/compare/8bcf52ee625a33ebd49747916e03e498b1c4fbb7...db0941c948d78551873323c05ef4dff81150754b
[d536c]: https://github.com/mirage335-colossus/pumpModem/compare/db0941c948d78551873323c05ef4dff81150754b...684ad72a03b1b398ad5d9edd3b8b79600e3daa31
