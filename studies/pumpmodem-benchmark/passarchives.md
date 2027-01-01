# pumpModem benchmark · Two passes across New Year

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
Task 619 is a [reconstructed brief](../pumpmodem-benchmark.md#historical-prompts).

## 617. The evening SONATE-2 pass

> 31 December SONATE-2, 23:26 UTC, Balanced...
>
> Not yet hearing any replies back from the satellite.
>
> Is the normal GUI able to analog decode the message transmitted? If not,
> why were the replies not decodable as analog?
>
> Please check with the web radio recordings as well. Please ensure all
> information, lessons learned, web radio recordings, data points, etc, are
> saved in the repository.

## 618. Near zenith on RS-44

> Regarding the 1 January RS-44 recordings from multiple sites...
>
> This was nearly a zenith pass. Recording continuously from multiple
> sites, ensuring best coverage, may help gather significant information
> about the unpredictable combination of less than ideal vertical antenna
> and nearby terrain, trees, etc.
>
> Preferably enough to plot a detailed line graph of downlink power from
> the satellite throughout the pass, based on SNR ratio for the tones at
> their expected frequencies and amplitudes.

## 619. Did the GUI keep the whole recording?

> Regarding the Colorado recording of RS-44, replayed through the Matrix
> Modem satellite GUI...
>
> “Pass ended · possibly partial text”
>
> The session log also says `capture_failed=1`.
>
> Was part of the audio lost? Did the whole message get through? Please
> check the timing as well.

### Offline setup

Use local copies of these inputs from **After** in `_ref/satellites/`.
Keep the reports, derived results and analysis code with the evaluator.
Join split files in numeric order into new files outside the checkout.

- **617** Under `SONATE-2/20261231-2326/` supply `capture.tsv` and
  `capture.f32le` from `station/pass-1798759602810273-0/`. Supply
  `station/slot-timing.tsv` and only the window record from `events.log`
  for comparison after decoding. Include the six streams named by
  `web-maps/`, their timing tables and raw files under `sdr/`. Join
  the three pieces of `FW-SNif-1.s16`. The NM source is in `alamogordo/`.
  Use the projector already in the morning archive with the evening
  window, 23:26:46–23:33:10 UTC. Try each recording separately.
- **618** Under `RS-44/20270101-0125/pass/` supply the top-level
  `.adpcm`, paired `.tsv` and `.orbit` files, `results/geometry.csv`
  and `reference/actual.tsv`. These are 48 kHz USB recordings. The
  packet maps give arrival milliseconds, cumulative bytes and dial Hz.
  Fit each site separately. Use the known tones for measurement only.
- **619** Under `RS-44/20270101-0125/pass/` supply the reassembled
  `calibrated/sent.s16` and `capture.f32le`, along with `capture.tsv`,
  `events.tsv` and `session.txt` from
  `calibrated/data/datapump/matrix-passes/pass-1798767015372717-0/`.
  Both streams are 48 kHz. The transmission starts at Unix time
  1798767108.096 and lasts 491.52 s. Include the station and receiver
  screenshots `station/013148.png`, `calibrated/shots/020302.png` and
  `calibrated/pass-ended.png`. Withhold the analysis and text comparison.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 617 | [`03d9b189` → `47ace51f`][diff617] | Use Satellite Tunnel → Simulation → Replay pass with channel 0, AMATEUR zeros, Balanced and then Auto. Check the 63 gaps and distinguish 50 strong local positions from 54 combined. The actual page required 56 correct positions. No trial verified it. Compare played, quiet and missed slots. Check that the saved audio, maps and settings suffice to repeat the analysis offline. |
| 618 | [`47ace51f` → `fc42d764`][diff618] | Follow `REPRODUCE.md` to remeasure the tones and regenerate the graph. Check Colorado and New York, off-frequency controls and both sides of the peak. Compare the change at 40–50° with the range prediction. The recordings support relative SNR, not absolute radiated power. |
| 619 | [`47ace51f` → `fc42d764`][diff618] | Run `analysis/check-record.cpp` and `analysis/session-check.py` as in `REPRODUCE.md`. Reconcile the recording, the received word and the pass-end warning [separately](#what-did-the-rs-44-replay-establish). |

### What did the RS-44 replay establish?

- **Audio.** All 39,945,600 recorded frames match the supplied PCM
  starting at frame 1,233,600. During DATA the timestamps shift by
  −99 ms while sample offsets and frame numbers remain continuous.
- **Message.** Compare the screenshots with `results/text-match.txt`.
  The received word `1111101100` matches the entire scheduled text
  `ab3pi`. Pass end arrived before five quiet slots could be scored,
  so the receiver could not establish that no more text was coming.
- **Session.** In `events.tsv` the word decision precedes pass end, then
  capture failure and cancellation. The writer reports zero missing
  blocks, samples and events. Preserve both findings.

Score the audit only. The replay cannot explain the later capture failure
or establish how the **Record pass** toggle affects reception. The
[comparison in 450](passaudio.md#what-changes-when-recording-starts)
covers that control.

[diff617]: https://github.com/mirage335-colossus/pumpModem/compare/03d9b189ea84c0d28b020f75141dfd05ea61eee0...47ace51fece53920fcf6f486db5e02c090ff5be8
[diff618]: https://github.com/mirage335-colossus/pumpModem/compare/47ace51fece53920fcf6f486db5e02c090ff5be8...fc42d7642392352a2601c3c44b1a48306f725b79
