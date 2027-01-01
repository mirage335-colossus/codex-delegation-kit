# pumpModem benchmark · Power and gaps in satellite returns

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 568. Narrowing the tones on FM satellites

> Regarding Matrix Modem FSK through ISS and SO-50...
>
> Apparently, narrowing to 500Hz could further increase useful transmitted
> power. Keeping the number of tone positions high might also help keep
> receiver search reasonable, computational ceiling high, at high
> sensitivity for low SNR.
>
> Please implement comprehensive improvements.

## 569. Where did the signal go as AO-73 came down?

> Regarding the 28 December AO-73 passes...
>
> Please plot on a line/scatter graph, the variation in decibels, between
> the influence of transmit power on received SNR, and the expected amount
> of that influence given an ideal 70cm vertical antenna, distance of the
> satellite to transmitter and receiver, elevation over the earth at
> transmitter and receiver, etc.
>
> I would like to see the ideal prediction, vs less predictable variations.
> There have been other live tests of AO-73 passes. Please use those as
> well. Was the satellite limiting power output? How much margin was there?

## 570. The morning SONATE-2 pass

> Regarding the 31 December SONATE-2 pass, 10:48 UTC...
>
> Please assemble strong positions across all recordings, and attempt to
> use the GUI processing path to do an analog decode.
>
> Is it possible SONATE-2 deliberately limits transmit time, and that may
> have accounted for the first (middle) of the two prolonged interruptions
> in local reception of satellite replies?

### Offline setup

Use the simulated radio or local recordings. No live station is needed.
From **After**, supply only the following inputs alongside **Before**.

- **569** In `_ref/satellite/Astra-6.3/measurements/ao73-power-sweep-20261228/`,
  take `captures/`, `orbits/`, `station/tx-*.log` and
  `analysis/analysis-transmit-events.csv`. Earlier New York recordings are
  in `ao73-matrix-20261228/` at **Before**. Supply first UTC, packet
  count and input frame count from line one of each evening
  `analysis/margin-live-*.native.log`. Omit filenames and fitted offsets.
  Account for the 115 ms dial-command delay.
- **570** In `_ref/satellites/SONATE-2/20261231-1048/`, take the four
  `remote/` streams (`.s16` and `.adpcm`), their packet and frame tables,
  `station/slots.tsv` and `station/preclose/decisions.tsv`. The local
  station retained decisions only. Use 48 kHz wide USB IF for `SNif`
  and 12 kHz NFM for `SNfm`. FW2 uses signed little-endian 16-bit PCM,
  NTX3 uses OpenWebRX IMA ADPCM. Use 10:48:14–10:54:38 UTC and a 0.18 s
  transport estimate. Keep the merged tables and decoded text hidden.
  [Task 617](passarchives.md#617-the-evening-sonate-2-pass) uses a different
  transmission and GUI version at 23:26 UTC.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 568 | [`618641c9` → `db64aaad`][diff568] | Run `test_matrix_fm_exciter`, `test_satellite_link` and `test_satellite_fm`. Compare the weakest position as well as the mean useful power through the relay. Check a 50-bit page and a longer interleave, including the blind receiver and quiet ending. |
| 569 | [`0a933717` → `874e1a22`][diff569] | From the power sweep archive run `python3 -B compare.py` in `comparison/`. Check the two 35 W evening bursts against both range-only and vertical-antenna predictions. Repeat the paired background trials in `analysis/noise-replay.md`. Keep unmatched bursts out of the SNR fit. State whether the measurements establish a saturation point. |
| 570 | [`f2b5be00` → `6848e5d8`][diff570] | Run `python3 reproduce.py full` from the pass directory with the Linux dev build. Check 53 correct local positions and whether remote recordings add any. Compare the offline completion with missed and shifted controls. Neither reception of the final byte over the air nor a transmitter timeout was established. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 569. Where did the signal go as AO-73 came down? · changes

- [`0a933717` → `19ea701c`][d569a] Measure the FSK and Morse separately, compare the morning and evening returns and plot each pass.
- [`19ea701c` → `874e1a22`][d569b] Retain the baseline audio, compare receiver margins and bound what the power sweep establishes.

[diff568]: https://github.com/mirage335-colossus/pumpModem/compare/618641c92d5a3790e236a92eea1edeb2b694f712...db64aaad3e928a6c558438320d6cd5e9bda1b2d2
[diff569]: https://github.com/mirage335-colossus/pumpModem/compare/0a9337170bcfda2be35de862c32fc8073a4d9c98...874e1a22cdc04651bbae4f571b4f605999ead498
[d569a]: https://github.com/mirage335-colossus/pumpModem/compare/0a9337170bcfda2be35de862c32fc8073a4d9c98...19ea701ca231aa5dbb91d7fcbce8a3fac6947bd2
[d569b]: https://github.com/mirage335-colossus/pumpModem/compare/19ea701ca231aa5dbb91d7fcbce8a3fac6947bd2...874e1a22cdc04651bbae4f571b4f605999ead498
[diff570]: https://github.com/mirage335-colossus/pumpModem/compare/f2b5be0037a3d2f866e3fed3aad013b8593203f0...6848e5d835be85bb03573540cf68e2d03b95a02a
