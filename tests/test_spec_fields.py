"""Tests of the spec field reader (viewsmith/spec_fields.py)."""
import unittest

from viewsmith.spec_fields import connectors


class ConnectorsDirection(unittest.TestCase):
    CASES = {  # value: (two_headed, merge_reverse, no_heads)
        'uni': (False, False, False), 'bi': (True, True, False), ' bi ': (True, True, False),
        'uni, bi': (False, True, False), 'uni, bi, bus': (False, True, False), 'no': (False, False, True),
        'uni, no': (False, False, False), 'NA': (False, False, False), '': (False, False, False),
        'bus, no': (False, False, False),
    }

    def test_values(self):
        for v, want in self.CASES.items():
            c = connectors({'Connectors Direction': v})
            self.assertEqual((c['two_headed'], c['merge_reverse'], c['no_heads']), want, v)

    def test_missing_field(self):
        self.assertEqual(connectors({}), {'two_headed': False, 'merge_reverse': False, 'no_heads': False})


if __name__ == '__main__':
    unittest.main()
