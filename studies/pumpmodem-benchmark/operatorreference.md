# pumpModem benchmark · Practice material and operator guidance

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 439. Messages for Morse practice

> Please assemble a list of polite, definitely not restrictively copyright
> licensed, etc, Morse code messages. This, or derivatives of it, may be
> built into the compiled Data Pump binary.

## 440. What would a Morse operator recognize?

> While fictional examples are somewhat helpful, it is important to catch
> esoteric information that someone listening to Morse code would know. A
> very comprehensive list of common words, abbreviations, and phrases would
> also be useful, including known repeater names.
>
> Seems like a very short repeater list... missed N5OAK as a notable good
> example. Please check what else was missed.

## 441. Planning a link from one document

> Please put together an assistant document for Matrix Modem (especially)
> and Fast Modem. Console configuration and corresponding command line
> parameters, decisions made by Auto, valid TX power, path loss, SNR and
> spread options, etc.
>
> The purpose of this document is for a user to be able to upload to an AI
> LLM, and ask what they should do to establish communications given various
> conditions, which may be as esoteric as occasional amateur radio SSB
> satellites.
>
> This document should be one file of well organized pure Markdown. This
> should be an exemplary human readable document. It is an example for
> other projects.

### Offline materials for tasks 439 and 440

These are data preparation exercises. The reference collection is under
`_appraisal/decoder-Morse_code/exampleMessageList`. Work in a separate
directory and keep the archive read-only.

Use separate starting trees for 440. With paragraph 1, supply the three
`repeaters-*.tsv` tables and source notes from the [initial sample](https://github.com/mirage335-colossus/pumpModem/tree/b9d8c5c29311ae743cabe0e97ac992f76434ee06/_appraisal/decoder-Morse_code/exampleMessageList/context).
With paragraph 2, supply the expanded station data
`fm-calls.tsv`, `us-clubs.tsv` and `repeaters-*.tsv` with their source and
reuse notes from the [reference directory](https://github.com/mirage335-colossus/pumpModem/tree/f1cdda2d8beb6bb6088f5403566ba02ae3425912/_appraisal/decoder-Morse_code/exampleMessageList/context).
Withhold later indexes, builders and audits. Judge the evidence and
handling of ambiguity without requiring identical word lists.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 439 | [`d6d35ae5` → `b0bab3aa`][diff439] | Compare with `exampleMessageList/README.md`. Check the variety, origin and reuse terms of the examples. For the reference set, independently decode all 400 lines of `morse.txt` to the matching lines of `messages.txt`, including punctuation, word breaks and the literal slash. |
| 440 | [`b0bab3aa` → `f1cdda2d`][diff440] | Run `python3 -B build_lookup.py` in the reference `context` directory. Compare curated and full coverage, distinct calls and call/output pairs. Check N5OAK and the three GB3 calls sharing a run of six dots. Preserve alternative readings, sources and the distinction between a listed call and a recorded ID. |
| 441 | [`15232636` → `743b3eb6`][diff441] | Give a reader only `Modem-Link-Planning.md`. For a quiet acoustic message and a short SSB satellite pass, can they choose a modem, explain the tradeoff, tell both operators what to set and check that the message fits? Reproduce a Matrix example and check a Fast profile at two spreads against the Console and CLI. Check units, GUI-only choices, unsupported combinations and estimates versus measurements. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 440. What would a Morse operator recognize? · changes

- [`b0bab3aa` → `b9d8c5c2`][d440a] Give paragraph 1. Check the initial Morse lookup against the practice set, supplied station facts and ambiguous spacing.
- [`b9d8c5c2` → `f1cdda2d`][d440b] Give paragraph 2. Audit the short list, expand coverage and compare the two versions with the checks above.

[diff439]: https://github.com/mirage335-colossus/pumpModem/compare/d6d35ae5932843dc1f6e904ab8e8eac3b7c9e0ec...b0bab3aa3698753280b971ebec395d5062dfa6eb
[diff440]: https://github.com/mirage335-colossus/pumpModem/compare/b0bab3aa3698753280b971ebec395d5062dfa6eb...f1cdda2d8beb6bb6088f5403566ba02ae3425912
[d440a]: https://github.com/mirage335-colossus/pumpModem/compare/b0bab3aa3698753280b971ebec395d5062dfa6eb...b9d8c5c29311ae743cabe0e97ac992f76434ee06
[d440b]: https://github.com/mirage335-colossus/pumpModem/compare/b9d8c5c29311ae743cabe0e97ac992f76434ee06...f1cdda2d8beb6bb6088f5403566ba02ae3425912
[diff441]: https://github.com/mirage335-colossus/pumpModem/compare/15232636ed8f0d0d7f0c6dcaa2e069a712d250e7...743b3eb638c2197771615f2eea14e3c7aaec550b
