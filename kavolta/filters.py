"""First-order RC/RL filter transfer functions and Bode export."""
import math
import cmath
import csv
from .core import _real


def rc_cutoff(resistance, capacitance):
    return 1 / (2*math.pi*_real(resistance, 'resistance', positive=True)*_real(capacitance, 'capacitance', positive=True))


def rl_cutoff(resistance, inductance):
    return _real(resistance, 'resistance', positive=True)/(2*math.pi*_real(inductance, 'inductance', positive=True))


def response(frequency, cutoff, kind='lowpass'):
    """Ideal unity-passband first-order response, H(jw)."""
    x = _real(frequency, 'frequency', nonnegative=True)/_real(cutoff, 'cutoff', positive=True)
    if kind == 'lowpass':
        return 1/(1+1j*x)
    if kind == 'highpass':
        return 1j*x/(1+1j*x)
    raise ValueError('kind must be lowpass or highpass')


def bode_data(frequencies, cutoff, kind='lowpass'):
    """Return (frequency_hz, gain_db, phase_deg) for each frequency."""
    rows = []
    for f in frequencies:
        h = response(f, cutoff, kind)
        rows.append((float(f), 20*math.log10(abs(h)) if h else -math.inf,
                     math.degrees(cmath.phase(h)) if h else math.nan))
    return rows


def export_bode_csv(path, frequencies, cutoff, kind='lowpass'):
    """Write Bode samples to a CSV file."""
    rows = bode_data(frequencies, cutoff, kind)
    with open(path, 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['frequency_hz', 'gain_db', 'phase_deg'])
        writer.writerows(rows)


def plot_bode(frequencies, cutoff, kind='lowpass', *, save_to=None):
    """Create a two-panel matplotlib figure; install kavolta[plot]."""
    import matplotlib.pyplot as plt
    rows = bode_data(frequencies, cutoff, kind)
    if not rows or any(row[0] <= 0 for row in rows):
        raise ValueError('Plot requires positive frequencies')
    f, gain, phase = zip(*rows)
    fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True, constrained_layout=True)
    ax1.semilogx(f, gain); ax1.set_ylabel('Gain (dB)')
    ax2.semilogx(f, phase); ax2.set_ylabel('Phase (deg)'); ax2.set_xlabel('Frequency (Hz)')
    for ax in (ax1, ax2):
        ax.grid(True, which='both', alpha=.3)
    if save_to is not None:
        fig.savefig(save_to, dpi=150)
    return fig


def second_order_response(frequency, center, quality, kind='notch', *, gain=1):
    """Normalized second-order lowpass, highpass, bandpass or notch H(jw).

    center is natural frequency in Hz; for notch it is the notch frequency.
    Bandpass peak and notch passband are normalized to gain.
    """
    x = _real(frequency,'frequency',nonnegative=True)/_real(center,'center',positive=True)
    q = _real(quality,'quality factor',positive=True)
    g = _real(gain,'gain')
    d = complex(1-x*x,x/q)
    numerators = {'lowpass':1,'highpass':-x*x,'bandpass':1j*x/q,'notch':1-x*x}
    if kind not in numerators: raise ValueError('Invalid second-order filter kind')
    return g*numerators[kind]/d


def second_order_bode(frequencies, center, quality, kind='notch', *, gain=1):
    """Return (frequency_hz, gain_db, phase_deg) rows for a second-order filter."""
    rows = []
    for f in frequencies:
        h = second_order_response(f,center,quality,kind,gain=gain)
        rows.append((float(f),20*math.log10(abs(h)) if h else -math.inf,
                     math.degrees(cmath.phase(h)) if h else math.nan))
    return rows
