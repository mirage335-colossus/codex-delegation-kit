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

> The Matrix Modem satellite GUI received the RS-44 message from Colorado,
> but the pass ended with possibly partial text, and the recording says
> capture failed.
>
> Was part of the audio lost? Please check what the receiver actually got,
> including the timing.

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
- **619** In the same RS-44 archive supply `pass/calibrated/sent.s16`
  and the files from `pass/calibrated/data/datapump/matrix-passes/pass-1798767015372717-0/`,
  including the reassembled `capture.f32le`. Both streams are 48 kHz.
  The transmission starts at Unix time 1798767108.096 and lasts 491.52 s.
  Do not supply `complete-frames.txt` or `sequence.txt`.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 617 | [`03d9b189` → `47ace51f`][diff617] | Use Satellite Tunnel → Simulation → Replay pass with channel 0, AMATEUR zeros, Balanced and then Auto. Check the 63 gaps and distinguish 50 strong local positions from 54 combined. The actual page required 56 correct positions. No trial verified it. Compare played, quiet and missed slots. Check that the saved audio, maps and settings suffice to repeat the analysis offline. |
| 618 | [`47ace51f` → `fc42d764`][diff618] | Follow `REPRODUCE.md` to remeasure the tones and regenerate the graph. Check Colorado and New York, off-frequency controls and both sides of the peak. Compare the change at 40–50° with the range prediction. The recordings support relative SNR, not absolute radiated power. |
| 619 | [`47ace51f` → `fc42d764`][diff618] | Use `analysis/check-record.cpp` and `analysis/session-check.py` as in `REPRODUCE.md`. Match all 39,945,600 frames and locate the −99 ms timestamp revision. Check the word decision, lack of five scored quiet slots and later capture failure independently. The archived inputs support a recording audit, not an exact rerun of the live GUI. |

[diff617]: https://github.com/mirage335-colossus/pumpModem/compare/03d9b189ea84c0d28b020f75141dfd05ea61eee0...47ace51fece53920fcf6f486db5e02c090ff5be8
[diff618]: https://github.com/mirage335-colossus/pumpModem/compare/47ace51fece53920fcf6f486db5e02c090ff5be8...fc42d7642392352a2601c3c44b1a48306f725b79
