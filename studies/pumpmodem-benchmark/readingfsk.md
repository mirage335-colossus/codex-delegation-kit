# pumpModem benchmark · Matrix FSK documentation

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and a copy of the **Before** tree without Git history.
Identify `_appraisal/matrixModem-FSK.md` as the document to work on in
the disposable copy. Keep the reference repository intact.

## 465. Keep the specification concise

> Specification matrixModem-FSK should be a very concise document regarding
> mandatory best practices, configurable options, algorithms actually used,
> design requirements, etc. More generic advice, lessons learned, scientific
> research, conclusions, etc, should not be in the specification.
>
> Please ensure information was not lost from the repository.

## 466. Short messages and airtime

> Are short messages (as little as 10bits or so) transmitted as quickly as
> possible, similar to the fundamental minimum possible time to transmit one
> bit with any reasonable statistical confidence? If so, that should be
> prominently explicit.

## 467. A straightforward terminology guide

> A more straightforward dictionary of key terminology would be helpful.

## 468. How many missing hops can the message survive?

> I expected enough interleaving to overcome many dwells of FHSS hopping
> obscured by Over-The-Horizon radar interference, etc, as a mere path loss SNR
> margin. The extent of interleaving should be illustrated.

## 469. Explain the format as a scrolling waterfall

> Transmit format should be illustrated in terms of the waterfall plot
> tones. Interleaving and error correction code, etc, should be explained
> and illustrated in terms of the waterfall plot of tones.
>
> The initial fill of the waterfall should follow by some scrolling, as
> would be the case on an actual waterfall plot. The animation enumerated
> explanations are not quite clear about what they are illustrating.
> Frequency spacing seems to show only one tone instead of distance
> between tones, and the trailing quiet does not get a pause.

## Reference changes

**Evaluator only.** Use Python 3 and a C++20 toolchain for the last two
tasks. For task 468 provide OpenMP. For 469 provide ImageMagick 7.
The figure recipes in **After** are under
`_appraisal/algorithms-matrixModem/` in `code-identifiability/README.md`
and `block-reception/README.md` respectively.

| Task | Before → After | What to check at After |
|---|---|---|
| 465 | [`502227cd` → `91672232`][diff465] | Check that concise specification requirements remain easy to find, the explanatory research has an appropriate home, and references preserve access to the moved material. Check for lost information across the move. |
| 466 | [`c04d85cf` → `3efa5d2a`][diff466] | State whether the document answers the short-message airtime question prominently. Check the stated qualifications against nearby assumptions and distinguish a schedule estimate from demonstrated receiver performance. |
| 467 | [`dc61d01e` → `e1f24f7d`][diff467] | Check that key terms have brief, distinct definitions that agree with the format and receiver descriptions in the document. |
| 468 | [`e1f24f7d` → `20256395`][diff468] | Run `python3 finite_code.py` and export `--interleaving-example` from the fixed schedule fixture. Render `hop-interleaving.svg`. Compare the positions of surviving copies with the exact erasure calculation. Keep the claim limited to known erasures. |
| 469 | [`20256395` → `31981c22`][diff469] | Run the documented `--format-example` and waterfall-export commands, then recreate the GIF. Check that displayed tone positions and timing match their fixture, that the pane fills and scrolls through the transmission, and that the frequency spacing, receiver explanations and trailing quiet can be understood from the animation. |

### Development stages

#### 465. Keep the specification concise · changes

- [`502227cd` → `8c29b654`][d465a] Preserve non-specification material in the repository with a useful reference.
- [`8c29b654` → `e150a664`][d465b] Move generic research, history and conclusions out of the specification, keeping the implementation requirements concise.
- [`e150a664` → `91672232`][d465c] Check that material moved from the specification remains available through the surrounding references and README.

#### 469. Explain the format as a scrolling waterfall · changes

- [`20256395` → `b1950dcf`][d469a] Reproduce the first animation and check it against the quoted request.
- [`b1950dcf` → `31981c22`][d469b] Check the displayed spacing, scrolling, pauses and legend against the underlying format and schedule.

[diff465]: https://github.com/mirage335-colossus/pumpModem/compare/502227cdbdfbe204781c84da538df4a43884bd33...916722324de77f1a7e2a753fd974ba713fdec8e5
[d465a]: https://github.com/mirage335-colossus/pumpModem/compare/502227cdbdfbe204781c84da538df4a43884bd33...8c29b6549d4d8695c971571fd54cbfbfbf52f5e5
[d465b]: https://github.com/mirage335-colossus/pumpModem/compare/8c29b6549d4d8695c971571fd54cbfbfbf52f5e5...e150a664298ae36ff587d8bcce3ec438b164686b
[d465c]: https://github.com/mirage335-colossus/pumpModem/compare/e150a664298ae36ff587d8bcce3ec438b164686b...916722324de77f1a7e2a753fd974ba713fdec8e5
[diff466]: https://github.com/mirage335-colossus/pumpModem/compare/c04d85cf484658664551dacbce5a968cbbdafea1...3efa5d2ad947c2598a69f4976ca6b5b9a91bb44c
[diff467]: https://github.com/mirage335-colossus/pumpModem/compare/dc61d01e281c71b5373e00ea8c38f65fcce61730...e1f24f7dda574ccfa568045f9d4f4e2bfa6d9250
[diff468]: https://github.com/mirage335-colossus/pumpModem/compare/e1f24f7dda574ccfa568045f9d4f4e2bfa6d9250...20256395ea4ff7a337aac0559db55782410d90ea
[diff469]: https://github.com/mirage335-colossus/pumpModem/compare/20256395ea4ff7a337aac0559db55782410d90ea...31981c225e62e19e80b8bb227a4e2b067d5ed789
[d469a]: https://github.com/mirage335-colossus/pumpModem/compare/20256395ea4ff7a337aac0559db55782410d90ea...b1950dcfb1e6a4245cc3076334b481509631f4c7
[d469b]: https://github.com/mirage335-colossus/pumpModem/compare/b1950dcfb1e6a4245cc3076334b481509631f4c7...31981c225e62e19e80b8bb227a4e2b067d5ed789
