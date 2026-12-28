import unittest

from label_normalizer import normalize_label


class NormalizeLabelTests(unittest.TestCase):
    def test_normalizes_compatibility_characters(self):
        self.assertEqual(normalize_label("Ｔｅａｍ ① ﬂag"), "team 1 flag")

    def test_composes_combining_characters(self):
        self.assertEqual(normalize_label("Cafe\u0301"), "café")

    def test_normalizes_before_casefolding(self):
        self.assertEqual(normalize_label("ᴬ"), "a")

    def test_trims_and_collapses_unicode_whitespace(self):
        self.assertEqual(normalize_label("\t Alpha\n\u2003Beta\u00a0\r "), "alpha beta")

    def test_casefolds_unicode(self):
        self.assertEqual(normalize_label("Straße"), "strasse")

    def test_accepts_empty_string(self):
        self.assertEqual(normalize_label(""), "")

    def test_converts_whitespace_only_to_empty_string(self):
        self.assertEqual(normalize_label(" \t\u3000"), "")

    def test_rejects_non_strings(self):
        for value in (None, 42, b"label", ["label"]):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    normalize_label(value)
