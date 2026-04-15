#!/usr/bin/env python3
"""Data audit starter for DataFest.

Stdlib only, so the team can run this without package setup.
"""

from __future__ import annotations

import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path


def read_rows(path: str | Path) -> list[dict[str, str]]:
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def is_blank(value: object) -> bool:
    return value is None or str(value).strip() == ""


def profile_columns(rows: list[dict[str, str]]) -> list[dict[str, object]]:
    if not rows:
        return []

    columns = rows[0].keys()
    profile: list[dict[str, object]] = []
    for column in columns:
        values = [row.get(column, "") for row in rows]
        non_blank = [value for value in values if not is_blank(value)]
        profile.append(
            {
                "column": column,
                "missing_count": len(values) - len(non_blank),
                "unique_count": len(set(non_blank)),
                "sample_values": list(dict.fromkeys(non_blank[:5])),
            }
        )
    return profile


def find_duplicates(rows: list[dict[str, str]], key_fields: list[str]) -> list[dict[str, object]]:
    if not key_fields:
        return []

    seen: defaultdict[tuple[str, ...], list[int]] = defaultdict(list)
    for index, row in enumerate(rows, start=1):
        key = tuple(row.get(field, "") for field in key_fields)
        seen[key].append(index)

    duplicates: list[dict[str, object]] = []
    for key, indexes in seen.items():
        if len(indexes) > 1:
            duplicates.append(
                {
                    "key_fields": dict(zip(key_fields, key)),
                    "row_numbers": indexes,
                }
            )
    return duplicates


def audit_csv(path: str | Path, key_fields: list[str] | None = None) -> dict[str, object]:
    rows = read_rows(path)
    key_fields = key_fields or []

    return {
        "input_path": str(Path(path).resolve()),
        "row_count": len(rows),
        "column_count": len(rows[0]) if rows else 0,
        "column_profile": profile_columns(rows),
        "duplicates": find_duplicates(rows, key_fields),
        "sample_rows": rows[:5],
    }


def write_outputs(result: dict[str, object], output_dir: str | Path = "analysis/outputs/audit") -> None:
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    with open(output_path / "audit_summary.json", "w", encoding="utf-8") as handle:
        json.dump(result, handle, indent=2)

    with open(output_path / "sample_rows.csv", "w", newline="", encoding="utf-8") as handle:
        sample_rows = result.get("sample_rows", [])
        if sample_rows:
            writer = csv.DictWriter(handle, fieldnames=list(sample_rows[0].keys()))
            writer.writeheader()
            writer.writerows(sample_rows)


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("Usage: python3 analysis/python/data_audit.py <input_csv> [key_field_1,key_field_2,...]")
        return 1

    key_fields = argv[2].split(",") if len(argv) >= 3 and argv[2].strip() else []
    result = audit_csv(argv[1], key_fields=key_fields)
    write_outputs(result)

    print(f"Rows: {result['row_count']}")
    print(f"Columns: {result['column_count']}")
    print("Audit outputs written to analysis/outputs/audit")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

