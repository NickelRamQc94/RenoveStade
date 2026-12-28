import copy
import unittest

from tools.evaluation_gate import FIELD_RULES, evaluate


def complete_intake():
    sources = []
    fields = {}
    for index, (field_id, accepted_types) in enumerate(FIELD_RULES.items()):
        source_id = f"source-{index}"
        sources.append(
            {
                "id": source_id,
                "title": f"Synthetic example for {field_id}",
                "issuer": "Test fixture only",
                "date": "2026-01",
                "locator": f"synthetic://{field_id}",
                "type": sorted(accepted_types)[0],
            }
        )
        fields[field_id] = {
            "value": f"Synthetic test value for {field_id}",
            "unit": None,
            "source_refs": [source_id],
        }
    return {
        "project": "Synthetic test fixture, not Stade data",
        "fields": fields,
        "sources": sources,
    }


class EvaluationGateTests(unittest.TestCase):
    def test_blank_template_is_not_ready_for_screening(self):
        from pathlib import Path
        import json

        template = Path("study/evaluation-intake.template.json")
        report = evaluate(json.loads(template.read_text(encoding="utf-8")))
        self.assertFalse(report["ready_for_external_pre_feasibility_screening"])
        self.assertEqual(report["completed_fields"], 0)

    def test_complete_referenced_intake_passes_completeness_gate_only(self):
        report = evaluate(complete_intake())
        self.assertTrue(report["ready_for_external_pre_feasibility_screening"])
        self.assertEqual(report["completed_fields"], len(FIELD_RULES))
        self.assertIn("does not authenticate", report["notice"])

    def test_missing_source_and_value_block_the_gate(self):
        data = complete_intake()
        data["fields"]["geotechnical_profile_and_groundwater"]["value"] = None
        data["fields"]["hazardous_materials_inventory"]["source_refs"] = ["missing"]
        report = evaluate(data)
        self.assertFalse(report["ready_for_external_pre_feasibility_screening"])
        self.assertTrue(any("value is missing" in item for item in report["blockers"]))
        self.assertTrue(any("unknown source_ref" in item for item in report["blockers"]))

    def test_wrong_evidence_type_is_rejected(self):
        data = complete_intake()
        data["fields"]["hazardous_materials_inventory"]["source_refs"] = ["source-0"]
        report = evaluate(data)
        self.assertFalse(report["ready_for_external_pre_feasibility_screening"])
        self.assertTrue(any("is not suitable" in item for item in report["blockers"]))

    def test_numeric_value_requires_unit(self):
        data = complete_intake()
        data["fields"]["site_climate_and_design_actions"]["value"] = 150
        data["fields"]["site_climate_and_design_actions"]["unit"] = None
        report = evaluate(data)
        self.assertFalse(report["ready_for_external_pre_feasibility_screening"])
        self.assertTrue(any("explicit unit" in item for item in report["blockers"]))

    def test_non_finite_numeric_value_is_rejected(self):
        data = complete_intake()
        data["fields"]["site_climate_and_design_actions"]["value"] = float("nan")
        data["fields"]["site_climate_and_design_actions"]["unit"] = "m/s"
        report = evaluate(data)
        self.assertFalse(report["ready_for_external_pre_feasibility_screening"])
        self.assertTrue(any("must be finite" in item for item in report["blockers"]))

    def test_invalid_or_duplicate_source_records_are_rejected(self):
        data = complete_intake()
        data["sources"][0]["date"] = "not-a-date"
        data["sources"].append(copy.deepcopy(data["sources"][0]))
        report = evaluate(data)
        self.assertFalse(report["ready_for_external_pre_feasibility_screening"])
        self.assertTrue(any("date must use" in item for item in report["blockers"]))
        self.assertTrue(any("duplicate source id" in item for item in report["blockers"]))


if __name__ == "__main__":
    unittest.main()
