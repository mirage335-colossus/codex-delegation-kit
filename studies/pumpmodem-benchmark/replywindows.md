# pumpModem benchmark · SONATE-2 reception

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
These prompts are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 416. One page over two passes

> Regarding the December 29 SONATE-2 recording... We already have some good
> positions saved from the earlier pass. Are these enough with the new
> replies to actually recover the message? Please make this repeatable from
> the recording.

## 417. Losing part of a reply

> Virtual transceivers, Satellite Tunnel, SONATE-2, 1×. There was an
> interruption part way through receiving a reply, with nearly a second of
> audio in the queue. The stream break count didn’t change. Please
> investigate and improve. The radio still needs to follow the satellite.

## 418. Strong votes, missing positions

> Two SONATE-2 positions with apparently very good votes were both lost. How
> many usable positions had actually been received? Please improve the
> Virtual transceiver report so this can be determined even if the report is
> saved part way through the pass. It should also be possible to tell what
> happened to the audio.

### Recording and transmitter details for task 416

Supply only `rx.f32`, the first five columns of `rx.tsv` and `prior.csv`
from the [station archive](https://github.com/mirage335-colossus/pumpModem/tree/1ff898a2e9c49946785cebd3ff53a09040354ca7/_ref/satellites/SONATE-2/20261229-2255).
Give the agent this recording information and the transmitter definitions
from [lines 1–31](https://github.com/mirage335-colossus/pumpModem/blob/1ff898a2e9c49946785cebd3ff53a09040354ca7/tests/tunnel_scheduled96.hpp#L1-L31)
and [lines 55–73](https://github.com/mirage335-colossus/pumpModem/blob/1ff898a2e9c49946785cebd3ff53a09040354ca7/tests/tunnel_scheduled96.hpp#L55-L73)
as plain excerpts. Keep the links and the rest of the header with the evaluator.

The recording is mono 48 kHz little-endian float audio. Offsets count samples.
There are 96 opportunities four seconds apart, starting at Unix time
1798584738. The earlier file contains source positions and byte values on
channel 0. The new transmission sends repair bytes in order, one per
opportunity. Preserve gaps and use capture times. No station labels or
transmitted payload are supplied.

### Paced GUI check for task 417

On Linux in the test build directory, run
`DATAPUMP_TEST_GUI_TUNNEL_1X=1 ctest -V -R '^virtual_tunnel_gui$'`.
Check the exact guest page and completed host playback on the dated
simulated pass. It cannot establish the cause of a prior field loss.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 416 | [`a9eca01d` → `1ff898a2`][diff416] | Run `ctest -R '^tunnel_sonate_recording$'`. The later recording alone should be incomplete. With the 25 saved positions, check 31 new strong decisions, first verification at opportunity 81, the same unsigned read-only page on replay and rejection on a different channel. Withhold reference decisions until scoring. |
| 417 | [`3c110e6d` → `72cd7979`][diff417] | Run `test_virtual_audio` and `test_tunnel_sonate_live`. Compare a 245 Hz change during a reply, a queued background window crossing the next key, a change after consumption and an urgent 520 Hz correction. The constant-sample test proves continuity to a decision. For actual page delivery use the simulated 1× check below. |
| 418 | [`3c110e6d` → `72cd7979`][diff417] | Run `test_virtual_operating`, `test_virtual_speaker` and `test_tunnel_sonate_live`. Compare paired decisions just below and at 1.20, even when rounded alike. Count distinct positions by profile. Separate capture gaps, speaker drops and underruns. Withhold right and wrong counts until a page verifies. |

[diff416]: https://github.com/mirage335-colossus/pumpModem/compare/a9eca01d59bd99f498d3c34f93833c5c9c6d2ef7...1ff898a2e9c49946785cebd3ff53a09040354ca7
[diff417]: https://github.com/mirage335-colossus/pumpModem/compare/3c110e6dd96db4cedd0d0308411a3a10f552463f...72cd797928b8f2d87837dbe881baa528e02449ef
