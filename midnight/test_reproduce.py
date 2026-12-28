"""Run with python3 -B -m unittest -v from this directory."""
from datetime import date
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import reproduce as r


def values(*xs):
    return {i: Decimal(str(x)) for i, x in enumerate(xs) if x is not None}


class Arithmetic(unittest.TestCase):
    def test_primary_coverage_rule_is_independent(self):
        first = values(0, 4, 9)
        self.assertEqual(r.compare(first, values(0, 1))[0], "excluded")
        self.assertEqual(r.compare(first, values(2, None, 1, 0))[:2], ("changed", 2))

    def test_no_starting_minimum_has_a_later_price(self):
        a = r.compare(values(0, 0, 4), values(None, None, 0, 2, 4))
        self.assertEqual(a, ("missing", None, Fraction(2, 3), True))

    def test_minimum_sets_overlap(self):
        a = r.compare(values(0, 0, 4), values(6, 0, 0))
        self.assertEqual(a, ("same", 0, Fraction(1), True))

    def test_only_one_initial_minimum_has_a_later_price(self):
        a = r.compare(values(0, 0, 3), values(None, 4, 0, 7))
        self.assertEqual(a, ("changed", 4, Fraction(2, 3), True))

    def test_lower_quote_from_a_new_contract(self):
        a = r.compare(values(0, 7, 11), values(2, 3, 5, 0))
        self.assertEqual(a, ("changed", 2, Fraction(0), False))

    def test_rebase_after_restricting_contracts(self):
        a = r.compare(values(3, 5, 7), values(201, 100, 400))
        self.assertEqual(a, ("changed", 100, Fraction(1, 3), False))

    def test_thresholds_are_strict_and_unpriced_excluded_from_medians(self):
        rows = [r.compare(values(0, 1, 2), values(i, 0, 90)) for i in [0, 1, 10, 50, 51]]
        rows.append(r.compare(values(0, 1, 2), values(None, 2, 0, 8)))
        s = r.summary(dict(enumerate(rows)))
        self.assertEqual([s[k] for k in ("over_1", "over_10", "over_50")], [3, 2, 1])
        self.assertEqual([s["median_bp"], s["changed_median_bp"]], [10, 30])
        self.assertEqual(s["priced"], 5)


class Study(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = r.load()
        cls.main = r.results(cls.data)

    def test_bytes(self):
        with TemporaryDirectory() as d:
            copy = Path(d) / r.FILE.name
            copy.write_bytes(r.FILE.read_bytes() + b"\n")
            with self.assertRaises(ValueError):
                r.load(copy)

    def test_coverage_counts_unique_hours(self):
        c = r.coverage(self.data)
        self.assertEqual([c[s, "possible"] for s in r.SIZES], [1386] * 3)
        self.assertEqual([c[s, "observed"] for s in r.SIZES], [1362, 1341, 1240])

    def test_headline(self):
        s = r.summary(self.main)
        self.assertEqual([s[k] for k in ("assessed", "same", "changed", "missing", "ties")],
                         [69, 26, 43, 0, 0])
        self.assertEqual([s[k] for k in ("over_1", "over_10", "over_50")], [41, 10, 3])
        self.assertEqual(s["median_bp"], Decimal("2.39225277"))
        self.assertEqual(s["changed_median_bp"], Decimal("4.57014895"))
        self.assertEqual(self.main[date(2026, 12, 9), "MSFT"][0], "excluded")

    def test_missing_is_separate_at_larger_amounts(self):
        for size, counts in [(10000, [31, 36, 3, 13]), (100000, [39, 29, 2, 20])]:
            s = r.summary(r.results(self.data, size))
            self.assertEqual([s[k] for k in ("same", "changed", "missing", "over_10")], counts)

    def test_a_match_at_midnight_need_not_be_continuous(self):
        one = r.results(self.data, hour=1)
        self.assertEqual(sum(one[k][0] == "changed" and x[0] == "same"
                             for k, x in self.main.items()), 12)

    def test_same_total_different_cases(self):
        strict = r.results(self.data, panel="any_cross")
        differences = {k: (v[0], strict[k][0]) for k, v in self.main.items() if v[0] != strict[k][0]}
        self.assertEqual(differences, {
            (date(2026, 12, 10), "NVDA"): ("changed", "same"),
            (date(2026, 12, 17), "NVDA"): ("same", "changed"),
        })
        self.assertEqual(r.summary(strict)["over_10"], 11)

    def test_fixing_coverage(self):
        for panel, counts in [("both", [26, 69]), ("four", [26, 68]), ("six", [21, 52]),
                              ("all_sizes", [25, 68])]:
            s = r.summary(r.results(self.data, panel=panel))
            self.assertEqual([s["same"], s["assessed"]], counts)

    def test_every_combination(self):
        for p in r.PANELS:
            for size in r.SIZES:
                for h in (1, 2, 3):
                    s = r.summary(r.results(self.data, size, h, p))
                    self.assertEqual(s["priced"] + s["missing"] + s["excluded"], 70)
                    self.assertEqual(s["same"] + s["changed"], s["priced"])
                    self.assertLessEqual(s["over_10"], s["changed"])
                    self.assertLessEqual(s["over_50"], s["over_10"])


if __name__ == "__main__":
    unittest.main()
