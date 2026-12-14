import csv
import math
import tempfile
import unittest
from pathlib import Path
import kavolta as kv


class CircuitTests(unittest.TestCase):
    def test_ohm_voltage(self): self.assertAlmostEqual(kv.ohms_law(current=.02, resistance=1000), 20)
    def test_ohm_current(self): self.assertAlmostEqual(kv.ohms_law(voltage=10, resistance=2000), .005)
    def test_ohm_resistance(self): self.assertAlmostEqual(kv.ohms_law(voltage=-5, current=-.01), 500)
    def test_series(self): self.assertEqual(kv.series_resistance(100, 220, 330), 650)
    def test_parallel(self): self.assertAlmostEqual(kv.parallel_resistance(100, 200), 200/3)
    def test_short(self): self.assertEqual(kv.parallel_resistance(100, 0), 0)
    def test_resonance(self): self.assertAlmostEqual(kv.resonance_frequency(.01, 1e-8), 15915.494309189534)
    def test_impedance(self):
        f = kv.resonance_frequency(.01, 1e-8)
        self.assertAlmostEqual(abs(kv.series_rlc_impedance(f, 330, .01, 1e-8)-330), 0, places=8)
    def test_phasor(self):
        mag, angle = kv.polar(kv.phasor(5, -30))
        self.assertAlmostEqual(mag, 5); self.assertAlmostEqual(angle, -30)
    def test_power(self):
        p = kv.ac_power(100, kv.phasor(2, -60))
        self.assertAlmostEqual(p['active_w'], 100)
        self.assertAlmostEqual(p['reactive_var'], 100*math.sqrt(3))
        self.assertAlmostEqual(p['power_factor'], .5)
    def test_zero_power(self): self.assertIsNone(kv.ac_power(0, 0)['power_factor'])
    def test_invalid(self):
        for fn in [lambda: kv.ohms_law(voltage=1), lambda: kv.ohms_law(voltage=1,resistance=0), lambda: kv.series_resistance(), lambda: kv.parallel_resistance(0,-1), lambda: kv.resonance_frequency(0,1), lambda: kv.phasor(1,float('nan'))]:
            with self.subTest(fn=fn), self.assertRaises(ValueError): fn()


class FilterTests(unittest.TestCase):
    def test_rc(self): self.assertAlmostEqual(kv.rc_cutoff(1000, 1e-6), 159.15494309189535)
    def test_rl(self): self.assertAlmostEqual(kv.rl_cutoff(100, .01), 1591.5494309189535)
    def test_cutoff(self):
        for kind, phase in [('lowpass', -45), ('highpass', 45)]:
            _, db, deg = kv.bode_data([100], 100, kind)[0]
            self.assertAlmostEqual(db, -3.01029995664); self.assertAlmostEqual(deg, phase)
    def test_dc(self):
        self.assertEqual(kv.response(0, 100), 1)
        _, db, phase = kv.bode_data([0], 100, 'highpass')[0]
        self.assertEqual(db, -math.inf); self.assertTrue(math.isnan(phase))
    def test_invalid(self):
        with self.assertRaises(ValueError): kv.response(1, 1, 'bandpass')
        with self.assertRaises(ValueError): kv.response(-1, 1)
    def test_csv(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)/'bode.csv'; kv.export_bode_csv(path, [10,100],100)
            with path.open() as f: rows = list(csv.reader(f))
            self.assertEqual(rows[0], ['frequency_hz','gain_db','phase_deg']); self.assertEqual(len(rows),3)
    def test_plot(self):
        try: import matplotlib
        except ImportError: self.skipTest('Optional matplotlib not installed')
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)/'bode.png'; fig = kv.plot_bode([10,100,1000],100,save_to=path)
            self.assertGreater(path.stat().st_size, 0); self.assertEqual(len(fig.axes),2); plt.close(fig)


if __name__ == '__main__': unittest.main()
