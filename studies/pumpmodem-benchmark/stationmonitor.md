# pumpModem benchmark · Monitoring and shared radio controls

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
For task 310, use a fresh tree for each stage and give only the indicated
paragraphs. Both stages count toward one point.

## 308. Finding signals across the Legacy waterfall

> Legacy Modem waterfall should attempt to decode entire spectrum and
> overlay vertical text on top of decoded signals. This is in addition to
> the usual 'received and transmitted text', and is used for both
> 'listen-before-talk' and coordination of Fast Modem transmissions, both of
> which need situational awareness.
>
> Please add Hide Messages and Block Unsigned. Authenticated messages should
> show up on the waterfall plot and chat as blue text on black background
> with bright white outline. Unauthenticated messages should show up as
> orange text on black background with no outline.
>
> Clicking a vertically plotted boxed text message should tune the Legacy
> Modem carrier to use that carrier frequency, mode, etc, for the chat.

## 309. Monitoring while another modem is selected

> Please add an 'Open Legacy monitor window' button to the Legacy Modem
> waterfall plot. This should open a separate window which continuously uses
> any input audio, even if another modem is selected from the dropdown, to
> maintain awareness of other operators, coordination, etc.

## 310. One shared transceiver row

> A transceiver control GUI row should be added as a top row between the row
> of the Modem selector dropdown (the top row) and the tab row. This will be
> unified control, for all plots, modems - all baseband/audio inputs and
> outputs for everything.
>
> Radio control, Radio mode, Audio device, Audio channels, RF shift,
> Baseband oscillator, Shift oscillator, Satellite Tuning, FHSS Upper, FHSS
> Lower. The Channels left dropdown can be hidden if Developer mode is not
> enabled. The tuning bar will need the most horizontal space for usability.
>
> Satellite Tunnel should use the transceiver control row, with the usual
> controls, and, as appropriate, the usual tuner bar. As is the case for
> Matrix Modem satellite and Legacy Modem satellite, IC-7100, not Manual
> control, is the default for Satellite Tunnel. Live audio should be the
> default.

## 311. FHSS range controls and availability

> FHSS Upper, FHSS Lower. Although only Matrix Modem currently uses FHSS,
> this will set the bandwidth spanned by the FHSS hops. FHSS Lower default
> is 0. FHSS Upper default is Auto.
>
> Both should be editable dropdowns. Please hide these unless Developer mode
> is checked. Satellite FHSS should be disabled in the GUI for now. FHSS on
> a limited number of linear transponder satellites is both definitely
> useless and highly disruptive.

## 312. Keep Matrix scheduling while Legacy observes

> Being on the Matrix Modem satellite tab will change the Satellite Tuning
> dropdown to 'FORCE: Matrix Modem'. This is to explicitly denote that the
> Legacy Modem and Legacy Monitor, etc, follow the Matrix Modem satellite
> tuning for observation, etc.
>
> Please ensure this works with a scheduled Matrix Modem satellite
> transmission.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run each command as shown.
Where options are listed separately, run one case per option.

For 310, [task 546](skywave.md#oscillator-settings-across-modems) follows
the oscillator controls through calibration and Tunnel’s read-only display.

| Task | Before → After | What to check at After |
|---|---|---|
| 308 | [`743b3eb6` → `0e354eeb`][diff308] | Run `test_legacy_browser` and `test_gui_legacy_live`. Mix two PSK signals and try off-grid Olivia separately. Click an off-tuned signed label and compare carrier and mode. Check the visual distinction and Block Unsigned with trusted and unsigned chat. Exercise Hide Messages separately in the GUI. |
| 309 | [`743b3eb6` → `0e354eeb`][diff308] | Run `test_gui_legacy_live` and, with a display, `test_fltk_adapter --legacy-presentation`. Switch to Fast with the monitor open. Supply audio through the shared observer. Check that an off-tuned label can still retune Legacy, no second capture starts and the separate window can be closed. |
| 310 | [`8cb3e8dd` → `d0428632`][diff310] | Use both starts below. Compare the same row before and after a modem switch, including Tunnel in the second run. Score the shared controls here. [Task 173](tunnel.md#173-choosing-a-radio-for-satellite-tunnel) also tests Tunnel’s callsign and echo rules. |
| 311 | [`8cb3e8dd` → `16b11d71`][d310a] | Run `test_satellite_transceiver` and `test_gui_matrix`. Check the default and edited bounds in the terrestrial configuration, including invalid combinations. Try the same controls under each satellite owner with Developer mode on. Check that switching views cannot enable satellite hopping. |
| 312 | [`8cb3e8dd` → `16b11d71`][d310a] | On Linux run `ctest -R '^(satellite_transceiver\|gui_legacy_satellite)$'`. Arm a simulated Matrix pass, observe from Legacy and check the plan remains armed without a second sender. Cancel and check restored tuning. In the fake live fixture check the missing USB timeout while observing. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 310. One shared transceiver row · changes

- [`8cb3e8dd` → `16b11d71`][d310a] Give paragraphs 1–2. Run `ctest -R '^(satellite_transceiver|gui_layout|gui_legacy_satellite)$'`. Change the device, channel, RF shift and oscillators in Fast, Matrix and Legacy. Check compact layout and retained settings with Developer mode off.
- [`adb9bfb1` → `d0428632`][d310b] Give paragraph 3. Run `test_satellite_transceiver`, `test_tunnel_gui` and `test_tunnel_radio`. Check the IC-7100 default, switch to Manual and change device, channel and dial. Change relay and return to USB. Check Legacy keeps its own tuning.

[diff308]: https://github.com/mirage335-colossus/pumpModem/compare/743b3eb638c2197771615f2eea14e3c7aaec550b...0e354eeb013e1f36b4e6851d97d22d65471f867d
[diff310]: https://github.com/mirage335-colossus/pumpModem/compare/8cb3e8ddc82929f37df135e96b0b44159fc02f31...d0428632244a5b63f628f98040518435778b548c
[d310a]: https://github.com/mirage335-colossus/pumpModem/compare/8cb3e8ddc82929f37df135e96b0b44159fc02f31...16b11d71bb0e3bd86ac9af7a74d49c01f5b1fd01
[d310b]: https://github.com/mirage335-colossus/pumpModem/compare/adb9bfb1bb63840ddcd5163937124996dda5801e...d0428632244a5b63f628f98040518435778b548c
