"""Command-line interface for common calculations."""
import argparse
from . import ohms_law, resonance_frequency, rc_cutoff, rl_cutoff


def main():
    parser = argparse.ArgumentParser(description='Kavolta electrical calculations (SI units)')
    sub = parser.add_subparsers(dest='command', required=True)
    ohm = sub.add_parser('ohm', help='Supply exactly two quantities')
    for key in ('voltage', 'current', 'resistance'):
        ohm.add_argument('--'+key, type=float)
    for name, args in [('resonance', ('inductance', 'capacitance')), ('rc', ('resistance', 'capacitance')), ('rl', ('resistance', 'inductance'))]:
        p = sub.add_parser(name)
        for arg in args:
            p.add_argument(arg, type=float)
    ns = vars(parser.parse_args())
    command = ns.pop('command')
    fn = {'ohm': ohms_law, 'resonance': resonance_frequency, 'rc': rc_cutoff, 'rl': rl_cutoff}[command]
    try:
        print(f'{fn(**ns):.12g}')
    except (ValueError, ZeroDivisionError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
