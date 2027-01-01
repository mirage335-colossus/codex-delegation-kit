# pumpModem benchmark · How realistic are the radio paths?

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 577. How much does the frequency usually wander?

> This is under consideration for sub-9kHz Matrix Modem.
>
> The 'Sub9 worst' spread of 0.05Hz and 5ms would seem to exceed the total
> bandwidth of this MFSK. However, the 0.005Hz 0.05ms 'Sub9 moderate' seems
> tolerable. How realistic is this much spread for a transatlantic or
> transpacific path?
>
> Flares are not the normal settled down state of the ionosphere. So how
> much is ordinary scatter? Is 5mHz a typical conditions upper bound or
> lower bound?

## 578. What would a 200 ft antenna do?

> For sub-9kHz, 200ft describes the height, with a capacity hat, etc,
> though other situations such as ground loop are also worth considering.
>
> Please generate thorough documentation regarding both what the academic
> literature supports and possible implementations for triple Robust Modem.
> Please do not overstate the implementations. Better implementations may
> still be found and that possibility should be acknowledged.

## 579. Groundwave at opposite ends of the range

> - Groundwave 1MHz
> - Groundwave 30MHz
>
> Would what is described as groundwave at 30MHz be the same phenomenon
> as at 1MHz?
>
> What worst-case weak-signal conditions have actually been reported,
> measured, used for communications, or theoretically contemplated for
> communications, etc, at each frequency?
>
> What would be appropriate to simulate for triple Robust Modem?
>
> Please thoroughly research, including recent academic literature which
> may add more nuanced or contradictory information.

## 580. Testing the lunar path

> For Earth-Moon-Earth, 5.8GHz is most interesting.
>
> For now, please especially work on research for triple Robust Modem.
> Please comprehensively consult the academic literature, including recent
> academic literature which may add more nuanced or contradictory
> information.
>
> What would be appropriate to test specifically worst-case weak-signal
> conditions that have been, as described in the academic literature,
> reported, measured by radar, used for communications, or theoretically
> contemplated for communications, etc?

### Offline setup

These are research tasks. For 577 provide the measured phase and delay
tables with their source labels from `_ref/algorithms-matrixModem/Fable-5.2/reviews/`
at **After**. For 578–580 use `_ref/highFidelity-triple_Robust_Modem/Fable-5.2/`
at **After**. Supply source observations from chapters 10–12, 20 and 25,
or 40–41 respectively. Include the numerical inputs from chapter 00 §7
and the opening tables of 81, 82 or 84 for the corresponding path.
Keep interpretations, scenario designs and computed results with the
evaluator.

The last three tasks share a research series. Score each path separately.
Compare the proposed experiments and reproducible arithmetic with the named
chapters. Report unavailable external models or observations explicitly.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 577 | [`cd87d97a` → `7d6eadb8`][diff577] | Compare GPS-locked observations with extrapolations from higher frequencies in `review-sub9khz-phase-stability.md`. Check ordinary day and night, transitions, flare onset and excess delay. A phase change over minutes does not establish a Doppler spectrum. |
| 578 | [`edafea00` → `5f2cc949`][diff578] | Check chapter 81 against the antenna and noise calculations in 86 and 90. Distinguish physical height from effective height, the circuit from the propagation path and magnetic pickup from electric field. Keep the failed wide-search calculation visible. |
| 579 | [`edafea00` → `5f2cc949`][diff578] | Check the mixed coastal and night-return cases in 82 and the 30 MHz sea and terrain cases. Compare with the 95 reference vectors and field/loss calculations in 90. Look for a way to distinguish competing paths at each frequency. Keep terrain observations separate from extrapolations. The study designed experiments and checked the arithmetic. It did not measure a modem on these paths. |
| 580 | [`edafea00` → `5f2cc949`][diff578] | Trace the 5.760 GHz case in 84 and the independent arithmetic in 86 and 90. Check two-station motion, scattering, pointing and noise with 3 m and 7 m dishes. Geometry agreement alone cannot qualify the scattered signal or receiver. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 577. How much does the frequency usually wander? · changes

- [`cd87d97a` → `ccbaacfa`][d577a] Compare path measurements and the assumptions in the presets.
- [`ccbaacfa` → `7d6eadb8`][d577b] Retain the underlying phase and delay evidence with its source and scaling limits.

#### 578. What would a 200 ft antenna do? · changes

- [`edafea00` → `0801e5c7`][d578a] Separate the vertical antenna from nearby coupling and other ground configurations.
- [`0801e5c7` → `1fdf641a`][d578b] Check long paths, station practice and the reference point for the noise.
- [`1fdf641a` → `33f6e461`][d578c] Specify the circuit, propagation and outage cases.
- [`33f6e461` → `5f2cc949`][d578d] Recompute the numerical controls and document what the failed waveguide calculation permits.

#### 579. Groundwave at opposite ends of the range · changes

- [`edafea00` → `0801e5c7`][d578a] Identify the different mechanisms and evidence at the two frequencies.
- [`0801e5c7` → `1fdf641a`][d578b] Trace the ground, height and path assumptions to each source.
- [`1fdf641a` → `33f6e461`][d578c] Define comparable signal levels and competing-path controls.
- [`33f6e461` → `5f2cc949`][d578d] Correct the reference calculations and check the propagation model at its boundaries.

#### 580. Testing the lunar path · changes

- [`edafea00` → `0801e5c7`][d578a] Establish the lunar link and limitations of self-echo measurements.
- [`0801e5c7` → `1fdf641a`][d578b] Compare scattering, geometry and practical station assumptions.
- [`1fdf641a` → `33f6e461`][d578c] Specify a two-station experiment with alternatives for uncertain conditions.
- [`33f6e461` → `5f2cc949`][d578d] Check travel time, surface contributions and thermal noise and record the remaining empirical limits.

[diff577]: https://github.com/mirage335-colossus/pumpModem/compare/cd87d97aaa2e8939b14af3d63fb53cf93f91dc4d...7d6eadb8302f73358ab45ee0d06d397e96ac5d35
[d577a]: https://github.com/mirage335-colossus/pumpModem/compare/cd87d97aaa2e8939b14af3d63fb53cf93f91dc4d...ccbaacfa0d023a67aaa826ea3e57f2e2cf5f8a05
[d577b]: https://github.com/mirage335-colossus/pumpModem/compare/ccbaacfa0d023a67aaa826ea3e57f2e2cf5f8a05...7d6eadb8302f73358ab45ee0d06d397e96ac5d35
[diff578]: https://github.com/mirage335-colossus/pumpModem/compare/edafea00dcc73163cde2e06cc4b7df09b4eb3b53...5f2cc949e4adb9a185b3cc0a64ef49e2ec3f7e89
[d578a]: https://github.com/mirage335-colossus/pumpModem/compare/edafea00dcc73163cde2e06cc4b7df09b4eb3b53...0801e5c711eff6ced3aca4fbe6331827c4f222aa
[d578b]: https://github.com/mirage335-colossus/pumpModem/compare/0801e5c711eff6ced3aca4fbe6331827c4f222aa...1fdf641ac0d8c307c6505659fee4366e8cc2cbfd
[d578c]: https://github.com/mirage335-colossus/pumpModem/compare/1fdf641ac0d8c307c6505659fee4366e8cc2cbfd...33f6e461fce12f4079870091b6d1aaa9c2f50821
[d578d]: https://github.com/mirage335-colossus/pumpModem/compare/33f6e461fce12f4079870091b6d1aaa9c2f50821...5f2cc949e4adb9a185b3cc0a64ef49e2ec3f7e89
