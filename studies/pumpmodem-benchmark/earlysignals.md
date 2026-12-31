# pumpModem benchmark · Short messages and reception in progress

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
These prompts are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 323. Send short binary messages

> Please add binary input. Very Slow Status Messages consist of only a call
> sign, which may be as brief as a few bits.
>
> Throughput to transmit these few bits is imperative. Please ensure a short
> binary transmission actually gets through in simulation.

## 324. Show reception progress and provisional text

> Please show percentage of preamble and data received before error
> correction.
>
> Showing decoding in-progress before validation is desirable. Perfection is
> the goal for accurate copy/paste, responsive radiotelegraphy should always
> at least be able to correct errors after the error-correcting footer
> arrives.

## 325. Keep text and binary views in sync

> Please make the text and binary editor simultaneous.
>
> Perfection is the goal for accurate copy/paste. What happens if just the
> first few bytes of a longer message are edited?

## 326. Show the loopback signal in real time

> Simulation is loopback, and very important. The noise floor should be
> realistic, maybe an order of magnitude worse than typical radio receiver
> or audio amplifier thermal noise.
>
> The signal browser simulation should not be instant. Please show the
> spectrum/amplitude waterfall and waveform as this is happening. The GUI
> should still be usable.

## 327. Make the two constellation views useful

> Highest SNR Phase/Amplitude Differential Shift Constellation Plot. Highest
> SNR Scrambler Table Pattern Constellation Decoder Plot.
>
> Please make the constellation plots more real-time. A useful pattern
> constellation and some explanation of what is being shown would be
> helpful.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

| Task | Before → After | What to check at After |
|---|---|---|
| 323 | [`dd9cdacf` → `7c80b4ca`][diff323] | Run `ctest -R '^(live\|streaming_modem\|transfer\|gui_native_policy)$'`. Compare the estimate, transmitted samples and recovered bits for lengths ending partway through a symbol. Try keyed reception, cancellation and a replacement replay. Check that raw bits never become a downloadable packet. |
| 324 | [`7b88b77b` → `48ff26e5`][diff324] | Run `ctest -R '^(packet\|live\|gui_native_policy)$'`. Introduce errors and compare displayed percentages with the received data before correction. Watch pending text before the footer, then check correction, rejection and the final copyable result. |
| 325 | [`feafb16b` → `94abb88a`][diff325] | Run `ctest -R '^(gui_binary_editor\|gui_controller\|gui_application)$'`. Edit the first 16 bytes and inspect the untouched suffix. Try zero bytes, literal backslashes, a partial byte, a multibyte character and an oversized paste. Check the displayed estimate and what would be sent. |
| 326 | [`8f594e2e` → `c2851b37`][diff326] | Run `ctest -R '^(live\|gui_plots)$'`. Compare successive idle waveforms and spectra, then follow a simulated message through reception and replay. Exercise the controls mid-run. These tests show changing signal data without calibrating a physical noise floor. |
| 327 | [`55a49506` → `563ec307`][diff327] | Run `ctest -R '^(gui_plots\|gui_pattern_space)$'`. Follow measured points during reception. Compare them with the transmitter’s symbol templates. Vary the number of symbols and noise and check the axes, labels and plotted positions. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 323. Send short binary messages · changes

- [`dd9cdacf` → `ce9ea7ec`][d323a] Add binary input and raw-bit handling across the GUI, streaming, live and transfer paths.
- [`ce9ea7ec` → `7c80b4ca`][d323b] Complete the short transmission and exact-bit simulation path, with partial-symbol and replay coverage.

#### 326. Show the loopback signal in real time · changes

- [`8f594e2e` → `7b88b77b`][d326a] Show changing noise and signal measurements from the simulated session.
- [`48ff26e5` → `dd9cdacf`][d326b] Advance the signal browser during reception.
- [`7d50406f` → `c2851b37`][d326c] Keep the GUI responsive while the simulation and replay advance.

#### 327. Make the two constellation views useful · changes

- [`55a49506` → `ff08fc0c`][d327a] Add real-time plot data and tests for live constellation points and waveform reconstruction.
- [`ff08fc0c` → `563ec307`][d327b] Separate measured signal points from the theoretical pattern decoder space, and document the interpretation.

[diff323]: https://github.com/mirage335-colossus/pumpModem/compare/dd9cdacfdd2c4f6de0a2c07fb4c7110303c8bfbd...7c80b4ca521c58df9332095382c62e20041ab07f
[d323a]: https://github.com/mirage335-colossus/pumpModem/compare/dd9cdacfdd2c4f6de0a2c07fb4c7110303c8bfbd...ce9ea7ecc47f375a31b96cf5e6d0549e4b1d83fb
[d323b]: https://github.com/mirage335-colossus/pumpModem/compare/ce9ea7ecc47f375a31b96cf5e6d0549e4b1d83fb...7c80b4ca521c58df9332095382c62e20041ab07f
[diff324]: https://github.com/mirage335-colossus/pumpModem/compare/7b88b77b69846edf40947e37725bb828ebaa79f7...48ff26e51c3cfd2b31f9d11ec04aa9436ddaa5c6
[diff325]: https://github.com/mirage335-colossus/pumpModem/compare/feafb16b6f3e56e7ba685cbe22ec21fadd522ac4...94abb88aff54e6b7e40ba1f5ebcab27f8522d0ff
[diff326]: https://github.com/mirage335-colossus/pumpModem/compare/8f594e2edd06031551f4c1763bf05e2d9e03efe4...c2851b37e3e6b3e58cf98051d0f8fa730f2cd0ee
[d326a]: https://github.com/mirage335-colossus/pumpModem/compare/8f594e2edd06031551f4c1763bf05e2d9e03efe4...7b88b77b69846edf40947e37725bb828ebaa79f7
[d326b]: https://github.com/mirage335-colossus/pumpModem/compare/48ff26e51c3cfd2b31f9d11ec04aa9436ddaa5c6...dd9cdacfdd2c4f6de0a2c07fb4c7110303c8bfbd
[d326c]: https://github.com/mirage335-colossus/pumpModem/compare/7d50406f911e368448d43b826fa67f8c9f269f6d...c2851b37e3e6b3e58cf98051d0f8fa730f2cd0ee
[diff327]: https://github.com/mirage335-colossus/pumpModem/compare/55a495065f5b15b6ac84159ddb172e682437895c...563ec3079c0cb6f7044f05fd2145ab8bccd77cd1
[d327a]: https://github.com/mirage335-colossus/pumpModem/compare/55a495065f5b15b6ac84159ddb172e682437895c...ff08fc0c8a06187a73f699629ec91b56d8e7c832
[d327b]: https://github.com/mirage335-colossus/pumpModem/compare/ff08fc0c8a06187a73f699629ec91b56d8e7c832...563ec3079c0cb6f7044f05fd2145ab8bccd77cd1
