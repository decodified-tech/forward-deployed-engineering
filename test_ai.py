import unittest
from ai import route, search


class LanguageTests(unittest.TestCase):
    def test_routing(self):
        self.assertEqual(route("charged twice"), "billing")
        self.assertEqual(route("late parcel"), "shipping")

    def test_review(self):
        self.assertEqual(route("???"), "review")
        self.assertEqual(route("a b", [("x", "a"), ("y", "b")]), "review")

    def test_filter(self):
        self.assertEqual(search("rain cover")[0][1], "30L")
        self.assertEqual(search("rain cover", "20L"), [])

    def test_no_evidence(self):
        self.assertEqual(search("pack"), [])
        self.assertEqual(search("unseen"), [])
