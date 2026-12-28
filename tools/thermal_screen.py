#!/usr/bin/env python3
"""Screen 1-D wall transmission heat loss; not a whole-building energy model."""

import argparse
import json
import math
from pathlib import Path


def _positive_number(value, label):
    if (
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        or not math.isfinite(value)
        or value <= 0
    ):
        raise ValueError(f"{label} must be a positive number")
    return float(value)


def _source_ids(data):
    if data.get("case") == "DEMONSTRATION_SYNTHETIQUE_NOT_STADE_DATA":
        return None

    sources = data.get("source_register")
    if not isinstance(sources, list) or not sources:
        raise ValueError("project inputs require a non-empty source_register")
    ids = set()
    for source in sources:
        if not isinstance(source, dict):
            raise ValueError("each source_register entry must be an object")
        source_id = source.get("id")
        if not isinstance(source_id, str) or not source_id:
            raise ValueError("each source_register entry needs a non-empty id")
        if not isinstance(source.get("reference"), str) or not source["reference"].strip():
            raise ValueError(f"{source_id}: source reference is required")
        if source_id in ids:
            raise ValueError(f"duplicate source id: {source_id}")
        ids.add(source_id)

    input_sources = data.get("input_sources")
    required_inputs = {
        "area_m2",
        "heating_degree_days_K_day",
        "surface_resistances_m2K_W",
    }
    if not isinstance(input_sources, dict):
        raise ValueError("project inputs require input_sources")
    for input_name in required_inputs:
        source_id = input_sources.get(input_name)
        if source_id not in ids:
            raise ValueError(f"{input_name}: source reference must match source_register")
    return ids


def calculate(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    source_ids = _source_ids(data)

    area = _positive_number(data.get("area_m2"), "area_m2")
    degree_days = _positive_number(
        data.get("heating_degree_days_K_day"), "heating_degree_days_K_day"
    )
    resistances = data.get("surface_resistances_m2K_W")
    if not isinstance(resistances, dict):
        raise ValueError("surface_resistances_m2K_W must be an object")
    inside = _positive_number(resistances.get("inside"), "inside surface resistance")
    outside = _positive_number(resistances.get("outside"), "outside surface resistance")

    options = data.get("options")
    if not isinstance(options, list) or len(options) < 1:
        raise ValueError("options must be a non-empty list")

    results = []
    seen_ids = set()
    for option in options:
        if not isinstance(option, dict):
            raise ValueError("each option must be an object")
        option_id = option.get("id")
        if not isinstance(option_id, str) or not option_id:
            raise ValueError("each option needs a non-empty id")
        if option_id in seen_ids:
            raise ValueError(f"duplicate option id: {option_id}")
        seen_ids.add(option_id)

        layers = option.get("layers")
        if not isinstance(layers, list) or not layers:
            raise ValueError(f"{option_id}: layers must be a non-empty list")

        total_resistance = inside + outside
        for layer in layers:
            if not isinstance(layer, dict):
                raise ValueError(f"{option_id}: each layer must be an object")
            if source_ids is not None and layer.get("source_ref") not in source_ids:
                raise ValueError(
                    f"{option_id}: every layer needs a source_ref in source_register"
                )
            thickness = _positive_number(layer.get("thickness_m"), "thickness_m")
            conductivity = _positive_number(
                layer.get("conductivity_W_mK"), "conductivity_W_mK"
            )
            total_resistance += thickness / conductivity

        u_value = 1.0 / total_resistance
        annual_transmission_kwh = u_value * area * degree_days * 24 / 1000
        results.append(
            {
                "id": option_id,
                "u_value_W_m2K": u_value,
                "transmission_heat_kwh_per_year": annual_transmission_kwh,
            }
        )

    reference = results[0]["transmission_heat_kwh_per_year"]
    for result in results:
        result["change_vs_first_option_percent"] = (
            (result["transmission_heat_kwh_per_year"] / reference - 1) * 100
            if reference
            else 0.0
        )

    return {
        "case": data.get("case", "user_supplied"),
        "area_m2": area,
        "heating_degree_days_K_day": degree_days,
        "options": results,
        "notice": (
            "One-dimensional steady-state transmission screening only. Excludes "
            "thermal bridges, air leakage, ventilation, solar/internal gains, "
            "moisture, HVAC efficiency, schedules, and whole-building operation. "
            "Not a design value, energy audit, code check, or certification."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON file containing documented inputs")
    parser.add_argument("--json", action="store_true", help="print machine-readable JSON")
    args = parser.parse_args()

    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        report = calculate(data)
    except (OSError, json.JSONDecodeError, ValueError) as error:
        parser.error(str(error))

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return

    print(f"Case: {report['case']}")
    print(f"Area: {report['area_m2']:g} m²; heating degree-days: {report['heating_degree_days_K_day']:g} K·day")
    for option in report["options"]:
        print(
            f"- {option['id']}: U={option['u_value_W_m2K']:.3f} W/(m²·K), "
            f"transmission={option['transmission_heat_kwh_per_year']:.1f} kWh/year, "
            f"change={option['change_vs_first_option_percent']:+.1f}% vs first option"
        )
    print(f"Limit: {report['notice']}")


if __name__ == "__main__":
    main()
