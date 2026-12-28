import unittest

from tools.thermal_screen import calculate


def case_data():
    return {
        "case": "DEMONSTRATION_SYNTHETIQUE_NOT_STADE_DATA",
        "area_m2": 100,
        "heating_degree_days_K_day": 100,
        "surface_resistances_m2K_W": {"inside": 0.13, "outside": 0.04},
        "options": [
            {
                "id": "base",
                "layers": [{"thickness_m": 0.1, "conductivity_W_mK": 0.5}],
            },
            {
                "id": "insulated",
                "layers": [{"thickness_m": 0.05, "conductivity_W_mK": 0.04}],
            },
        ],
    }


class ThermalScreenTests(unittest.TestCase):
    def test_calculates_u_value_and_degree_day_transmission(self):
        report = calculate(case_data())
        baseline, improved = report["options"]

        expected_u = 1 / (0.13 + 0.1 / 0.5 + 0.04)
        self.assertAlmostEqual(baseline["u_value_W_m2K"], expected_u)
        self.assertAlmostEqual(
            baseline["transmission_heat_kwh_per_year"],
            expected_u * 100 * 100 * 24 / 1000,
        )
        self.assertLess(
            improved["transmission_heat_kwh_per_year"],
            baseline["transmission_heat_kwh_per_year"],
        )
        self.assertIn("Excludes", report["notice"])

    def test_rejects_project_numbers_without_source_register(self):
        data = case_data()
        data["case"] = "Olympic Stadium"
        with self.assertRaisesRegex(ValueError, "source_register"):
            calculate(data)

    def test_project_data_requires_provenance_for_each_input(self):
        data = case_data()
        data["case"] = "Olympic Stadium"
        data["source_register"] = [
            {"id": "survey", "reference": "survey-report.pdf"}
        ]
        data["input_sources"] = {
            "area_m2": "survey",
            "heating_degree_days_K_day": "survey",
            "surface_resistances_m2K_W": "survey",
        }
        with self.assertRaisesRegex(ValueError, "every layer needs a source_ref"):
            calculate(data)

    def test_rejects_non_finite_values(self):
        data = case_data()
        data["area_m2"] = float("nan")
        with self.assertRaisesRegex(ValueError, "area_m2 must be a positive number"):
            calculate(data)

    def test_rejects_nonphysical_layer_inputs(self):
        data = case_data()
        data["options"][0]["layers"][0]["conductivity_W_mK"] = 0
        with self.assertRaisesRegex(ValueError, "conductivity_W_mK"):
            calculate(data)

    def test_rejects_duplicate_option_ids(self):
        data = case_data()
        data["options"][1]["id"] = "base"
        with self.assertRaisesRegex(ValueError, "duplicate option id"):
            calculate(data)


if __name__ == "__main__":
    unittest.main()
