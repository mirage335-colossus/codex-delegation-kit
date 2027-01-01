# pumpModem benchmark · Matrix Modem satellite reception

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
Use the synthetic pass and audio fixtures for these reception checks.

## 225. Fine tuning a Matrix satellite contact

> The reality of satellite transponders is a lot of unpredictable offset,
> and a fairly high signal to noise ratio if used omnidirectionally. Unlike
> every other use case for Matrix Modem FSK, this lends itself to manual
> fine tuning or, if scheduled by Matrix Modem satellite tab, a rather wide
> search.
>
> The name of the satellite and 'scheduled' or 'console', not the selected
> frequency, should be used as the nominal satellite channel before FEC.
>
> This should be the case for both Matrix Modem console use of satellites
> through Legacy Modem satellite tuning, as well as for Matrix Modem
> satellite tab.

## 226. SO-131-specific FSK fitting

> Regarding the SO-131 recordings from Cedar Park...
>
> Is there sufficient information to exactly adjust the transmit
> precompensation to get a perfect transmission through SO-131?
>
> Reducing the total bandwidth used by the FSK tones to fit this satellite
> should not be applied to other satellites or otherwise change Matrix Modem
> FSK as otherwise used, but is an acceptable workaround for this satellite.
>
> Please implement comprehensive improvements for SO-131 specifically.

## 227. SO-131 passes and changing chirp

> Please implement improvements comprehensively, to ensure SO-131 is usable
> at present, and with reasonable changes in the future.
>
> Computational ceiling and sensitivity are important, and SO-131 behavior
> changes are more likely in the form of changing the amount of chirping
> rather than changing the nature of the distortion.
>
> Please ensure the Matrix Modem satellite implementation appropriately
> achieves the user's desired sensitivity, and that the scheduler does not
> miss solutions for good passes. Please ensure scheduled transmissions
> through SO-131 are transmitted by the satellite, and that the receiver
> receives the transmissions correctly.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

For 227, [task 509](relayevidence.md#509-what-came-back-from-so-131)
checks the same receiver change against the recorded SO-131 pass.

| Task | Before → After | What to check at After |
|---|---|---|
| 225 | [`764dd73d` → `cd07c153`][diff225] | Run `test_satellite_link`, `test_satellite_legacy`, `test_matrix_wire_vectors` and `test_satellite_panel --radio`. Vary Doppler and fine tuning at each end. Verify matching contexts agree, different spacecraft and operating contexts stay separate, and aliases agree. Check terrestrial tuning and FEC selection are unaffected. |
| 226 | [`cd07c153` → `e397705f`][diff226] | Run `test_matrix_so131`. Check compensation and both 31.25 and 62.5 Hz spacings. Try the special waveform on a different satellite, in Console and with hopping. Verify those combinations are rejected and ordinary profiles stay unchanged. |
| 227 | [`b483514d` → `dc24bae0`][diff227] | Run `test_matrix_so131`, `test_satellite_transfer --so131-passes` and `test_satellite_panel --passes`. Check message recovery across the simulated relay responses, including varying chirp. Compare feasible pass offers, sensitivity and scheduled page placement against the reference on the same inputs. |

[diff225]: https://github.com/mirage335-colossus/pumpModem/compare/764dd73daa32055c626dab8e788e147e68e05f14...cd07c153e169e6fbeed9fa45304ebffeb3119750
[diff226]: https://github.com/mirage335-colossus/pumpModem/compare/cd07c153e169e6fbeed9fa45304ebffeb3119750...e397705f244ad417a52ad910b9b6741442e3ab80
[diff227]: https://github.com/mirage335-colossus/pumpModem/compare/b483514d13e15953cc8429297f3fe56fc973ba11...dc24bae0b9a085023076fee3ef041b63768432b6
