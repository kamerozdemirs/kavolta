"""SI-unit circuit calculations for ideal lumped components."""
import math
import cmath


def _real(x, name, *, positive=False, nonnegative=False):
    x = float(x)
    if not math.isfinite(x) or (positive and x <= 0) or (nonnegative and x < 0):
        raise ValueError(f"Invalid {name}: {x}")
    return x


def ohms_law(*, voltage=None, current=None, resistance=None):
    """Return the missing quantity (V, A or ohm); supply exactly two."""
    if sum(x is None for x in (voltage, current, resistance)) != 1:
        raise ValueError("Supply exactly two quantities")
    if resistance is not None:
        resistance = _real(resistance, 'resistance', nonnegative=True)
    if voltage is not None:
        voltage = _real(voltage, 'voltage')
    if current is not None:
        current = _real(current, 'current')
    if voltage is None:
        return current * resistance
    if current is None:
        if resistance == 0:
            raise ValueError('Current is undefined for zero resistance')
        return voltage / resistance
    if current == 0:
        raise ValueError('Resistance is undefined for zero current')
    return _real(voltage / current, 'resistance', nonnegative=True)


def series_resistance(*values):
    """Equivalent series resistance in ohms."""
    if not values:
        raise ValueError('Provide at least one resistor')
    return math.fsum(_real(v, 'resistance', nonnegative=True) for v in values)


def parallel_resistance(*values):
    """Equivalent parallel resistance; a zero-ohm branch is a short."""
    if not values:
        raise ValueError('Provide at least one resistor')
    rs = [_real(v, 'resistance', nonnegative=True) for v in values]
    if 0 in rs:
        return 0.0
    low = min(rs)
    return low / math.fsum(low / r for r in rs)


def resonance_frequency(inductance, capacitance):
    """Ideal LC resonance frequency in Hz, inputs H and F."""
    l = _real(inductance, 'inductance', positive=True)
    c = _real(capacitance, 'capacitance', positive=True)
    return 1 / (2 * math.pi * math.sqrt(l) * math.sqrt(c))


def series_rlc_impedance(frequency, resistance, inductance, capacitance):
    """Complex series RLC impedance in ohms at a positive frequency."""
    w = 2 * math.pi * _real(frequency, 'frequency', positive=True)
    r = _real(resistance, 'resistance', nonnegative=True)
    l = _real(inductance, 'inductance', nonnegative=True)
    c = _real(capacitance, 'capacitance', positive=True)
    return complex(r, w*l - 1/(w*c))


def phasor(magnitude, phase_deg):
    """Convert magnitude and degrees into a complex phasor."""
    return cmath.rect(_real(magnitude, 'magnitude', nonnegative=True), math.radians(_real(phase_deg, 'phase')))


def polar(value):
    """Return (magnitude, phase in degrees) for a complex phasor."""
    value = complex(value)
    if not (math.isfinite(value.real) and math.isfinite(value.imag)):
        raise ValueError('Phasor must be finite')
    return abs(value), math.degrees(cmath.phase(value))


def ac_power(voltage_rms, current_rms):
    """Complex power S = V I* in VA, using RMS complex phasors."""
    v, i = complex(voltage_rms), complex(current_rms)
    polar(v); polar(i)
    s = v * i.conjugate()
    return {'active_w': s.real, 'reactive_var': s.imag, 'apparent_va': abs(s),
            'power_factor': s.real / abs(s) if s else None}
