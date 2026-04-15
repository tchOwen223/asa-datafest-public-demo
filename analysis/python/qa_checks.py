#!/usr/bin/env python3
"""QA starter for DataFest.

Stdlib only and conservative by default.
"""

from __future__ import annotations

import csv
import json
import sys
from collections import defaultdict
from pathlib import Path


def read_rows(path: str | Path) -> list[dict[str, str]]:
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def is_blank(value: object) -> bool:
    return value is None or str(value).strip() == ""


def check_required_fields(rows: list[dict[str, str]], required_fields: list[str]) -> list[dict[str, object]]:
    if not rows:
        return [{"rule": "required_fields", "issue": "file has no rows"}]

    fields = set(rows[0].keys())
    issues = []
    for field in required_fields:
        if field not in fields:
            issues.append({"rule": "required_fields", "field": field, "issue": "missing required field"})
    return issues


def check_duplicate_keys(rows: list[dict[str, str]], key_fields: list[str]) -> list[dict[str, object]]:
    if not key_fields:
        return []

    seen: defaultdict[tuple[str, ...], list[int]] = defaultdict(list)
    for index, row in enumerate(rows, start=1):
        key = tuple(row.get(field, "") for field in key_fields)
        seen[key].append(index)

    issues = []
    for key, indexes in seen.items():
        if len(indexes) > 1:
            issues.append(
                {
                    "rule": "duplicate_keys",
                    "key_fields": dict(zip(key_fields, key)),
                    "row_numbers": indexes,
                    "issue": "duplicate key combination",
                }
            )
    return issues


def check_numeric_range(
    rows: list[dict[str, str]],
    field: str,
    min_value: float | None = None,
    max_value: float | None = None,
) -> list[dict[str, object]]:
    issues = []
    for index, row in enumerate(rows, start=1):
        raw_value = row.get(field, "")
        if is_blank(raw_value):
            continue
        try:
            value = float(raw_value)
        except ValueError:
            issues.append({"rule": "numeric_range", "field": field, "row_number": index, "issue": "not numeric"})
            continue
        if min_value is not None and value < min_value:
            issues.append({"rule": "numeric_range", "field": field, "row_number": index, "issue": f"below {min_value}"})
        if max_value is not None and value > max_value:
            issues.append({"rule": "numeric_range", "field": field, "row_number": index, "issue": f"above {max_value}"})
    return issues


def check_allowed_values(rows: list[dict[str, str]], field: str, allowed_values: list[str]) -> list[dict[str, object]]:
    allowed = set(allowed_values)
    issues = []
    for index, row in enumerate(rows, start=1):
        value = row.get(field, "")
        if is_blank(value):
            continue
        if value not in allowed:
            issues.append({"rule": "allowed_values", "field": field, "row_number": index, "issue": "value not allowed"})
    return issues


def qa_csv(path: str | Path, rules: dict[str, object]) -> dict[str, object]:
    rows = read_rows(path)
    issues = []

    issues.extend(check_required_fields(rows, list(rules.get("required_fields", []))))
    issues.extend(check_duplicate_keys(rows, list(rules.get("key_fields", []))))

    for field, bounds in dict(rules.get("numeric_ranges", {})).items():
        min_value = bounds[0] if len(bounds) > 0 else None
        max_value = bounds[1] if len(bounds) > 1 else None
        issues.extend(check_numeric_range(rows, field, min_value, max_value))

    for field, allowed_values in dict(rules.get("allowed_values", {})).items():
        issues.extend(check_allowed_values(rows, field, list(allowed_values)))

    return {
        "row_count": len(rows),
        "issue_count": len(issues),
        "issues": issues,
    }


DEFAULT_RULES = {
    "required_fields": ["record_id", "market", "quarter", "deal_type", "sqft", "rent_psf"],
    "key_fields": ["record_id"],
    "numeric_ranges": {
        "sqft": (0, None),
        "rent_psf": (0, None),
        "vacancy_rate": (0, 1),
    },
    "allowed_values": {
        "deal_type": ["lease", "renewal", "sale"],
    },
}


def write_outputs(result: dict[str, object], output_dir: str | Path = "analysis/outputs/qa") -> None:
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    with open(output_path / "qa_report.json", "w", encoding="utf-8") as handle:
        json.dump(result, handle, indent=2)


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("Usage: python3 analysis/python/qa_checks.py <input_csv>")
        return 1

    result = qa_csv(argv[1], DEFAULT_RULES)
    write_outputs(result)

    print(f"Rows: {result['row_count']}")
    print(f"Issues: {result['issue_count']}")
    print("QA outputs written to analysis/outputs/qa")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

