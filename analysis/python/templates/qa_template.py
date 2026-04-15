#!/usr/bin/env python3
"""Copy this file into a working script when you need dataset-specific QA rules."""

from pathlib import Path


INPUT_PATH = Path("analysis/data/public_dry_run_sample.csv")
RULES = {
    "required_fields": ["record_id", "market", "quarter"],
    "key_fields": ["record_id"],
    "numeric_ranges": {
        "sqft": (0, None),
        "rent_psf": (0, None),
    },
    "allowed_values": {
        "deal_type": ["lease", "renewal", "sale"],
    },
}


def main() -> None:
    # Replace this stub with project-specific QA logic.
    print(f"Input: {INPUT_PATH}")
    print(f"Required fields: {', '.join(RULES['required_fields'])}")


if __name__ == "__main__":
    main()
