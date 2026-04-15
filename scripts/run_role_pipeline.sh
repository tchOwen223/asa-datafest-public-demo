#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 path/to/normalized_export.csv [output_dir]" >&2
  exit 1
fi

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
INPUT_CSV="$1"
OUTPUT_DIR="${2:-$ROOT_DIR/questionnaire/results}"

mkdir -p "$OUTPUT_DIR"

python3 "$ROOT_DIR/scripts/score_roles.py" \
  --input "$INPUT_CSV" \
  --output-csv "$OUTPUT_DIR/role_scores.csv" \
  --output-json "$OUTPUT_DIR/role_scores.json"

echo "Wrote:"
echo "  $OUTPUT_DIR/role_scores.csv"
echo "  $OUTPUT_DIR/role_scores.json"
