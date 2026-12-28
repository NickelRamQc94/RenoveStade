#!/usr/bin/env python3
"""Check completeness and traceability of a pre-feasibility intake."""

import argparse
import json
import math
import re
from pathlib import Path


FIELD_RULES = {
    "decision_question": {"author_brief", "official_record"},
    "owner_and_operator": {"official_record"},
    "study_boundary_and_survey": {"survey", "official_record"},
    "existing_condition_records": {"professional_report", "official_record"},
    "structural_configuration_and_loads": {"professional_report", "as_built_record"},
    "foundation_configuration": {"professional_report", "as_built_record"},
    "geotechnical_profile_and_groundwater": {"geotechnical_report", "test_report"},
    "hazardous_materials_inventory": {"hazardous_materials_report"},
    "utilities_rights_and_access": {"utility_record", "survey", "official_record"},
    "applicable_code_basis": {"professional_report", "official_record"},
    "occupancy_and_operational_program": {"owner_program", "official_record"},
    "fire_egress_and_accessibility": {"professional_report", "official_record"},
    "public_realm_circulation": {
        "professional_report",
        "official_record",
        "survey",
        "owner_program",
    },
    "site_climate_and_design_actions": {"professional_report", "official_record"},
    "alternatives_and_reference_case": {"author_brief", "professional_report"},
    "envelope_and_materials_performance": {
        "test_report",
        "manufacturer_data",
        "professional_report",
    },
    "energy_and_utility_baseline": {"utility_record", "energy_audit"},
    "capital_operating_and_lifecycle_cost": {"independent_estimate", "professional_report"},
    "schedule_and_live_site_constraints": {"official_record", "owner_program"},
    "permits_consultation_and_rights": {"official_record", "consultation_record"},
}

SOURCE_TYPES = set().union(*FIELD_RULES.values())
ISO_DATE = re.compile(r"^\d{4}-\d{2}(-\d{2})?$")


def _nonempty(value):
    return value is not None and value != "" and value != [] and value != {}


def evaluate(data):
    if not isinstance(data, dict):
        raise ValueError("intake must be a JSON object")
    fields = data.get("fields")
    sources = data.get("sources")
    if not isinstance(fields, dict):
        raise ValueError("'fields' must be an object")
    if not isinstance(sources, list):
        raise ValueError("'sources' must be a list")

    source_by_id = {}
    source_errors = []
    for index, source in enumerate(sources):
        label = f"sources[{index}]"
        if not isinstance(source, dict):
            source_errors.append(f"{label}: must be an object")
            continue
        source_id = source.get("id")
        if not isinstance(source_id, str) or not source_id:
            source_errors.append(f"{label}: non-empty id required")
            continue
        if source_id in source_by_id:
            source_errors.append(f"{label}: duplicate source id {source_id!r}")
            continue
        source_by_id[source_id] = source
        for key in ("title", "issuer", "date", "locator"):
            if not isinstance(source.get(key), str) or not source[key].strip():
                source_errors.append(f"{source_id}: {key} is required")
        if isinstance(source.get("date"), str) and not ISO_DATE.fullmatch(source["date"]):
            source_errors.append(f"{source_id}: date must use YYYY-MM or YYYY-MM-DD")
        if source.get("type") not in SOURCE_TYPES:
            source_errors.append(f"{source_id}: unsupported source type {source.get('type')!r}")

    unknown_fields = sorted(set(fields) - set(FIELD_RULES))
    missing_schema_fields = sorted(set(FIELD_RULES) - set(fields))
    blockers = list(source_errors)
    if unknown_fields:
        blockers.append("Unknown fields: " + ", ".join(unknown_fields))
    if missing_schema_fields:
        blockers.append("Missing required fields: " + ", ".join(missing_schema_fields))

    completed = []
    field_errors = []
    for field_id, allowed_types in FIELD_RULES.items():
        entry = fields.get(field_id)
        if not isinstance(entry, dict):
            field_errors.append(f"{field_id}: field entry must be an object")
            continue
        value = entry.get("value")
        refs = entry.get("source_refs")
        if not _nonempty(value):
            field_errors.append(f"{field_id}: value is missing")
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            if not math.isfinite(value):
                field_errors.append(f"{field_id}: numeric value must be finite")
            unit = entry.get("unit")
            if not isinstance(unit, str) or not unit.strip():
                field_errors.append(f"{field_id}: numeric value requires an explicit unit")
        if not isinstance(refs, list) or not refs:
            field_errors.append(f"{field_id}: at least one source_ref is required")
            continue
        valid_ref = False
        for source_ref in refs:
            if not isinstance(source_ref, str) or not source_ref:
                field_errors.append(f"{field_id}: source_refs must contain non-empty strings")
                continue
            source = source_by_id.get(source_ref)
            if source is None:
                field_errors.append(f"{field_id}: unknown source_ref {source_ref!r}")
            elif source.get("type") not in allowed_types:
                field_errors.append(
                    f"{field_id}: source {source_ref!r} type {source.get('type')!r} "
                    f"is not suitable; expected one of {', '.join(sorted(allowed_types))}"
                )
            else:
                valid_ref = True
        if _nonempty(value) and valid_ref:
            completed.append(field_id)

    blockers.extend(field_errors)
    total = len(FIELD_RULES)
    return {
        "project": data.get("project", "Unnamed project"),
        "completed_fields": len(completed),
        "total_fields": total,
        "percent_documented": round(len(completed) * 100 / total),
        "missing_or_invalid": field_errors + source_errors,
        "blockers": blockers,
        "ready_for_external_pre_feasibility_screening": not blockers,
        "decision": (
            "PACKAGE_COMPLETE_FOR_EXTERNAL_SCREENING"
            if not blockers
            else "INCOMPLETE"
        ),
        "notice": (
            "This checks form completeness and source-type references only. It does not "
            "authenticate documents, validate measurements, approve a concept, establish "
            "feasibility, or replace review by qualified professionals and authorities."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "intake",
        nargs="?",
        type=Path,
        default=Path("study/evaluation-intake.template.json"),
        help="intake JSON (default: blank template)",
    )
    parser.add_argument("--json", action="store_true", help="print machine-readable JSON")
    args = parser.parse_args()
    try:
        data = json.loads(args.intake.read_text(encoding="utf-8"))
        report = evaluate(data)
    except (OSError, json.JSONDecodeError, ValueError) as error:
        parser.error(str(error))

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return

    print(
        f"{report['project']}: {report['completed_fields']}/{report['total_fields']} "
        f"fields documented ({report['percent_documented']}%)"
    )
    print(f"Decision: {report['decision']}")
    for blocker in report["blockers"]:
        print(f"- {blocker}")
    print(f"Limit: {report['notice']}")


if __name__ == "__main__":
    main()
