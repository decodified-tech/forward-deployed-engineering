import unittest

from lab import lookup, POLICIES


class LookupTests(unittest.TestCase):
    def test_same_title_different_organizations(self):
        self.assertEqual(lookup("south", "standard refund", 1), "S1")
        self.assertEqual(lookup("north", "standard refund", 1), "N1")

    def test_unknown_organization(self):
        self.assertIsNone(lookup("unknown", "gift card", 1))

    def test_revocation(self):
        revoked = [(*row[:2], False, *row[3:]) for row in POLICIES]
        self.assertIsNone(lookup("north", "gift card", 1, revoked))

    def test_tie(self):
        self.assertIsNone(lookup("north", "gift card standard refund", 1))

    def test_strict_threshold(self):
        self.assertIsNone(lookup("north", "subscription refund", 2))

    def test_case_and_punctuation(self):
        self.assertEqual(lookup("north", "Gift CARD?", 2), "N2")
