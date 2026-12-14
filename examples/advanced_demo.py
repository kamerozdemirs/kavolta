"""Run from the repository root after installing the package."""
from kavolta import (solve_dc, thevenin, maximum_power_transfer,
                       series_rlc_metrics, second_order_bode)

r = [('vin', 'out', 1000), ('out', '0', 2000)]
print('Node voltages:', solve_dc(r, {'vin': 12}))
eq = thevenin(r, 'out', fixed_voltages={'vin': 12})
print('Equivalent:', eq)
print('Max power:', maximum_power_transfer(eq['voltage_v'], eq['resistance_ohm']))
print('Series RLC:', series_rlc_metrics(100, .01, 1e-8))
print('50 kHz notch:', second_order_bode([45000, 50000, 55000], 50000, 2, gain=2))
