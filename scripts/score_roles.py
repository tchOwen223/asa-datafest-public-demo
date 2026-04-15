#!/usr/bin/env python3
"""Score role fit from a friendly DataFest team check-in export."""

from __future__ import annotations

import argparse
import csv
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path
from statistics import mean

ROLE_NAMES = [
    "Team Lead and Coordinator",
    "Data Cleaning and Quality Check",
    "Insight Finding and Data Exploration",
    "Charts and Storytelling",
    "Presentation and Delivery",
]

ROLE_ALIASES = {
    "Lead Integrator / Captain": "Team Lead and Coordinator",
    "Team Lead and Coordinator": "Team Lead and Coordinator",
    "Data Wrangling & QA": "Data Cleaning and Quality Check",
    "Data Cleaning and Quality Check": "Data Cleaning and Quality Check",
    "Insight & EDA": "Insight Finding and Data Exploration",
    "Insight Finding and Data Exploration": "Insight Finding and Data Exploration",
    "Visualization & Story": "Charts and Storytelling",
    "Charts and Storytelling": "Charts and Storytelling",
    "Presentation & Delivery": "Presentation and Delivery",
    "Presentation and Delivery": "Presentation and Delivery",
}


@dataclass
class ScoreRow:
    response_id: str
    teammate_name: str
    tool_stack: str
    context_notes: str
    first_choice_role: str
    second_choice_role: str
    avoid_role: str
    backup_willing_role: str
    data_cleaning_foundation: float | None
    insight_judgment: float | None
    chart_and_story_skill: float | None
    presentation_strength: float | None
    coordination_strength: float | None
    detail_reliability: float | None
    adaptability: float | None
    collaboration: float | None
    deep_work_preference: float | None
    team_lead_score: float | None
    data_cleaning_score: float | None
    insight_score: float | None
    storytelling_score: float | None
    presentation_role_score: float | None
    primary_role: str
    secondary_role: str
    flags: str


def _to_float(value: str | None) -> float | None:
    if value is None:
        return None
    text = str(value).strip()
    if not text:
        return None
    return float(text)


def _avg(values: list[float | None]) -> float | None:
    cleaned = [value for value in values if value is not None]
    return mean(cleaned) if cleaned else None


def _normalize_header(name: str) -> str:
    text = name.strip().lower()
    text = re.sub(r"[^a-z0-9]+", "_", text)
    return text.strip("_")


def _load_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        return [dict(row) for row in reader]


def _normalize_role_name(value: str) -> str:
    text = str(value).strip()
    return ROLE_ALIASES.get(text, text)


def _score_row(row: dict[str, str]) -> ScoreRow:
    lookup = {_normalize_header(key): value for key, value in row.items()}

    def g(*keys: str) -> str:
        for key in keys:
            if key in row and str(row[key]).strip():
                return str(row[key]).strip()
            normalized = _normalize_header(key)
            if normalized in lookup and str(lookup[normalized]).strip():
                return str(lookup[normalized]).strip()
        return ""

    t1 = _to_float(g("T1"))
    t2 = _to_float(g("T2"))
    t3 = _to_float(g("T3"))
    t4 = _to_float(g("T4"))
    t5 = _to_float(g("T5"))
    t6 = _to_float(g("T6"))
    t7 = _to_float(g("T7"))
    t8 = _to_float(g("T8"))
    t9 = _to_float(g("T9"))
    t10 = _to_float(g("T10"))
    t11 = _to_float(g("T11"))
    t12 = _to_float(g("T12"))
    b1 = _to_float(g("B1"))
    b2 = _to_float(g("B2"))
    b3 = _to_float(g("B3"))
    b4 = _to_float(g("B4"))
    b5 = _to_float(g("B5"))
    b6 = _to_float(g("B6"))
    b7 = _to_float(g("B7"))
    b8 = _to_float(g("B8"))
    b9 = _to_float(g("B9"))
    b10 = _to_float(g("B10"))
    b11 = _to_float(g("B11"))
    b12 = _to_float(g("B12"))

    data_cleaning_foundation = _avg([t1, t2, t3])
    insight_judgment = _avg([t4, t5, t6])
    chart_and_story_skill = _avg([t7, t8, t9])
    presentation_strength = _avg([t10, t11])
    coordination_strength = _avg([t12, b8, b6, b7, b9])
    detail_reliability = _avg([b3, b4, b5])
    adaptability = _avg([b1, b2, b9, b10])
    collaboration = _avg([b6, b7, b12])
    deep_work_preference = b11

    first_choice = _normalize_role_name(g("first_choice_role", "1st_choice", "1st_choice_role"))
    second_choice = _normalize_role_name(g("second_choice_role", "2nd_choice", "2nd_choice_role"))
    avoid_role = _normalize_role_name(g("avoid_role"))
    backup_role = _normalize_role_name(g("backup_willing_role", "backup_role"))

    def pref_bonus(role: str) -> float:
        if first_choice == role:
            return 0.35
        if second_choice == role:
            return 0.15
        if avoid_role == role:
            return -0.20
        return 0.0

    team_lead_score = None
    if data_cleaning_foundation is not None:
        team_lead_score = (
            0.30 * (coordination_strength or 0.0)
            + 0.25 * (adaptability or 0.0)
            + 0.15 * (presentation_strength or 0.0)
            + 0.15 * (insight_judgment or 0.0)
            + 0.15 * (collaboration or 0.0)
            + pref_bonus(ROLE_NAMES[0])
        )

    data_cleaning_score = None
    if data_cleaning_foundation is not None:
        data_cleaning_score = (
            0.40 * data_cleaning_foundation
            + 0.25 * (detail_reliability or 0.0)
            + 0.15 * (coordination_strength or 0.0)
            + 0.10 * (adaptability or 0.0)
            + 0.10 * (deep_work_preference or 0.0)
            + pref_bonus(ROLE_NAMES[1])
        )

    insight_score = None
    if data_cleaning_foundation is not None and insight_judgment is not None:
        insight_score = (
            0.35 * insight_judgment
            + 0.20 * (data_cleaning_foundation or 0.0)
            + 0.20 * (adaptability or 0.0)
            + 0.15 * (collaboration or 0.0)
            + 0.10 * (deep_work_preference or 0.0)
            + pref_bonus(ROLE_NAMES[2])
        )

    storytelling_score = None
    if data_cleaning_foundation is not None and chart_and_story_skill is not None:
        storytelling_score = (
            0.35 * chart_and_story_skill
            + 0.20 * (presentation_strength or 0.0)
            + 0.20 * (data_cleaning_foundation or 0.0)
            + 0.15 * (collaboration or 0.0)
            + 0.10 * (adaptability or 0.0)
            + pref_bonus(ROLE_NAMES[3])
        )

    presentation_role_score = None
    if data_cleaning_foundation is not None and presentation_strength is not None:
        presentation_role_score = (
            0.35 * presentation_strength
            + 0.20 * (chart_and_story_skill or 0.0)
            + 0.20 * (coordination_strength or 0.0)
            + 0.15 * (adaptability or 0.0)
            + 0.10 * (collaboration or 0.0)
            + pref_bonus(ROLE_NAMES[4])
        )

    scores = {
        ROLE_NAMES[0]: team_lead_score,
        ROLE_NAMES[1]: data_cleaning_score,
        ROLE_NAMES[2]: insight_score,
        ROLE_NAMES[3]: storytelling_score,
        ROLE_NAMES[4]: presentation_role_score,
    }

    ranked_roles = sorted(
        ((role, score) for role, score in scores.items() if score is not None),
        key=lambda item: item[1],
        reverse=True,
    )
    primary_role = ranked_roles[0][0] if ranked_roles else ""
    secondary_role = ranked_roles[1][0] if len(ranked_roles) > 1 else ""

    flags: list[str] = []
    if (presentation_strength or 0.0) < 3:
        flags.append("Presenter risk")
    if (coordination_strength or 0.0) < 3:
        flags.append("Needs structure support")
    if (collaboration or 0.0) < 3:
        flags.append("Watch collaboration")
    if (detail_reliability or 0.0) < 3:
        flags.append("Quality-check/detail risk")

    return ScoreRow(
        response_id=g("response_id"),
        teammate_name=g("teammate_name", "name"),
        tool_stack=g("tool_stack", "tools"),
        context_notes=g("context_notes", "availability_notes", "accessibility_notes", "notes"),
        first_choice_role=first_choice,
        second_choice_role=second_choice,
        avoid_role=avoid_role,
        backup_willing_role=backup_role,
        data_cleaning_foundation=data_cleaning_foundation,
        insight_judgment=insight_judgment,
        chart_and_story_skill=chart_and_story_skill,
        presentation_strength=presentation_strength,
        coordination_strength=coordination_strength,
        detail_reliability=detail_reliability,
        adaptability=adaptability,
        collaboration=collaboration,
        deep_work_preference=deep_work_preference,
        team_lead_score=team_lead_score,
        data_cleaning_score=data_cleaning_score,
        insight_score=insight_score,
        storytelling_score=storytelling_score,
        presentation_role_score=presentation_role_score,
        primary_role=primary_role,
        secondary_role=secondary_role,
        flags="; ".join(flags),
    )


def _write_csv(path: Path, rows: list[ScoreRow]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        if not rows:
            handle.write("")
            return
        writer = csv.DictWriter(handle, fieldnames=list(asdict(rows[0]).keys()))
        writer.writeheader()
        for row in rows:
            writer.writerow(asdict(row))


def _write_json(path: Path, rows: list[ScoreRow]) -> None:
    with path.open("w", encoding="utf-8") as handle:
        json.dump([asdict(row) for row in rows], handle, indent=2, ensure_ascii=False)
        handle.write("\n")


def main() -> int:
    parser = argparse.ArgumentParser(description="Score DataFest role fit from questionnaire CSV.")
    parser.add_argument("--input", required=True, help="Input CSV path")
    parser.add_argument("--output-csv", required=True, help="Output CSV path")
    parser.add_argument("--output-json", required=True, help="Output JSON path")
    args = parser.parse_args()

    rows = [_score_row(row) for row in _load_rows(Path(args.input))]
    output_csv = Path(args.output_csv)
    output_json = Path(args.output_json)
    output_csv.parent.mkdir(parents=True, exist_ok=True)
    output_json.parent.mkdir(parents=True, exist_ok=True)
    _write_csv(output_csv, rows)
    _write_json(output_json, rows)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
