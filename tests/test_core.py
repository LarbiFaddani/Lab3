from __future__ import annotations
from copy import deepcopy
from pathlib import Path
import unittest
from src.core import assert_valid, check_flow, load_flow, source_total
from src.audit import ROOT, REAL, audit_research, missing_report_rows


class TestPrisma(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.example = load_flow(ROOT / "data/example/lab7_1000.json")
        cls.challenge = load_flow(ROOT / "data/example/defi_850.json")
        cls.real = load_flow(ROOT / "data/real/slr_provisoire.json")

    def test_identification_example(self):
        self.assertEqual(source_total(ROOT / "data/example/identification_bases.csv"), 1000)

    def test_identification_research(self):
        self.assertEqual(source_total(ROOT / "data/real/identification_bases.csv"), 14311)

    def test_example_complete_arithmetic(self):
        self.assertTrue(all(r["statut"] == "OK" for r in assert_valid(self.example, require_complete=True)))
        self.assertEqual(self.example["reports_included"], 60)

    def test_challenge_other_removals_are_explicit(self):
        self.assertEqual(self.challenge["other_removed_before_screening"], 200)
        self.assertEqual(self.challenge["reports_included"], 235)
        self.assertTrue(all(r["statut"] == "OK" for r in assert_valid(self.challenge, require_complete=True)))
        self.assertIsNone(self.challenge["studies_included"])

    def test_inconsistent_example_detected(self):
        wrong = deepcopy(self.example)
        wrong["records_screened"] = 800
        with self.assertRaises(ValueError):
            assert_valid(wrong, require_complete=True)

    def test_partial_research_not_falsely_final(self):
        checks = assert_valid(self.real)
        self.assertEqual(checks[0]["statut"], "OK")
        self.assertTrue(any(r["statut"] == "NON_VERIFIABLE" for r in checks))
        with self.assertRaises(ValueError):
            assert_valid(self.real, require_complete=True)

    def test_studies_cannot_exceed_reports(self):
        broken = deepcopy(self.example)
        broken["studies_included"] = 61
        self.assertTrue(any(r["statut"] == "ERREUR" for r in check_flow(broken)))

    def test_invalid_negative_count_rejected(self):
        import json, tempfile
        broken = deepcopy(self.example)
        broken["identified"] = -1
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "bad.json"
            p.write_text(json.dumps(broken), encoding="utf-8")
            with self.assertRaises(ValueError):
                load_flow(p)

    def test_real_archive_reconciles(self):
        data = audit_research()
        self.assertEqual(data["not_retrieved_in_batch"], 1371)
        self.assertEqual(data["report_decisions"], {"Inclure": 285, "Exclure": 16})
        self.assertTrue(data["exclusions_match"])

    def test_non_retrieved_registry_ids(self):
        missing = missing_report_rows()
        self.assertEqual(len(missing), 1371)
        self.assertEqual(len({r["ID"] for r in missing}), 1371)


if __name__ == "__main__":
    unittest.main()
