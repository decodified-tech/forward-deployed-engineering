import unittest
from workshop import counts, latest, EVENTS, UPDATES


class WorkshopTests(unittest.TestCase):
    def test_event_grain(self):
        self.assertEqual(counts(EVENTS), (3, 2))
        self.assertEqual(counts(EVENTS + [(7, "again")]), (4, 2))

    def test_no_matches(self):
        self.assertEqual(counts([]), (0, 0))

    def test_replay(self):
        self.assertEqual(latest(UPDATES * 2), {"A": (2, "paid")})

    def test_separate_invoices(self):
        self.assertEqual(latest(UPDATES + [("B", 1, "open"), ("A", 3, "void")]),
                         {"A": (3, "void"), "B": (1, "open")})
