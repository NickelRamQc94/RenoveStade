import unittest

from tools.readiness import evaluate


class ReadinessTests(unittest.TestCase):
    def test_only_accepted_evidence_counts_as_progress(self):
        report = evaluate(
            {
                "project": "example",
                "criteria": [
                    {"id": "a", "title": "First", "status": "accepted", "evidence": "report.pdf"},
                    {"id": "b", "title": "Second", "status": "in_progress", "evidence": ""},
                ],
            }
        )

        self.assertEqual(report["accepted"], 1)
        self.assertEqual(report["percent"], 50)
        self.assertEqual([item["id"] for item in report["open"]], ["b"])

    def test_accepted_criterion_requires_evidence_reference(self):
        with self.assertRaisesRegex(ValueError, "require an evidence reference"):
            evaluate(
                {
                    "criteria": [
                        {"id": "a", "title": "First", "status": "accepted", "evidence": " "}
                    ]
                }
            )

    def test_duplicate_ids_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate criterion id"):
            evaluate(
                {
                    "criteria": [
                        {"id": "a", "title": "First", "status": "not_started"},
                        {"id": "a", "title": "Duplicate", "status": "not_started"},
                    ]
                }
            )


if __name__ == "__main__":
    unittest.main()
