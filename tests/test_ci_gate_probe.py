"""DEC-013 synthetic regression test for the CI gate exercise."""
import unittest
from label_normalizer import normalize_label

class CIGateProbe(unittest.TestCase):
    def test_synthetic_label(self):
        self.assertEqual(normalize_label('  Ｔｅｓｔ  '), 'test')
