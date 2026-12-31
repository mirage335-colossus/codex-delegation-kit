# pumpModem benchmark · Morse practice and Robust Modem operation

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 369. What does the practice receiver hear?

> Morse practice should use, for its waterfall, the audio cable simulation,
> for better realism, with a good situation for practice.
>
> The practice should also show a real-time dot, dash, spaces, translation
> of the entered text. If nothing else, at least clicking the practice
> waterfall should re-enable the arrow keys, etc.

## 370. Changing conditions between Morse tests

> Regarding the Legacy Modem Morse test suites...
>
> Doppler / delay dropdown should include all the spread declarations, etc,
> available to Fast Modem.
>
> As usual, running a test suite, or running all test suites, should clear
> the log. These are separate test events, which may have been done under
> separate conditions such as loopback cable instead of speakers and
> microphone loopback, and so must not be confusingly mixed up.

## 371. Turning on frequency hopping

> Regarding triple Robust Modem...
>
> Enabling FHSS shows the error message 'triad v3 FHSS has no protected
> dwell cells'. Please improve.

## 372. A hidden target and a long wait

> Some of the Robust Modem GUI widgets are unnecessarily long, obscuring
> useful information. Target SNR does not show the budget target due to
> ridiculously long error correction dropdown.
>
> Scheduled for UTC second ########## is not as informative as the number of
> seconds the transmission will be delayed.

## 373. Which examples are still useful?

> Regarding the Robust Modem Link planner...
>
> The old examples are more than probably not relevant and should be
> removed. Spread-Spectrum DSSS FHSS Example, Weak-Signal Example, Sub-9kHz
> Example, Earth-Moon-Earth Example.
>
> Please keep the usual expected path loss, etc, for the remaining use cases
> under the hideable 'Model limits and references'.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 369 | [`ada030f5` → `38dfffde`][diff369] | Run `test_gui_legacy`, `test_gui_legacy_live --practice` and `test_legacy_morse_channels`. Edit “A B”, try “A#”, then play “CQ TEST”. Compare the immediate translation with the later independent audio decode. Try muted sidetone, different block sizes and a click back on the waterfall. Check the radio draft stays untouched. |
| 370 | [`137aebcb` → `fd5775f8`][diff370] | Run `test_gui_legacy_morse_sim` and `test_legacy_morse_channels`. Compare the choices with the Fast acoustic list. Run all speeds over the simulated cable, start again, then try just 60 WPM at 130 dB loss with noise off. Verify each log identifies its own channel and the last reports failure. |
| 371 | [`4468e6c6` → `c8aefcb7`][diff371] | Run `test_gui_native` and `test_triad_shaping`. Enable the simulated FCC profile at the default rate, then at 36 Hz without spreading. Verify the active settings after refusal, the advice shown and recovery on changing to 372 Hz. Check that admitted transmissions respect the quiet edges. |
| 372 | [`8b903407` → `a5bd5f0e`][diff372] | Run `test_gui_native`, `test_gui_layout` and `test_gui_robust_live --automatic-calendar`. Vary the path loss, then clear it. Confirm the budget is legible and distinct from the selected target. Compare the delay with the scheduled start through playback preparation. |
| 373 | [`8b903407` → `a5bd5f0e`][diff372] | Run `test_gui_native` and `test_gui_layout`. Check the old shortcuts and obsolete figures are gone. Expand, collapse and reopen the details. Compare the groundwave, skywave and meteor burst references with the starting tree and check that viewing them leaves the link unchanged. |

[diff369]: https://github.com/mirage335-colossus/pumpModem/compare/ada030f557d3d5291fa22906232b2180a515e6bd...38dfffde2f64bfcaf4b916d34f60f5a95b34459f
[diff370]: https://github.com/mirage335-colossus/pumpModem/compare/137aebcbbe9246c73fa6062b4b68bd27217a48c2...fd5775f8ae93c0504c103786a7b2786e41f0db9f
[diff371]: https://github.com/mirage335-colossus/pumpModem/compare/4468e6c66c04b144d1f534b7c3f8a83de20c8738...c8aefcb722d1a560d8e8c9675208c466cbefd531
[diff372]: https://github.com/mirage335-colossus/pumpModem/compare/8b9034072a30e0fc9faef4de7115446da6084127...a5bd5f0e4631f4fb6af583909775a1c690776525
