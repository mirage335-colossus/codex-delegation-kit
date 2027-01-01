# pumpModem benchmark · Reading archived satellite passes

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 537. What is in the JO-97 recording?

> Regarding the JO-97 downlink from New Mexico, there are some rather
> bright lines on the waterfall. Are those related to our transmission?
> Please see how much difference that interference makes to actually
> receiving the message.

## 538. What do the AO-7 recordings establish?

> Regarding the seven transmissions through AO-7, Mode A and Mode B, did
> any of those come back? Please check that we would have been able to
> receive the message with those receiver settings.

## 539. Can the AO-73 return be found in the recordings?

> Regarding the AO-73 recordings from New York, what happened the first
> time compared to the second? Please see how much of each message the
> ordinary receiver can recover.

## 540. What can be learned from the unsuccessful TO-108 pass?

> Neither of the two receivers got the TO-108 message. Would this have been
> a matter of tuning, or when the receivers were listening? What can we
> tell from these recordings?

### Offline material

For each case verify `SHA256SUMS` at **After**. Under
`_ref/satellite/Astra-6.3/measurements/` give the agent only the listed
raw inputs and timing metadata from that archive. Withhold reports,
processed audio, replay code added later and expected results.

- **537** · `cedar-park-matrix-20261228/` · Give the NMjo-01 capture,
  dial and packet times, orbit and transmit schedule. Use its first
  2,614,561 bytes and 6,915 packet rows for the paired comparison.
- **538** · `ao7-matrix-20261228/` · Give `captures/`, `orbits/`,
  `streams.tsv` and timing, dial and profile fields from `runs.tsv`.
  From `native.tsv`, `search.tsv` and `failed-channel-control.tsv` in
  `analysis/` give columns 1–3 and 5–8 for the exact stream prefixes.
  Withhold outcomes and fitted centres. Use Public Amateur, FEC 0.
- **539** · `ao73-matrix-20261228/` · Give the original streams, dial
  and packet tables, orbits and the packet/byte limits from
  `analysis/prefixes.tsv`. Use the NORAD 39444 fill-pass plan at
  435,142,000 Hz, 3.072 s, Public Amateur, FEC 0. Withhold fitted offsets.
- **540** · `to108-matrix-20261227/` · Give the full FW and NM streams,
  packet and dial tables, orbits and `TO108-tuning.log`.

These [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts)
ask for field evidence and reproducible offline replays. The captures are
demodulated audio. Keep quiet intervals, gaps and reconnects intact.
Do not operate radios. Grade against the archived analysis and controls.
The AO-7 study used existing field binaries. Its record does not establish
that a clean build would reproduce every result.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 537 | [`58ab565a` → `5d4f09ea`][diff537] | Reconstruct the paired JO-97 replay from the archived prefix. Check raw and treated runs against the same input and receiver, inspect the tone-crossing measurements, and distinguish recovered DATA from a candidate or sensitivity claim. |
| 538 | [`5fdcc5c5` → `5cdc1b01`][diff538] | Verify the archive inventory and replay prefixes. Check both positive injected controls and unmodified negative recordings. Distinguish a local control from an actual downlink and preserve incomplete or unavailable recordings. |
| 539 | [`33cf7bfe` → `179a41a3`][diff539] | Check both openings and timing/frequency controls. The first New York recording is one quiet slot short. The second yields a complete message after offline alignment. Distinguish recovery of DATA, closure and a live acknowledgement. |
| 540 | [`1a227cc9` → `366989ee`][diff540] | Replay both original streams through EOF, check the independent time bases and any control injections separately, and report a field miss without inferring a minimum power, cause or reception probability. |

[diff537]: https://github.com/mirage335-colossus/pumpModem/compare/58ab565a4c94098651a5df66864dcba5cda433a5...5d4f09ea67904d7e91b59024bbe23d72a8f84dce
[diff538]: https://github.com/mirage335-colossus/pumpModem/compare/5fdcc5c5d3a9acdab88fd88c8ae1777d29c2e5f7...5cdc1b0131fe9a05941859668af8bd07de05d7a2
[diff539]: https://github.com/mirage335-colossus/pumpModem/compare/33cf7bfed94db4b0400517c87b9deae8bc9b8246...179a41a3b1bc1e12e7f3415607503c4ff3600eb3
[diff540]: https://github.com/mirage335-colossus/pumpModem/compare/1a227cc9ae142bbd01e3efa00f91e625400e1595...366989eeee04febba10f6589fa7f789eb6e7200e
