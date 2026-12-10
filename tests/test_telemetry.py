"""Tests of the cost report (evaluation/telemetry.py). Run: python -m unittest discover tests"""
import datetime as dt
import os
import tempfile
import unittest

from evaluation.telemetry import energy_kwh


class Energy(unittest.TestCase):
    def test_constant_power_over_a_window(self):
        with tempfile.TemporaryDirectory() as t:
            p = os.path.join(t, 'g.csv')
            t0 = dt.datetime(2026, 11, 28, 0, 0, 0)
            with open(p, 'w') as f:
                f.write('timestamp, utilization.gpu [%], utilization.memory [%], power.draw [W]\n')
                for i in range(0, 3600 * 12, 15):
                    f.write(f'{(t0 + dt.timedelta(seconds=i)).strftime("%Y/%m/%d %H:%M:%S.000")}, 90 %, 0 %, 100.00 W\n')
            self.assertAlmostEqual(energy_kwh(p, t0, t0 + dt.timedelta(hours=1)), 0.1, places=3)
            # two one-hour sessions ten hours apart: 0.2 kWh, not the 1.1 kWh of the span between them
            two = energy_kwh(p, t0, t0 + dt.timedelta(hours=1)) + \
                energy_kwh(p, t0 + dt.timedelta(hours=11), t0 + dt.timedelta(hours=12) - dt.timedelta(seconds=15))
            self.assertAlmostEqual(two, 0.2, places=2)


if __name__ == '__main__':
    unittest.main()
