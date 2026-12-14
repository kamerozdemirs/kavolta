"""Ideal component design and laboratory calculations."""
import math
from .core import _real


def voltage_divider(vin, r_top, r_bottom, *, load=None):
    """DC divider output with optional parallel load, in volts."""
    from .core import parallel_resistance
    v = _real(vin,'voltage'); a = _real(r_top,'r_top',positive=True)
    b = _real(r_bottom,'r_bottom',positive=True)
    if load is not None: b = parallel_resistance(b,_real(load,'load',positive=True))
    return v*b/(a+b)


def opamp_gain(r_input, r_feedback, *, kind='inverting'):
    """Ideal closed-loop gain (inverting or noninverting)."""
    ratio = _real(r_feedback,'feedback resistance',nonnegative=True)/_real(r_input,'input resistance',positive=True)
    if kind == 'inverting': return -ratio
    if kind == 'noninverting': return 1+ratio
    raise ValueError('kind must be inverting or noninverting')


def maximum_power_transfer(vth, rth):
    """Optimal resistive load and power for a DC Thevenin source."""
    v = _real(vth,'voltage'); r = _real(rth,'resistance',positive=True)
    return {'load_ohm':r,'power_w':v*v/(4*r)}


def series_rlc_metrics(resistance, inductance, capacitance):
    """Ideal series RLC Q and half-power current bandwidth (Hz)."""
    from .core import resonance_frequency
    r = _real(resistance,'resistance',positive=True)
    l = _real(inductance,'inductance',positive=True)
    f0 = resonance_frequency(l,capacitance)
    bw = r/(2*math.pi*l)
    high = math.hypot(f0,bw/2)+bw/2
    low = f0*(f0/high)
    return {'resonance_hz':f0,'quality_factor':f0/bw,'bandwidth_hz':bw,'lower_hz':low,'upper_hz':high}


def percent_error(measured, reference):
    """Absolute percent error relative to a nonzero reference."""
    m = _real(measured,'measured'); r = _real(reference,'reference')
    if r == 0: raise ValueError('Reference cannot be zero')
    return abs((m-r)/r)*100
