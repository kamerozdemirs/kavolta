"""Kavolta: open-source electrical engineering calculations."""
from .core import (ohms_law, series_resistance, parallel_resistance, resonance_frequency,
                   series_rlc_impedance, phasor, polar, ac_power)
from .filters import rc_cutoff, rl_cutoff, response, bode_data, export_bode_csv, plot_bode

__version__ = '0.2.0.dev0'
__all__ = ['ohms_law', 'series_resistance', 'parallel_resistance', 'resonance_frequency',
           'series_rlc_impedance', 'phasor', 'polar', 'ac_power', 'rc_cutoff', 'rl_cutoff',
           'response', 'bode_data', 'export_bode_csv', 'plot_bode']

from .networks import solve_dc, thevenin
from .design import voltage_divider, opamp_gain, maximum_power_transfer, series_rlc_metrics, percent_error
from .filters import second_order_response, second_order_bode
__all__ += ['solve_dc', 'thevenin', 'voltage_divider', 'opamp_gain', 'maximum_power_transfer',
            'series_rlc_metrics', 'percent_error', 'second_order_response', 'second_order_bode']
