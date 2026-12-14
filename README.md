# Kavolta

[![Tests](https://github.com/kamerozdemirs/kavolta/actions/workflows/tests.yml/badge.svg)](https://github.com/kamerozdemirs/kavolta/actions/workflows/tests.yml)

A small Python toolkit for electrical and electronics engineering calculations. The project is motivated by the repeated calculations in my engineering courses and circuit laboratory experiments.

[ Türkçe ](README.tr.md) | [Detailed documentation](docs/reference.md)

## Getting started

Requires Python 3.10 or newer. Open a terminal in the project folder:

```bash
python -m pip install .
```

```python
from kavolta import ohms_law, resonance_frequency, rc_cutoff

print(ohms_law(current=0.02, resistance=1000))
print(resonance_frequency(0.01, 1e-8))
print(rc_cutoff(1000, 1e-6))
```

The toolkit also includes DC node analysis, Thévenin and Norton equivalents, AC power, phasors, ideal op-amp gain and filter responses. Matplotlib plotting is optional (`python -m pip install ".[plot]"`). Inputs use SI units and RMS phasors for AC power.

## Laboratory example

The [50 kHz band-stop example](examples/bandstop_lab.md) uses previously recorded laboratory measurements rather than simulated data. Run `python examples/bandstop_lab.py` to summarize the measured response. The original measurement notes should be checked before using these values in a formal report.

## Development

This is an early-stage calculation aid, not a general circuit simulator. Ideal models do not account for component tolerances or all real-world effects. Next, I would like to add more laboratory examples and transistor calculations.

```bash
python -m unittest discover -s tests -v
```

Issues and corrections are welcome. MIT license.

[Development notes](CONTRIBUTION_NOTES.md)
