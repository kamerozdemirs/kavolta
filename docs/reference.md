<p align="center"><img src="../assets/logo.svg" alt="Kavolta logo" width="100"></p>

# Kavolta

**Calculate. Analyze. Innovate.**

An open-source Python toolkit for electrical engineering students, educators and hobbyists. Check ideal-circuit calculations and generate reproducible filter responses without a full circuit simulator. [Türkçe](reference.tr.md)

> Development preview: APIs may change; not yet published on GitHub or PyPI from this package.

## Install from the source repository

Python 3.10 or later. From the repository root:

```sh
python -m pip install .
# Optional plotting support:
python -m pip install '.[plot]'
```

The package is not claimed to be published on PyPI.

## Quick start

```python
from kavolta import *

print(ohms_law(current=0.02, resistance=1000))  # 20 V
print(parallel_resistance(100, 200))           # 66.6667 ohm
print(resonance_frequency(0.01, 1e-8))         # 15915.49 Hz
fc = rc_cutoff(1000, 1e-6)                     # 159.15 Hz
print(bode_data([10, fc, 1000], fc))
print(ac_power(100, phasor(2, -60)))
```

```sh
python -m kavolta ohm --current 0.02 --resistance 1000
python -m kavolta resonance 0.01 1e-8
python examples/bode_demo.py
```

## API reference

All inputs use SI units: volts, amperes, ohms, henries, farads, hertz. Angles are degrees; AC power uses RMS phasors. All functions are imported from `kavolta`.

| Function | Result |
| --- | --- |
| `ohms_law(voltage=..., current=..., resistance=...)` | Supply exactly two; returns the third |
| `series_resistance(*values)` | Sum of resistances |
| `parallel_resistance(*values)` | Reciprocal of conductance sum, or zero for a short |
| `resonance_frequency(L, C)` | Ideal LC resonance in Hz |
| `series_rlc_impedance(f, R, L, C)` | Complex impedance |
| `phasor(magnitude, phase_deg)` / `polar(value)` | Rectangular / polar conversion |
| `ac_power(V, I)` | Dictionary with W, var, VA and power factor (None at zero power) |
| `rc_cutoff(R, C)` / `rl_cutoff(R, L)` | First-order cutoff in Hz |
| `response(f, cutoff, kind)` | Complex transfer function; kind is lowpass or highpass |
| `bode_data(frequencies, cutoff, kind)` | Frequency, gain dB, phase degrees tuples |
| `export_bode_csv(path, frequencies, cutoff, kind)` | CSV export |
| `plot_bode(frequencies, cutoff, kind, save_to=...)` | Matplotlib figure, optionally saved |

At DC, a high-pass zero has minus-infinity gain and undefined phase (NaN). Plots require positive frequencies. Resistance values must be nonnegative; cutoff and LC parameters must be positive.

## Extended engineering modules (development preview)

```python
from kavolta import solve_dc, thevenin, maximum_power_transfer, second_order_bode

resistors = [("vin", "out", 1000), ("out", "0", 2000)]
print(solve_dc(resistors, {"vin": 12}))  # out = 8 V
print(thevenin(resistors, "out", fixed_voltages={"vin": 12}))
# Vth = 8 V, Rth = 666.67 ohm, In = 0.012 A
print(maximum_power_transfer(8, 2000/3))
print(second_order_bode([45000, 50000, 55000], 50000, 2, gain=2))
```

| Function | Result |
| --- | --- |
| `solve_dc(resistors, fixed_voltages=None, current_sources=())` | Dictionary of DC node voltages |
| `thevenin(resistors, positive, negative="0", fixed_voltages=..., current_sources=...)` | Open-circuit voltage, equivalent resistance, signed Norton current |
| `voltage_divider(vin, r_top, r_bottom, load=...)` | Loaded or unloaded divider voltage |
| `opamp_gain(r_input, r_feedback, kind=...)` | Ideal inverting or noninverting gain |
| `maximum_power_transfer(vth, rth)` | Optimum DC load resistance and maximum power |
| `series_rlc_metrics(resistance, inductance, capacitance)` | Resonance, Q, bandwidth and half-power frequencies |
| `percent_error(measured, reference)` | Absolute relative error in percent |
| `second_order_response(frequency, center, quality, kind="notch", gain=1)` | Complex second-order transfer function |
| `second_order_bode(frequencies, center, quality, kind="notch", gain=1)` | Frequency, gain dB and phase degree samples |

For DC networks, node names are strings and `"0"` is ground. Resistors are `(node_a, node_b, ohms)`; independent current sources are `(from_node, to_node, amperes)`. Fixed voltages are ground-referenced. Floating networks, zero-ohm resistors, dependent sources and arbitrary floating voltage sources are not supported. Remove the load before computing a Thevenin/Norton equivalent. A zero equivalent resistance yields `None` for Norton current. The op-amp model omits supply rails, saturation and finite bandwidth. The second-order filter supports `lowpass`, `highpass`, `bandpass`, `notch`; `center` is the natural frequency, not generally the -3 dB frequency. An ideal notch has zero magnitude at its center, with undefined phase. Existing CSV and plot helpers remain first-order only.

## Roadmap

- [x] Basic circuit, power and filter calculations
- [x] DC nodal analysis and independent-source equivalents
- [x] Ideal op-amp gain, second-order filter data, laboratory error
- [ ] General modified nodal analysis and AC network solver
- [ ] BJT/JFET bias and small-signal models
- [ ] Measurement import, fitted responses and second-order plotting
- [ ] Optional graphical or browser interface, after core API stabilization

## Model assumptions

Ideal linear lumped circuits, sinusoidal steady state, no tolerance, parasitics or loading effects. RC low-pass output is across C; RL low-pass output is across R. High-pass outputs are across R and L respectively. The transfer functions are normalized to unity passband gain. This is a calculation aid, not a SPICE simulator or a substitute for safety-rated engineering design. Extreme floating-point inputs can exceed numerical limits.

## Development

```sh
python -m unittest discover -s tests -v
```

Plot tests are skipped if matplotlib is absent. GitHub Actions is configured to test Python 3.10–3.13 on push and pull requests.

Issues and contributions are welcome; see [CONTRIBUTING.md](../CONTRIBUTING.md). The current version is 0.2.0.dev0 (development preview); future features depend on real feedback. MIT licensed.
