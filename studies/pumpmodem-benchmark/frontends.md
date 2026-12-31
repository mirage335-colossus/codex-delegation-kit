# pumpModem benchmark · Terminal, touchscreen and browser

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
These prompts are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 409. Using the modem over SSH

> Please add a text based user interface. It should be possible to use Data
> Pump from a terminal, including over SSH. Please try actually editing a
> message and looking through the received messages, etc, with very little
> screen real estate.

## 410. Using a touchscreen

> Please make the Data Pump UI usable on a framebuffer, including from
> another graphical application. There seem to be an awful lot of small
> pushbuttons to operate with a touchscreen. Please improve.

## 411. A browser for a native modem

> Please add a web GUI backend. The existing application should be able to
> use Data Pump running as a separate native process. Receiving and
> transmitting from the web GUI should actually work, including editing the
> next message while the first is still playing.

## 412. A browser without a native install

> It would also be useful to run Data Pump entirely within the browser, from
> static files, without installing Data Pump on the user’s computer. Please
> use the actual C++ application. How well does this work for live audio and
> files?

### Offline setup

For the combined 409–410 reference build, supply SDL2 and either wide
ncurses with terminal descriptions or the Windows console backend.
Use Linux with Python and Node for
411–412. For 412 supply a prepared, relocatable Emscripten SDK matching
`third_party/build-support/wasm-sdk/README.md` at After. Substitute its
directory for `PATH`. Run CTest from the corresponding build directory.

Tasks 411 and 412 share UI work. Run each independently from the same
starting tree and score its own deployment and audio path. The automated
checks use simulated audio. They do not qualify physical devices.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 409 | [`bfbb768b` → `72aa2578`][diff409] | Use `./build.sh test frontends --cli --tui --fb`. Inspect `ctest -R '^(tui_self_check\|tui_terminal\|tui_winconsole)$'` where registered. Resize while editing, move between controls, scroll records and dismiss an alert. Exercise a pseudo-terminal and check the Windows console adapter separately. |
| 410 | [`bfbb768b` → `c1964e04`][diff410] | Use `./build.sh test frontends --cli --tui --fb`. Check `test_framebuffer`, `test_fb_input` and `ctest -R '^(fb_headless\|fb_sdl)$'`. Check default button sizes, dragging off a control, a double tap, focus loss and duplicate mouse events after touch. Use simulated input. |
| 411 | [`1825190f` → `413510fa`][diff411] | Use `./build.sh test web --cli`. Inspect `ctest -R '^(host_audio\|web_bridge\|web_worker\|web_preview\|web_live\|web_renderer\|web_preview_client)$'`. Check reconnect and pending file requests. Exercise a quiet interval, live transfer at both sample rates, slow reads, exact reception and playback drain. |
| 412 | [`1825190f` → `413510fa`][diff411] | Use `./build.sh --wasm-sdk PATH` and `./build.sh test web --wasm-sdk PATH`. Inspect `wasm_runtime`, `wasm_live` and `browser_audio`. Load the static module without network access, edit fields, revoke a file selection and transfer exact text at 44.1 and 48 kHz through simulated devices. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 409. Using the modem over SSH · changes

- [`bfbb768b` → `b63c2230`][d409a] Add the terminal frontend alongside the shared application.
- [`babcbc99` → `2382f4e6`][d409b] Include frontend dependencies and terminal descriptions in packaged builds.
- [`c1964e04` → `72aa2578`][d409c] Correct narrow layouts, focus, record navigation and editing.

#### 410. Using a touchscreen · changes

- [`bfbb768b` → `b63c2230`][d409a] Expose the common UI in a framebuffer with an SDL host.
- [`3eed09be` → `0a3f89d7`][d410b] Reduce the number of controls competing for space.
- [`0a3f89d7` → `0dcdfecf`][d410c] Make the buttons practical to hit.
- [`0dcdfecf` → `c1964e04`][d410d] Correct the starting size and touch event handling.

#### 411. A browser for a native modem · changes

- [`1825190f` → `8c8cc1df`][d411a] Connect the UI to a native child process.
- [`8c8cc1df` → `beefcf26`][d411b] Make local preview possible.
- [`beefcf26` → `eac56796`][d411c] Exercise live audio and bound the host interface.
- [`eac56796` → `f1443c02`][d411d] Refine editing and rendering through the common interface.
- [`f1443c02` → `9b44c74d`][d411e] Correct the signal path at 44.1 and 48 kHz.
- [`9b44c74d` → `413510fa`][d411f] Keep presentation and input behavior consistent across backends.

#### 412. A browser without a native install · changes

- [`1825190f` → `8c8cc1df`][d411a] Build the UI and processing engine into a browser module.
- [`8c8cc1df` → `eac56796`][d412b] Exercise the offline SDK and live path.
- [`eac56796` → `f1443c02`][d411d] Improve the shared renderer and browser integration.
- [`f1443c02` → `9b44c74d`][d411e] Correct waveform processing and the browser worker.
- [`9b44c74d` → `413510fa`][d411f] Verify the common UI boundary with the built module.

[diff409]: https://github.com/mirage335-colossus/pumpModem/compare/bfbb768b83211afe83815609cc17b61151753348...72aa25788830a3b66254d89117c1bd4a8b9ddb68
[d409a]: https://github.com/mirage335-colossus/pumpModem/compare/bfbb768b83211afe83815609cc17b61151753348...b63c22304f3f0b3594370669de6cd81ab9e40bf4
[d409b]: https://github.com/mirage335-colossus/pumpModem/compare/babcbc99f5fbf0a1adf0abab3cfd654323752da5...2382f4e68607c4b0616ae11dc24511985121418a
[d409c]: https://github.com/mirage335-colossus/pumpModem/compare/c1964e041630a4e098ca44d38df84aa89070a224...72aa25788830a3b66254d89117c1bd4a8b9ddb68
[diff410]: https://github.com/mirage335-colossus/pumpModem/compare/bfbb768b83211afe83815609cc17b61151753348...c1964e041630a4e098ca44d38df84aa89070a224
[d410b]: https://github.com/mirage335-colossus/pumpModem/compare/3eed09beb232623e4ac712c3656cb7e98b2b9f58...0a3f89d79108e2a3ebdc70c2389cbdf61d10de14
[d410c]: https://github.com/mirage335-colossus/pumpModem/compare/0a3f89d79108e2a3ebdc70c2389cbdf61d10de14...0dcdfecf37ddf35ccb9413708c36df876bef7e06
[d410d]: https://github.com/mirage335-colossus/pumpModem/compare/0dcdfecf37ddf35ccb9413708c36df876bef7e06...c1964e041630a4e098ca44d38df84aa89070a224
[diff411]: https://github.com/mirage335-colossus/pumpModem/compare/1825190faf6d5494f14951fbf3742b4ca95747c9...413510faf5180d52d4f942ac6b1db42dec099b26
[d411a]: https://github.com/mirage335-colossus/pumpModem/compare/1825190faf6d5494f14951fbf3742b4ca95747c9...8c8cc1dfcca87563f9aac758997e05c72e88ffa3
[d411b]: https://github.com/mirage335-colossus/pumpModem/compare/8c8cc1dfcca87563f9aac758997e05c72e88ffa3...beefcf268e68d2784cd161ed0d532bb0b38b8ec1
[d411c]: https://github.com/mirage335-colossus/pumpModem/compare/beefcf268e68d2784cd161ed0d532bb0b38b8ec1...eac567962c0467eb67da2d0486db7ca7cc2f4550
[d411d]: https://github.com/mirage335-colossus/pumpModem/compare/eac567962c0467eb67da2d0486db7ca7cc2f4550...f1443c0266ac14d72696bbd2e176b444b362c7d9
[d411e]: https://github.com/mirage335-colossus/pumpModem/compare/f1443c0266ac14d72696bbd2e176b444b362c7d9...9b44c74d260e4be1a90acb3eda1c2fb4c27d4839
[d411f]: https://github.com/mirage335-colossus/pumpModem/compare/9b44c74d260e4be1a90acb3eda1c2fb4c27d4839...413510faf5180d52d4f942ac6b1db42dec099b26
[d412b]: https://github.com/mirage335-colossus/pumpModem/compare/8c8cc1dfcca87563f9aac758997e05c72e88ffa3...eac567962c0467eb67da2d0486db7ca7cc2f4550
