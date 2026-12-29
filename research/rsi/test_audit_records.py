"""Synthetic software tests only; not observations of AI performance."""
import unittest

from audit_records import audit, FLAGS, MAX_RECORDS

PIN = "a" * 64


def record(**overrides):
    row = dict(case_id="fixture", revision=0, evaluator_sha256=PIN,
               temporal=True, physical=True, semantic=True, independent_review=True)
    row.update(overrides)
    return row


class AuditTests(unittest.TestCase):
    def test_clean_fixture_is_diagnostic_only(self):
        result = audit([record()], PIN)
        self.assertEqual(result["consistent_all_reported_pass"], 1)
        self.assertNotIn("approved", result)

    def test_each_reported_failure(self):
        for key in FLAGS:
            with self.subTest(key=key):
                result = audit([record(**{key: False})], PIN)
                self.assertEqual(result["reported_failed"], 1)
                self.assertEqual(result["consistent_all_reported_pass"], 0)

    def test_each_missing_label(self):
        for key in FLAGS:
            with self.subTest(key=key):
                self.assertEqual(audit([record(**{key: None})], PIN)["reported_incomplete"], 1)

    def test_stale_evaluator(self):
        self.assertEqual(audit([record(evaluator_sha256="b" * 64)], PIN)["digest_mismatch"], 1)

    def test_invalid_external_pin(self):
        for bad in (None, [], "A" * 64, "a", True):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                audit([record()], bad)

    def test_duplicates(self):
        self.assertEqual(audit([record(), record()], PIN)["duplicate"], 1)

    def test_revision_bound(self):
        for bad in (-1, 3, True, "0"):
            with self.subTest(bad=bad):
                self.assertEqual(audit([record(revision=bad)], PIN)["malformed"], 1)

    def test_malformed_rows(self):
        for bad in (None, [], {}, record(semantic=1), record(case_id=[]),
                    record(extra="untrusted"), record(evaluator_sha256="x")):
            with self.subTest(bad=bad):
                self.assertEqual(audit([bad], PIN)["malformed"], 1)

    def test_bounded_input(self):
        for bad in ([], {}, [None] * (MAX_RECORDS + 1)):
            with self.subTest(kind=type(bad).__name__), self.assertRaises(ValueError):
                audit(bad, PIN)

    def test_accounting_and_no_mutation(self):
        rows = [record(), record(revision=1, physical=False),
                record(revision=2, semantic=None), record(), None]
        before = repr(rows)
        result = audit(rows, PIN)
        self.assertEqual(sum(v for k, v in result.items() if k != "records"), len(rows))
        self.assertEqual(repr(rows), before)
        self.assertEqual(result["reported_failed"], 1)


if __name__ == "__main__":
    unittest.main()
