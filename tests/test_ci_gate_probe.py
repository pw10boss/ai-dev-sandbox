"""DEC-013 synthetic test: deliberately fail, then correct before merge."""
import unittest
from label_normalizer import normalize_label

class CIGateProbe(unittest.TestCase):
    def test_synthetic_label(self):
        self.assertEqual(normalize_label('  Ｔｅｓｔ  '), 'deliberate-failure')
