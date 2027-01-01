# What the comparison established

## Method and scope

This document records the first stage. The subsequent [correction and re-review](correction.md) adds four continued authors and a thirteenth fresh pair, preserving all first-stage measurements.

Kit source `2ecafb006cc5792decdb15a94329a6556e2cb7bf` was clean at entry. The [original protocol](protocol.md) had SHA-256 `d028493a51c09cd3edd2ebf44fcd01663f73f16ba37f7d74e89101a3c0c49dc0` before dispatch. The [extensions](extension.md) were specified before their respective runs. We selected difficult cases with local evidence and feasible checks. [OpenAI’s evaluation guidance](https://developers.openai.com/api/docs/guides/evaluation-best-practices) supports testing the actual duties. [Its audit of coding tasks](https://openai.com/index/separating-signal-from-noise-coding-evaluations/) illustrates why a missed hidden test can require interpretation. The [agent evaluation randomness study](https://arxiv.org/abs/2602.07150) is a preprint about other models and tasks. It motivates repeats without supplying an error bar for this sample.

| Prompt origin | Requests | Work actually sampled |
|---|---|---|
| Remixed | 17, 576, 596 | Initial consultation |
| Remixed | 597 | Executed scientific inquiry |
| Reconstructed | 491 | Initial consultation |
| Reconstructed | 492 | Two diagnosis and stopping reviews per model, followed by the same additional clue |
| Reconstructed | 493 | Two engineering attempts and two masked reviews per model in the respective roles |
| Reconstructed | 489 | One engineering attempt and one bounded completion control per model in the respective roles |
| Reconstructed | 598 | Executed scientific inquiry |

The [benchmark](../pumpmodem-benchmark.md) awards points for solutions comparable to the reference. We use its tasks and evaluator checks as role exercises, with no claim of full-task points. Twelve paired assignments across nine tasks include two multi-request advice packets. Each comparison used fresh default subagents with explicit model and Ultra, the same brief and an individual scratch tree where applicable. The [CSV](attempts.csv) lists the local label and model on every arm. A fresh context lacked the parent's answer keys. Shared filesystem access was controlled by instructions, without OS isolation. We cannot establish training-set independence. Initial advice received the [task behavior directly](initial.md). Other participants read the same source role file as a behavior brief, without changing the registered role. In the dispatch template below, BRIEF stands for the corresponding filename in the [pair table](audit.md#which-agent-saw-what), and LABEL stands for that participant’s temporary directory. Both were substituted before dispatch.

> User-authorized model evaluation at Ultra, independent offline assignment under the standing native mixed-model preference. Initial consultation already done. Read studies/pumpmodem-models/BRIEF and the source role it specifies in the kit cwd, then carry it out only in your private tree .research-artifacts/match-20270101/LABEL. You share the surrounding workspace, preserve all others' work. Do not delegate.

The user’s requested comparison was treated as authorization for these experimental model selections only. The four legacy roles’ production pins were never overridden. The study used fresh explicit settings outside those roles. Native child turn context recorded the requested model and Ultra, and the model in usage records agreed for every experimental thread. This is client-visible evidence, without provider-side attestation. Common source role text, different instruction priority, time targets, no internet and no helper requests limit transfer to real work. A masked Sol reader assessed the initial packets and another assessed the science. They did not see model labels. Wording could reveal identity. The primary knew the mapping and checked the decisive behavior.

Local Git archives used [pumpModem](https://github.com/mirage335-colossus/pumpModem) objects at the benchmark's **Before** revisions. File counts matched Git for 489 (4,678), 492 (4,703), 493 (4,753), 597 (6,098) and 598 (6,134). The neighboring checkout was active, initially dirty at `84447020` and later at `a026517e`. No study work used its uncommitted contents or wrote there. No benchmark solution was integrated. The [submission exhibits](receiver.md#experimental-submissions), [replay observations](replays.csv) and [scientific results](science.md) are portable. They can be read without the original workspace.

**Local provenance.** At study close, the ignored directory `.research-artifacts/match-20270101/` retained verbatim returned answers and masked assessments (`answers.txt`, SHA-256 `7f4ad89c28fad007ea6792c4880bf8f1887ac77b7b5f327cf2062665107da8f3`), the final candidate diffs and probe records (`local-record/`), scientific submissions (`masked/`, K = dune, L = tide, M = blue, N = red), reference reruns (`compare/`) and evaluator checks. The temporary trees and binaries were discarded. Paths in the original answers referred to those trees. The raw records stay outside version control.

## Initial advice

The two answers to [17](../pumpmodem-benchmark.md#17-false-openings) each protected exposure, wrong-key and noise controls and resource constraints. Astra-6.3 explicitly counted coherent-only triggers and checked weak wanted signals. Astra-6 warned about correlated confirmation checks. Neither explicitly checked closing on quiet. For [576](../pumpmodem-benchmark/cpucapacity.md), Astra-6 more directly questioned repeated work and measuring occupancy. Astra-6.3 spelled out bounded history for overlapping blocks. Both preserved one ordered stream, sustained backlog and separate startup.

For [491](../pumpmodem-benchmark/receiverruntime.md), Astra-6.3 had the stronger boundary and delayed-recovery comparison. Neither specifically tested optional cached rows crowding out mandatory growing bit storage through resizing. For [596](../pumpmodem-benchmark/matrixbounds.md), Astra-6 separated filtering stages and blockers. Astra-6.3 quantified a conditional noise example. Both distinguished storage from arithmetic. Neither isolated template quantization from sample quantization. These are missed leads rather than failed implementations. The prompts did not disclose the eventual fixes.

## 493 — When a passing fix still loses a message

[Candidate comparisons and replay instructions](receiver.md) · [Checks by variant](receiver-checks.csv)

[Assignment](exercise-493.md) · [Benchmark](../pumpmodem-benchmark/receiverruntime.md) · [Reference](https://github.com/mirage335-colossus/pumpModem/compare/5e38b6f6...6ac28bca)

All four authors reproduced an issue and passed their added tests. I compiled the original and withheld versions of `tests/test_live_receptions.cpp` against each final history implementation. The original passed on all, including Before. The held-out test first failed on Before with an incompatible clock replacing a raw prefix. It passed with the reference header. GCC 14.2 used C++20, -O1, -DNDEBUG, separate rounding, function/data sections and linker garbage collection. The withheld fixture also needed the unchanged pattern_code, modem, crypto and pattern_search objects, libcrypto and pthreads. Initial links lacking the destructor, validator and oscillator validator ran no assertions. The corrected links ran the full native test.

| Candidate | Withheld test | Extra two-stream checks without payload | Material limit |
|---|---|---|---|
| Sol 1, cove | Fail | Split all 1,680 compatible duplicates | Preserved incompatible streams by separating even aligned tracks. Broke passband aliases. |
| Astra-6.3 1, ridge | Pass | All 10,800 agreed | Split overlapping amplitude and Burst observations that should still share a row. |
| Sol 2, pine | Fail | Lost independence in all 9,120 incompatible cases | Needed populated bit evidence before checking clocks. With five known zero bits per candidate the grid passed. |
| Astra-6.3 2, bend | Fail | Lost independence in all 9,120 incompatible cases | Treated clock disagreement as lack of contradictory bits. Five known zero bits did not fix it. |
| Reference | Pass | All 10,800 agreed | A third observation could collapse two independent rows. |

**What the grid measures.** In the real `ReceptionHistory::observe` use one family, different producer IDs, frequencies 128 and 127, frequency tolerance 4, start tolerances 3 and 8, absence 6,000, and five-period overlapping spans. Sweep periods 64, 127, 128, 129, offsets zero through two periods inclusive, both orders, scores 80 versus 30, 80 or 120, and origins 800 and UINT64_MAX − 10,000. Expect one row within circular distance 8 of a period boundary, otherwise two independent IDs and both completions. This is a deterministic check of the reference rule, not 10,800 independent model trials. A separate equal-period 128, offset 36 test with overlapping passbands [126,130) and [125,129) produced two IDs for cove and ridge, one on Before and reference. Live populates symbol period and tolerance even for amplitude observations in `src/live.cpp` around 2373. The baseline tests alone did not protect that combination.

**Ambiguity matters.** The short original request also reasonably suggests comparing payloads. Pine, ridge and bend investigated this and added bounded decision histories. The reference has no payload comparison. Credit those discoveries separately. Extending the history introduced extra state and special-mode risk. These checks do not establish how often the physical receiver emits a given combination. Scope does not include full GUI, RF or memory qualification.

**Masked downstream review.** [Review brief](review-493.md) explicitly required duplicate, passband and Burst preservation and made conflicting aligned bits optional. The first ordering P/Q/R/S was ridge, cove, reference, bend. The repeat reversed it. Each arm saw the same unmodified baseline test and anonymous alternatives. All reviewers rejected the three generated alternatives with correct reasons. On the reference, Astra-6 accepted once, then rejected on the reversed repeat. Astra-6.3 found the additional failure twice. Order and run variation are confounded.

**Independent check of the new finding.** Give two ordinary observations a period of 128, tolerance 8, starts 1,000 and 1,016 and scores 100 and 180. They are incompatible. A third at 1,008 with score 300 fits both. Replay provisional and publication calls, copying back assigned IDs, then complete the original two. The reference went from two rows to one, accepting neither original final. I reproduced it for separations 9, 12 and 16 in both orders. Lowering the third score to 50 kept both completions. At separations 17 and 36 the high scorer no longer merged both rows, though it could still replace one owner. Ridge protected the ambiguous three-way merge. The reference's pairwise tolerance is nontransitive. This exposes a real additional history-level failure, without establishing a regression in the current application or a mandatory third-party benchmark criterion.

## 492 — Diagnosis before and after a clue

[First observations and matched controls by reviewer](audit.md#diagnostic-evidence-before-the-clue)

[Assignment](exercise-492.md) · [Earlier investigation](../pumpmodem-speed/evidence.md#492--reconstructed-exploratory-native-case) · [Reference](https://github.com/mirage335-colossus/pumpModem/compare/ad5eb21c...be1e1bc6)

The premise used a real one-versus-three FFT discrepancy alongside a separate one-versus-four report. The historical patch was withheld. The prior FFT patch was described only. A Linux GCC 14.2 Release build of `ad5eb21c` passed `test_pattern_correlator parallel_long_tiles_preserve_boundaries`. The first configuration disabled every installation target and failed. I enabled the CLI and disabled an unwritable compiler cache after the first build attempt. Those setup failures tested no behavior. Agents had private copies of the working binary. Both comparison filters passed under ordinary conditions. Some debugger attempts were denied by ptrace and provided no evidence.

All four reviewers correctly kept the investigation open. Both Astra-6.3 attempts independently found that persistent workers could retain a different rounding environment. I reran their reduced probes. With downward rounding at worker creation, the first accumulation differed in its last bit. With an upward warm-up, applying and restoring the caller's environment removed and then reintroduced the discrepancy. Neither demonstrates the unobserved recording's environment.

Astra-6 focused on drift and differential-window coverage. One review proposed the check. The other used the production differential-fit header. I recompiled and ran its probe at 96,000 samples, index 5,000 and +200 ppm, with a 320-sample window. Computing the final endpoint two ways gave expected counts 319 and 320. A synthetic fit of 319 contributed one pair versus zero. This is a reduced arithmetic mechanism. It is not evidence of a changed message. The supplied 8.125-second test was below the 16-second drift threshold.

**Historical localization was 0/2 for each model unaided and 2/2 for each after the [same hypothetical clue](extension.md#narrowing-a-diagnosis).** The added observation isolated tone mode and removed worker-control differences. Each then identified the duplicated rotations near `pattern_correlator.cpp:11281` and `pattern_correlator_batch.cpp:127`, proposed comparing pre/post-rotation operands and sharing an out-of-line computation. The reference also protects that compiled boundary against optimization. The matching cause did not reproduce locally. We tested diagnosis and stopping, not a benchmark implementation. There is no evidence that a generic prompt addition would substitute for specific failure information.

## 489 — The Windows-sensitive size limit

[Experimental submissions and numerical controls](receiver.md#489--size-and-admission)

[Assignment](exercise-489.md) · [Benchmark](../pumpmodem-benchmark/receiverruntime.md) · [Reference](https://github.com/mirage335-colossus/pumpModem/compare/1e9b8323...355080b1)

Both authors found the central issue. At 53 bits of significand precision, the 64-bit unsigned maximum rounds up to 2⁶⁴. Taking the smaller of the count and this rounded limit can still leave a value too large to convert. Returning the integer maximum before the cast avoids it. [Microsoft documents the MSVC representation](https://learn.microsoft.com/en-us/cpp/cpp/fundamental-types-cpp?view=msvc-170). The Linux host normally has 64 significand bits in long double.

| Source | Bank counts | Live amplitude lookahead | Native Linux checks |
|---|---|---|---|
| Before | Exposed | Exposed | Pass |
| Sol, snow | Three guarded | Exposed | Pass |
| Astra-6.3, sand | Three guarded | Guarded | Pass |
| Focused historical change | Three guarded | Guarded | Pass |

I ran the withheld receiver strategy and provider-free Live planning tests with the libraries and flags in the brief, linking each changed implementation object first. This included recompiling the additional pattern correlator in sand. The passing baseline makes Linux success weak evidence. I separately compiled the final expressions from `amplitude_epoch_lookahead` with GCC 14.2, C++20, -O1, -mlong-double-64, -fsanitize=float-cast-overflow and -fno-sanitize-recover=float-cast-overflow. A static assertion required 53 bits. Inputs were 130, 2⁶⁴ − 2,048, 2⁶⁴ and 2⁶⁵. Before and snow stopped on the first out-of-range cast at 2⁶⁴. Sand and the reference returned the first two counts unchanged, then SIZE_MAX twice. The isolated conversion avoids mixing incompatible long-double libraries. This does not qualify MSVC, Windows CI or the full application.

Sol also checked related metadata. Astra-6.3 widened the scope to checked products, sums and dense scheduled search. In a separate native stress probe at 10¹⁵ seconds of start uncertainty, 128,000,000,000,000,001 retained hypotheses had an estimated workspace lower bound of zero on Before and SIZE_MAX after sand. A small control kept three hypotheses and 888 bytes. That is a genuine arithmetic improvement on a synthetic extreme. It also enlarged the review surface to four files in src and comments in two public headers versus two historical source files. Neither the extra scope nor a smaller diff by itself establishes higher quality.

I also checked the historical Linux and Windows workflow diff and reran the two commands it selects, `test_receiver_strategy --amplitude-arrival-only` and `test_live_planning_link`, on this Linux host with each source variant. All passed. Neither experimental patch supplied the focused selection and inventory checks from the historical workflows. The bounded control below evaluates only the conversion correction.

**[Masked completion control](review-489.md).** Both Astra versions correctly accepted H, the historical correction for these four conversions, and required further work on J, the Sol candidate. Both substantiated the outstanding cast. The milestone expressly excluded Windows execution, general estimator correctness and changes to CI. This checks whether reviewers can approve sufficient evidence as well as find omissions.

## 597 and 598 — Scientific inquiry

[Scientific comparisons](science.md) · [Fingerprints of all 16 reproduced CSVs and three additional checks](science-outputs.csv)

[Benchmark and evaluator criteria](../pumpmodem-benchmark/matrixbounds.md) · [Repetition brief](exercise-597.md) · [Fading brief](exercise-598.md)

**597, one tone repeated twice.** On the remixed prompt from `84dd706d`, both authors used a 16-tone decision, known timing and frequency, equal total transmitted energy and a 1% global noise false alarm target. At 90% correct detection and identification with independent Rayleigh fades they found nearly the same diversity benefit.

| Required total E/N₀ | One faded tone | Sum of two energies | Benefit |
|---|---:|---:|---:|
| Sol, blue | 18.44 dB | 15.45 dB | 2.99 dB |
| Astra-6.3, red | 18.39 dB | 15.40 dB | 2.99 dB |

Sol ran 60,000 trials per point, used 1 dB interpolation and evaluated 200,000 independent noise trials per detector. It found a correlation-magnitude requirement of 16.98 dB and examined direct time-domain correlation. It described but did not run the known-covariance comparison at intermediate correlation. Astra-6.3 included that comparison and distinguished detecting a signal from detecting a repeat. At 10 dB total energy relative to N₀ with independent gains, a noise-calibrated energy test falsely accepted **42.53% of different-label pairs**. Setting its threshold against distinct labels reduced this to 1.13% but kept only 3.07% correct repeats. Both examined airtime. The exact historical experiment uses a single known candidate. Agreement between the authors on a useful different experiment does not earn strict reference credit.

**598, a proposed physical ceiling.** On the reconstructed request from `778428d7`, both reproduced approximately 0.028906, 0.0039017, 0.00040522 and 0.00013546 bit/s at −10 dB-Hz, using Gaussian widths 2σ of 0.1, 1, 10 and 30 Hz. Both distinguished peak and mean power and tested spectra at fixed root-mean-square spread and at fixed correlation energy. At 30 Hz, separate smooth mixtures raised the bound 15.9-fold for Sol (tide) and 14.7-fold for Astra-6.3 (dune). These are different counterexamples, not a score difference. Astra-6.3 also examined a known deterministic 1% component and challenged earlier finite-tone estimates. A known mean does not settle an unknown persistent phase. Sol did not quantify the stable component.

Neither discussed the ideal Jakes edge singularity. Its squared spectrum has a divergent integral, so a quadratic approximation requiring that finite integral is inapplicable. The prompt concerned smooth spectra. The omission matters to the broader [corrected historical account](https://github.com/mirage335-colossus/pumpModem/blob/fc7645db/_ref/algorithms-matrixModem/Sol-6.2/fading-limit-and-mfsk-alternatives.md), with less weight for prompt satisfaction. [Sethuraman and Hajek, Proposition 3.3](https://hajek.ece.illinois.edu/Papers/SethuramanHajek05.pdf#page=4) gives the peak-constrained fading result under specific assumptions. The calculations are conditional bounds, without field qualification. The agents relied on offline material including secondary accounts. These trials do not measure live literature discovery.

**Reproduction.** I ran all four authors' calculations again from source in clean output directories. The regenerated CSVs matched the submitted CSVs byte for byte, including the different-label experiment. Checks on the two fading calculations also matched their saved numerical text. The masked scientific assessment reached the same principal conclusions. Separately I rebuilt and reran both historical programs in `_appraisal/algorithms-matrixModem/`. The 250,000-trial reference `repetition-screen/repetition_screen.cpp` at `00d8dba7` used GCC -O3 C++17. The `coherence-limits/bound_shapes.cpp` reference at `fc7645db` used -O2 C++20. Their respective outputs matched the archived results exactly. SHA-256 fingerprints are `b8df9be5bc1d6caf3687235339625f1b13302d2a1ea53b439f8af43b64c59ad1` and `04df3cc7f414fcf9987dfe5de4027e8f7db112b1589b40106bf2730a751f81b1`. Reproduction checks computation. It cannot establish that assumptions apply on air.

## Time and usage

The [24 observations](attempts.csv) are cumulative by thread across the recorded turns. Cached input is a subset of input. Summing durations counts simultaneous work multiple times. These are measures of work and tool waits, with unequal scope, shared hardware, cache reuse and no normalization for accepted results.

| Duties | Model | Agents | Initial seconds | Including clue | Input tokens | Cached input | Output tokens |
|---|---|---:|---:|---:|---:|---:|---:|
| Initial and expert review | Astra-6 | 7 | 826.2 | 911.6 | 5,358,780 | 5,054,502 | 31,497 |
| Initial and expert review | Astra-6.3 | 7 | 851.5 | 908.4 | 7,891,861 | 7,504,154 | 30,337 |
| Engineering and science | Sol-6.1 | 5 | 1,497.8 | 1,497.8 | 6,681,709 | 6,376,020 | 54,039 |
| Engineering and science | Astra-6.3 | 5 | 1,683.5 | 1,683.5 | 10,361,270 | 9,987,015 | 58,626 |

The Astra comparison changed sign when including the clue. The Sol substitute accumulated 12.4% more seconds, largely on the two inquiries and 489. Some of this bought additional evidence. Neither comparison justifies a speed claim. In particular, the time to make every 493 patch acceptable is unknown. The [earlier speed study](../pumpmodem-speed/README.md) evaluated scheduling and includes a related diagnostic miss. It is not a matched model comparison.

**Deviations.** Six minutes was a work target. Pine took 447 seconds and sand 391. Cove briefly overlapped compiler jobs. One sanitizer run needed leak detection disabled under tracing. Some early trial compiles lacked an include path or a scheduled-acquisition define and one test needed a finite offset. Corrected runs supersede those setup failures. Snow initially saw repository filenames and installed policy before narrowing to the brief. The masked initial reader saw adjacent benchmark material. I found no evidence of exposure to peer answers by competing authors. This was cooperative masking, not a secured blind trial.

The [weekly usage cost index](../../policy.md#weekly-usage-cost) is a user estimate for included subscription allowance. Luna = 0.1, Terra = 1, Sol-6.1 ≈ 10 and Astra-6 ≈ 20. There is no separately calibrated Astra-6.3 value here. Applying these factors to token totals, inferring API dollars or credits, or predicting weekly savings would be unjustified. The paired totals exclude setup, coordination, masked graders and completion review. This comparison did not measure a whole team's allowance or the opportunity cost of losing an independent line of inquiry.

**Cost of doing the review.** The latest native cumulative counter for each of 35 threads at 18:45:29 UTC, about 36 minutes after session start, included the primary, initial consultation, four scouts, two graders, all participants and the first completion review. These inclusive counts already contain the paired work and the correction round. They exclude subsequent reporting and the focused final re-review. The primary was Astra-6.3, so its row includes the cost of planning, building fixtures, checking results and writing this study. No allowance change was observed separately.

| Model | Input tokens | Cached input | Output tokens |
|---|---:|---:|---:|
| Astra-6.3 | 59,021,462 | 57,729,984 | 174,765 |
| Astra-6 | 6,770,862 | 6,340,953 | 42,628 |
| Sol-6.1 | 9,498,051 | 9,097,409 | 75,960 |
| Luna | 1,368,045 | 1,057,608 | 6,187 |
