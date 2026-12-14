import math
import unittest
import kavolta as kv


class NetworkTests(unittest.TestCase):
    def setUp(self): self.r = [('in','out',1000),('out','0',2000)]
    def test_divider(self): self.assertAlmostEqual(kv.solve_dc(self.r,{'in':12})['out'],8)
    def test_current(self): self.assertAlmostEqual(kv.solve_dc([('a','0',1000)],current_sources=[('0','a',.002)])['a'],2)
    def test_two_nodes(self):
        v=kv.solve_dc([('in','a',1000),('a','b',1000),('b','0',1000)],{'in':9})
        self.assertAlmostEqual(v['a'],6); self.assertAlmostEqual(v['b'],3)
    def test_floating(self):
        with self.assertRaises(ValueError): kv.solve_dc([('a','b',1000)])
    def test_ground(self):
        with self.assertRaises(ValueError): kv.solve_dc([],{'0':1})
    def test_bad_resistance(self):
        with self.assertRaises(ValueError): kv.solve_dc([('a','0',0)])
    def test_equivalent(self):
        result=kv.thevenin(self.r,'out',fixed_voltages={'in':12})
        self.assertAlmostEqual(result['voltage_v'],8)
        self.assertAlmostEqual(result['resistance_ohm'],2000/3)
        self.assertAlmostEqual(result['norton_current_a'],.012)
    def test_current_source_equivalent(self):
        result=kv.thevenin([('a','0',200)],'a',current_sources=[('0','a',.03)])
        self.assertAlmostEqual(result['voltage_v'],6); self.assertAlmostEqual(result['resistance_ohm'],200)
    def test_two_terminal(self):
        result=kv.thevenin([('a','0',100),('b','0',200)],'a','b')
        self.assertAlmostEqual(result['resistance_ohm'],300)
    def test_ideal_voltage(self):
        self.assertIsNone(kv.thevenin([],'a',fixed_voltages={'a':5})['norton_current_a'])


class DesignTests(unittest.TestCase):
    def test_divider(self): self.assertAlmostEqual(kv.voltage_divider(12,1000,2000),8)
    def test_loaded(self): self.assertAlmostEqual(kv.voltage_divider(12,1000,2000,load=2000),6)
    def test_opamp(self):
        self.assertEqual(kv.opamp_gain(1000,10000),-10)
        self.assertEqual(kv.opamp_gain(1000,10000,kind='noninverting'),11)
    def test_power(self): self.assertEqual(kv.maximum_power_transfer(12,6),{'load_ohm':6,'power_w':6})
    def test_rlc(self):
        m=kv.series_rlc_metrics(100,.01,1e-8)
        self.assertAlmostEqual(m['upper_hz']-m['lower_hz'],m['bandwidth_hz'])
        self.assertAlmostEqual(m['upper_hz']*m['lower_hz'],m['resonance_hz']**2,places=5)
        for f in (m['lower_hz'],m['upper_hz']):
            self.assertAlmostEqual(abs(kv.series_rlc_impedance(f,100,.01,1e-8)),100*math.sqrt(2))
    def test_error(self): self.assertAlmostEqual(kv.percent_error(98.9,100),1.1)
    def test_invalid(self):
        with self.assertRaises(ValueError): kv.percent_error(1,0)
        with self.assertRaises(ValueError): kv.opamp_gain(0,100)
        with self.assertRaises(ValueError): kv.maximum_power_transfer(1,0)
    def test_notch(self):
        self.assertEqual(kv.second_order_response(50000,50000,2),0)
        self.assertEqual(kv.second_order_response(0,50000,2,gain=2),2)
    def test_bandpass(self): self.assertAlmostEqual(abs(kv.second_order_response(100,100,4,'bandpass')),1)
    def test_lowpass(self): self.assertAlmostEqual(abs(kv.second_order_response(100,100,1/math.sqrt(2),'lowpass')),1/math.sqrt(2))
    def test_bode(self):
        _,db,phase=kv.second_order_bode([100],100,1)[0]
        self.assertEqual(db,-math.inf); self.assertTrue(math.isnan(phase))
    def test_filter_invalid(self):
        with self.assertRaises(ValueError): kv.second_order_response(100,100,0)
        with self.assertRaises(ValueError): kv.second_order_response(100,100,1,'unknown')
