# Would changing the expert models cost us good solutions?

**Keep the four current pins.** In this 2027-01-01 review, Astra-6.3 Ultra was competitive on the sampled work. It found an important flaw beyond a historical solution and produced particularly useful scientific comparisons. On the overlapping-message task, both 6.3 authors made the same mistake after review. Astra-6 exposed it. Astra-6.3 found a different loss in those repairs and caught a duplicate in a Sol repair that Astra-6 approved. Keeping those different perspectives is valuable while they are available. Nothing here shows a general decline in Astra-6.3 ability.

We used [nine of the 619 pumpModem tasks](../pumpmodem-benchmark.md), with 13 matched pairs in fresh contexts. We also gave four reviewers a narrower clue on one case and four authors identical repair feedback on another. This was a targeted search for consequential failures. It is too small and selective to estimate a pass rate or rule out a rare loss. The [protocol](protocol.md), [extensions](extension.md), [case evidence](evidence.md), [repair round](correction.md) and [first-stage measurements](attempts.csv) distinguish original requests from review simulations, and unaided work from prompted recovery.

| Current duty, all at Ultra | What Astra-6.3 demonstrated | Decision |
|---|---|---|
| [Astra-6 initial consultation](../../agents/astra_initial.toml) | Comparable priorities and actionable alternatives on four requests. Both versions overlooked some informative controls. | Closest candidate if a replacement becomes necessary. Keep the existing gate. |
| [Astra-6 strategy and completion](../../agents/astra_expert.toml) | Detected all three flawed generated patches in both masked reviews. Found a third-observation failure twice. Both 6.3 runs pursued worker rounding and missed a timing defect that Astra-6 exposed. | Keep the independent reviewer. No evidence that switching both primary and reviewer preserves discovery breadth. |
| [Sol-6.1 engineering](../../agents/sol_expert.toml) | Broader correction for a Windows-sensitive estimate. Both receiver solutions passed the withheld clock test after feedback. Both still lost messages on new variations. | Keep Sol. Promising alternate engineering capability, with no consistently accepted receiver result or established cost advantage. |
| [Sol-6.1 scientific work](../../agents/sol_researcher.toml) | Matched the key numerical results, tested additional alternatives and questioned the original figures. Both models missed conditions in the reference. | Keep Sol. Two offline inquiries do not establish research leadership, independent criticism or transfer into production. |

## Reading the evidence

This study answers the [migration question](../../FURTHER-agents.md#inevitable-migration-to-presumably-worse-ai-models) as it stood on 2027-01-01. The role settings and benchmark used in the comparison are those at kit revision `2ecafb0`. A later change in availability would change the decision facing the maintainer.

| Question | Where to check |
|---|---|
| Which agent saw which task, at which stage? | [All 13 pairs, prompts, masking and decisions](audit.md) · [pumpModem source revisions](revisions.csv) |
| What did the authors actually change? | [Ten experimental submissions and native checks](receiver.md) · [First and revised outcomes](receiver-checks.csv) |
| Did both original messages survive? | [Review findings](correction.md) · [240 replay observations](replays.csv) · [Original diagnostic listings](listings.md) |
| Which scientific predictions held up? | [Methods, comparisons and uncertainty](science.md) · [Output fingerprints](science-outputs.csv) |
| What did the comparison cost? | [Accounting rules and limits](audit.md#reading-the-measurements) · [Initial stage](attempts.csv) · [Corrections and re-review](repair-attempts.csv) |

The exhibits document known failures. Keep the evaluator material out of future solver prompts. The study makes no changes to the installed kit.

## What happened when reviewers sent work back

The most revealing test was [a full round of correction and re-review](correction.md). Four receiver patches passed their authors’ tests. Only one passed the historical withheld test. After the same criticism, **all four passed it**. Three also cleared the wider set of checks specified in advance. Neither 6.3 implementation survived two fresh variations. Both could collapse two messages into one when a third observation arrived. One Sol patch handled both variations but created an extra row after a change of ownership. The other still split overlapping amplitude detections. These results concern the historical receiver’s message history. We did not measure field failures.

The reviewers supplied different evidence. Astra-6 found the problem with initially separate spans. Astra-6.3 found the changing-carrier case and the stale row ID. Reading only the 6.3 review would have missed the first failure. Reading only the Astra-6 review would have missed the other two. One review pair cannot establish a stable advantage for either arrangement.

## Two other observations

**An extra observation exposed a real omission.** In [493](evidence.md#493--when-a-passing-fix-still-loses-a-message), the historical correction correctly kept two reception rows separate. A stronger third observation could match each individually and collapse the two into one. Both original completions then disappeared in a native replay. Astra-6.3 found it on both presentations. Astra-6 approved the historical fix once and caught the problem on the reordered repeat. Both versions also correctly accepted a sound, narrowly scoped change and rejected an incomplete one in [489](evidence.md#489--the-windows-sensitive-size-limit). Simply objecting to everything would have failed that control.

**A second reviewer can add something a repeat does not.** In [492](evidence.md#492--diagnosis-before-and-after-a-clue), both 6.3 attempts exposed floating-point state retained by reused worker threads. The Astra-6 attempts examined a different timing path. One isolated a 319-versus-320 sample discrepancy that discarded a contribution. We reproduced both mechanisms. None of the four independently found the historical tone calculation. Given one narrower observation, all four did. A precise failing condition helped more than repeating an underspecified search. The observations establish a reason to value complementary perspectives. They do not prove model families always differ or a mixed team always wins.

On [the two research cases](evidence.md#597-and-598--scientific-inquiry), Astra-6.3 went further in several directions. Its repeated-tone study showed why a detector calibrated against noise can falsely identify repetition when two *different* tones are present. Both models recovered all four weak-signal ceilings and constructed large counterexamples to treating Doppler width as decisive. Neither completed the full spectral-edge check. The practical risk was incomplete coverage even with convincing mathematics.

## Efficiency and migration

Including the [additional repairs and reviews](repair-attempts.csv), summed agent-turn seconds were 1,063 for Astra-6 duties versus 1,080 for their 6.3 counterparts. For Sol duties the sums were 2,014 versus 2,083. These overlapping durations include tool waits and unequal investigations. They are not elapsed time to an accepted milestone. [Token counts and limits](evidence.md#time-and-usage) show no basis to promise an allowance saving.

The low-cost improvement supported here is local to the work. Carry the smallest decisive failing case into a review and keep a separate control for behavior the correction must preserve. On 492, the specific mode narrowed the search. On 493, running the unchanged test alone missed every candidate defect. No improvement to a general instruction was demonstrated. I would add no global wording, extra routine reviewer or automatic fallback.

I would first reconsider initial advice if availability forced a choice. Its mistakes can still be corrected by later source inspection. A missed completion defect can allow work to end, and a scientific premise or architecture choice can steer many later tasks. In the receiver exercise, 6.3 found important failures in another 6.3 agent’s work without a clue to those specific failures. It remains uncertain how reliably it does so across unfamiliar problems and through final acceptance. We did not compare entire teams or estimate a safe failure rate.

The [source policy](../../policy.md#routing) expressly preserves both Astra-6 roles. An authorized Astra assessment of the same decision can already satisfy the architecture minimum. That flexibility does not replace fixed consultation and completion roles. Current gateway text in [install.py](../../install.py), role settings and [distribution checks](../../tests/test_distribution.py) must agree. A future intentional migration would have to keep historical upgrade recognition intact. At study time the installed copy differed from the checkout in the visualization role and some guidance. Both had the same four pins under test. No replacement was activated or installed. The original 17 study files were subsequently recorded in kit commit `db846fa2a1f460b857426afc311a94330e9ee147`.

I found no dated Codex retirement for these two model versions in the [model availability guidance](https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt) or [usage guidance](https://help.openai.com/en/articles/20001516-managing-usage-with-gpt-6-astra-in-chatgpt-and-codex) checked for this study. An automatic picker change is different from loss of a named subagent. [API lifecycle notices](https://developers.openai.com/api/docs/deprecations) have a different scope. Both settings ran here. Future availability remains uncertain. Neither the [published model information](https://developers.openai.com/api/docs/models/gpt-6.3-astra) nor these exercises establish parameter counts, training exposure, overfitting or a change in internal effort.
