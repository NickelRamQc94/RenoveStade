#!/usr/bin/env python3
"""Report evidence-register progress; this is not an engineering certification."""

import argparse
import json
from pathlib import Path


VALID_STATUSES = {"not_started", "in_progress", "accepted"}


def evaluate(data):
    criteria = data.get("criteria")
    if not isinstance(criteria, list) or not criteria:
        raise ValueError("'criteria' must be a non-empty list")

    accepted = []
    open_items = []
    seen_ids = set()
    for item in criteria:
        if not isinstance(item, dict):
            raise ValueError("each criterion must be an object")
        item_id = item.get("id")
        title = item.get("title")
        status = item.get("status")
        evidence = item.get("evidence", "")
        if not isinstance(item_id, str) or not item_id:
            raise ValueError("each criterion needs a non-empty id")
        if item_id in seen_ids:
            raise ValueError(f"duplicate criterion id: {item_id}")
        seen_ids.add(item_id)
        if not isinstance(title, str) or not title:
            raise ValueError(f"{item_id}: title must be a non-empty string")
        if status not in VALID_STATUSES:
            raise ValueError(f"{item_id}: invalid status {status!r}")
        if not isinstance(evidence, str):
            raise ValueError(f"{item_id}: evidence must be a string")
        if status == "accepted" and not evidence.strip():
            raise ValueError(f"{item_id}: accepted criteria require an evidence reference")
        if status == "accepted":
            accepted.append(item_id)
        else:
            open_items.append({"id": item_id, "title": title, "status": status})

    total = len(criteria)
    return {
        "project": data.get("project", "Unnamed project"),
        "accepted": len(accepted),
        "total": total,
        "percent": round(len(accepted) * 100 / total),
        "open": open_items,
        "notice": "Progress measures documented evidence only; it does not certify engineering safety or compliance.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "register",
        nargs="?",
        type=Path,
        default=Path("study/readiness.json"),
        help="path to the evidence register (default: study/readiness.json)",
    )
    parser.add_argument("--json", action="store_true", help="print machine-readable JSON")
    args = parser.parse_args()

    try:
        data = json.loads(args.register.read_text(encoding="utf-8"))
        report = evaluate(data)
    except (OSError, json.JSONDecodeError, ValueError) as error:
        parser.error(str(error))

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return

    print(f"{report['project']}: {report['accepted']}/{report['total']} criteria accepted ({report['percent']}%)")
    for item in report["open"]:
        print(f"- [{item['status']}] {item['id']}: {item['title']}")
    print(f"Note: {report['notice']}")


if __name__ == "__main__":
    main()
