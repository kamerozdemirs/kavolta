"""Summarize a recorded band-stop laboratory frequency sweep."""
import argparse
import csv
import math
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-vpp", type=float, default=1.0)
    parser.add_argument("--plot", action="store_true")
    args = parser.parse_args()
    if not math.isfinite(args.input_vpp) or args.input_vpp <= 0:
        parser.error("Input amplitude must be finite and positive")
    with Path(__file__).with_suffix(".csv").open() as file:
        rows = [(float(r["frequency_hz"]), float(r["output_vpp"]))
                for r in csv.DictReader(file)]
    frequency, output = min(rows, key=lambda row: row[1])
    print(f"Lowest recorded output: {output:.3f} Vpp at {frequency / 1000:g} kHz")
    print(f"Gain at sampled minimum: {20 * math.log10(output / args.input_vpp):.2f} dB")
    if args.plot:
        import matplotlib.pyplot as plt
        plt.semilogx([f for f, _ in rows],
                     [20 * math.log10(v / args.input_vpp) for _, v in rows], "o-")
        plt.xlabel("Frequency (Hz)")
        plt.ylabel("Measured gain (dB)")
        plt.grid(True, which="both", alpha=.3)
        plt.tight_layout()
        plt.show()


if __name__ == "__main__":
    main()
