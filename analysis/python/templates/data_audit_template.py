#!/usr/bin/env python3
"""Copy this file into a working script when you need a dataset-specific audit."""

from pathlib import Path


INPUT_PATH = Path("analysis/data/public_dry_run_sample.csv")
KEY_FIELDS = ["record_id"]


def main() -> None:
    # Replace this stub with project-specific audit logic.
    print(f"Input: {INPUT_PATH}")
    print(f"Key fields: {', '.join(KEY_FIELDS)}")


if __name__ == "__main__":
    main()
