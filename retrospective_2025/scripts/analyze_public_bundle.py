#!/usr/bin/env python3
"""Analyze the public 2025 DataFest source bundle and generate retrospective outputs."""

from __future__ import annotations

import json
import urllib.request
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
DERIVED_DIR = ROOT / "data" / "derived"
CHART_DIR = ROOT / "charts"
REPORT_DIR = ROOT / "reports"

BASE_URL = "https://raw.githubusercontent.com/MDTahsinAlam/ASA-Datafest/main/2025/"
FILES = {
    "Leases.csv": "Leases.csv",
    "Price and Availability Data.csv": "Price and Availability Data.csv",
    "Major Market Occupancy Data-revised.csv": "Major Market Occupancy Data-revised.csv",
    "Unemployment.csv": "Unemployment.csv",
}

TARGET_SECTORS = {
    "Finance": "Financial Services and Insurance",
    "Tech": "Technology, Advertising, Media, and Information",
    "Legal": "Legal Services",
}

PRICE_MARKET_MAP = {
    "Dallas/Ft Worth": "Dallas-Ft. Worth",
    "South Bay/San Jose": "South Bay",
    "Washington D.C.": "Washington DC",
    "Northern Virginia": "Northern Virginia",
    "Northern New Jersey": "Northern New Jersey",
    "Los Angeles": "Los Angeles",
    "San Francisco": "San Francisco",
    "Boston": "Boston",
    "Manhattan": "Manhattan",
    "Austin": "Austin",
    "Chicago": "Downtown Chicago",
    "Raleigh/Durham": "Raleigh-Durham",
    "Orange County": "Orange County (CA)",
    "South Florida": "South Florida",
    "Denver": "Denver-Boulder",
    "Southern Maryland": "Suburban Maryland",
}

FOCUS_MARKETS = [
    "Manhattan",
    "San Francisco",
    "South Bay/San Jose",
    "Austin",
    "Washington D.C.",
    "Los Angeles",
    "Boston",
]


def ensure_dirs() -> None:
    for path in (RAW_DIR, DERIVED_DIR, CHART_DIR, REPORT_DIR):
        path.mkdir(parents=True, exist_ok=True)


def download_sources() -> None:
    for filename, remote_name in FILES.items():
        destination = RAW_DIR / filename
        if destination.exists():
            continue
        urllib.request.urlretrieve(BASE_URL + remote_name.replace(" ", "%20"), destination)


def add_period(df: pd.DataFrame) -> pd.DataFrame:
    result = df.copy()
    result["period"] = pd.cut(
        result["year"],
        bins=[2017, 2019, 2021, 2024],
        labels=["Pre-COVID", "Shock", "Recovery"],
    )
    return result


def load_data() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    leases = pd.read_csv(RAW_DIR / "Leases.csv")
    price = pd.read_csv(RAW_DIR / "Price and Availability Data.csv")
    occupancy = pd.read_csv(RAW_DIR / "Major Market Occupancy Data-revised.csv")
    unemployment = pd.read_csv(RAW_DIR / "Unemployment.csv")
    return leases, price, occupancy, unemployment


def build_sector_recovery(leases: pd.DataFrame) -> pd.DataFrame:
    large = leases[leases["leasedSF"].fillna(0) >= 10000].copy()
    large = add_period(large)
    large["sector_label"] = large["internal_industry"].map(
        {value: key for key, value in TARGET_SECTORS.items()}
    )
    target = large[large["sector_label"].notna()].copy()

    grouped = (
        target.groupby(["sector_label", "market", "period"], observed=False)
        .agg(
            leases=("leasedSF", "size"),
            sqft=("leasedSF", "sum"),
            avg_sf=("leasedSF", "mean"),
            class_a_share=("internal_class", lambda s: (s == "A").mean()),
            cbd_share=("CBD_suburban", lambda s: (s == "CBD").mean()),
        )
        .reset_index()
    )

    base = (
        grouped.pivot_table(
            index=["sector_label", "market"],
            columns="period",
            values=["sqft", "leases", "avg_sf", "class_a_share", "cbd_share"],
            observed=False,
        )
        .sort_index()
    )
    base.columns = [f"{metric}_{period}" for metric, period in base.columns]
    out = base.reset_index()
    out["recovery_index"] = out["sqft_Recovery"] / out["sqft_Pre-COVID"]
    out["shock_index"] = out["sqft_Shock"] / out["sqft_Pre-COVID"]
    out["class_a_change"] = out["class_a_share_Recovery"] - out["class_a_share_Pre-COVID"]
    out["cbd_change"] = out["cbd_share_Recovery"] - out["cbd_share_Pre-COVID"]
    out = out.replace([np.inf, -np.inf], np.nan)
    out.to_csv(DERIVED_DIR / "sector_recovery_by_market.csv", index=False)
    return out


def build_market_context(price: pd.DataFrame, occupancy: pd.DataFrame) -> pd.DataFrame:
    price = add_period(price)
    summary = (
        price.groupby(["market", "period"], observed=False)
        .agg(
            availability=("availability_proportion", "mean"),
            rent=("overall_rent", "mean"),
            leasing=("leasing", "mean"),
        )
        .reset_index()
    )
    pivot = summary.pivot_table(
        index="market",
        columns="period",
        values=["availability", "rent", "leasing"],
        observed=False,
    )
    pivot.columns = [f"{metric}_{period}" for metric, period in pivot.columns]
    market_context = pivot.reset_index()
    market_context["availability_change"] = (
        market_context["availability_Recovery"] - market_context["availability_Pre-COVID"]
    )
    market_context["rent_change_pct"] = (
        market_context["rent_Recovery"] / market_context["rent_Pre-COVID"] - 1
    )
    market_context["leasing_change_pct"] = (
        market_context["leasing_Recovery"] / market_context["leasing_Pre-COVID"] - 1
    )

    occ = occupancy.groupby("market").agg(avg_occ=("avg_occupancy_proportion", "mean")).reset_index()
    occ["context_market"] = occ["market"].replace(
        {
            "South Bay/San Jose": "South Bay",
            "Washington D.C.": "Washington DC",
            "Chicago": "Downtown Chicago",
        }
    )
    market_context["context_market"] = market_context["market"]
    market_context = market_context.merge(
        occ[["context_market", "avg_occ"]],
        how="left",
        on="context_market",
    ).drop(columns=["context_market"])
    market_context.to_csv(DERIVED_DIR / "market_context_summary.csv", index=False)
    return market_context


def build_submarket_leaders(leases: pd.DataFrame) -> pd.DataFrame:
    large = leases[leases["leasedSF"].fillna(0) >= 10000].copy()
    large = add_period(large)
    large["sector_label"] = large["internal_industry"].map(
        {value: key for key, value in TARGET_SECTORS.items()}
    )
    target = large[(large["sector_label"].notna()) & (large["period"] == "Recovery")].copy()
    submarkets = (
        target.groupby(["sector_label", "market", "internal_submarket"], observed=False)
        .agg(leases=("leasedSF", "size"), sqft=("leasedSF", "sum"))
        .reset_index()
        .sort_values(["sector_label", "sqft"], ascending=[True, False])
    )
    submarkets.to_csv(DERIVED_DIR / "submarket_recovery_leaders.csv", index=False)
    return submarkets


def build_company_examples(leases: pd.DataFrame) -> pd.DataFrame:
    large = leases[leases["leasedSF"].fillna(0) >= 10000].copy()
    large = add_period(large)
    large["sector_label"] = large["internal_industry"].map(
        {value: key for key, value in TARGET_SECTORS.items()}
    )
    target = large[
        large["sector_label"].notna()
        & large["company_name"].notna()
        & (large["period"] == "Recovery")
    ].copy()
    examples = (
        target.groupby(["sector_label", "company_name", "market"], observed=False)
        .agg(leases=("leasedSF", "size"), sqft=("leasedSF", "sum"))
        .reset_index()
        .sort_values(["sector_label", "sqft", "leases"], ascending=[True, False, False])
    )
    examples.to_csv(DERIVED_DIR / "company_market_examples.csv", index=False)
    return examples


def build_focus_story(sector_recovery: pd.DataFrame, market_context: pd.DataFrame) -> pd.DataFrame:
    context_map = {
        row["market"]: row for _, row in market_context.iterrows()
    }
    rows: list[dict[str, object]] = []
    for _, row in sector_recovery.iterrows():
        if row["market"] not in FOCUS_MARKETS:
            continue
        context_market = PRICE_MARKET_MAP.get(row["market"], row["market"])
        context = context_map.get(context_market, {})
        rows.append(
            {
                "market": row["market"],
                "sector": row["sector_label"],
                "recovery_index": row["recovery_index"],
                "pre_sqft": row["sqft_Pre-COVID"],
                "recovery_sqft": row["sqft_Recovery"],
                "class_a_change": row["class_a_change"],
                "cbd_change": row["cbd_change"],
                "availability_change": context.get("availability_change"),
                "rent_change_pct": context.get("rent_change_pct"),
                "leasing_change_pct": context.get("leasing_change_pct"),
                "avg_occ": context.get("avg_occ"),
            }
        )
    focus = pd.DataFrame(rows).sort_values(["market", "sector"])
    focus.to_csv(DERIVED_DIR / "focus_market_story_table.csv", index=False)
    return focus


def build_client_advice(
    sector_recovery: pd.DataFrame, market_context: pd.DataFrame
) -> pd.DataFrame:
    market_context = market_context.set_index("market")
    advice_rows = []
    for _, row in sector_recovery.iterrows():
        context_market = PRICE_MARKET_MAP.get(row["market"], row["market"])
        availability_change = (
            market_context.at[context_market, "availability_change"]
            if context_market in market_context.index
            else np.nan
        )
        leasing_change_pct = (
            market_context.at[context_market, "leasing_change_pct"]
            if context_market in market_context.index
            else np.nan
        )
        avg_occ = (
            market_context.at[context_market, "avg_occ"]
            if context_market in market_context.index
            else np.nan
        )

        if pd.notna(row["recovery_index"]) and row["recovery_index"] >= 1.15 and (
            pd.isna(availability_change) or availability_change <= 0.10
        ):
            advice = "Recommit to premium Class A supply"
        elif pd.notna(row["recovery_index"]) and row["recovery_index"] < 0.90 and pd.notna(
            availability_change
        ) and availability_change >= 0.10:
            advice = "Treat as tenant-leverage market"
        else:
            advice = "Use selective expansion and negotiate hard"

        advice_rows.append(
            {
                "sector": row["sector_label"],
                "market": row["market"],
                "recovery_index": row["recovery_index"],
                "class_a_change": row["class_a_change"],
                "cbd_change": row["cbd_change"],
                "availability_change": availability_change,
                "leasing_change_pct": leasing_change_pct,
                "avg_occ": avg_occ,
                "advice": advice,
            }
        )

    advice_df = pd.DataFrame(advice_rows).sort_values(["sector", "recovery_index"], ascending=[True, False])
    advice_df.to_csv(DERIVED_DIR / "client_advice_matrix.csv", index=False)
    return advice_df


def build_summary_json(
    sector_recovery: pd.DataFrame, market_context: pd.DataFrame, advice_df: pd.DataFrame
) -> None:
    summary = {
        "strongest_insight": (
            "Occupancy is not destiny. Manhattan and San Francisco both showed weak swipe-based "
            "occupancy, but Manhattan's finance and legal leasing recovered above pre-COVID levels "
            "while San Francisco remained much more exposed to tech retrenchment and oversupply."
        ),
        "focus_sectors": list(TARGET_SECTORS.keys()),
        "focus_markets": FOCUS_MARKETS,
        "top_recommit_markets": advice_df[advice_df["advice"] == "Recommit to premium Class A supply"]
        .head(10)[["sector", "market", "recovery_index"]]
        .to_dict(orient="records"),
        "top_tenant_leverage_markets": advice_df[
            advice_df["advice"] == "Treat as tenant-leverage market"
        ]
        .head(10)[["sector", "market", "recovery_index"]]
        .to_dict(orient="records"),
    }
    (DERIVED_DIR / "retrospective_summary.json").write_text(json.dumps(summary, indent=2))


def chart_heatmap(sector_recovery: pd.DataFrame) -> None:
    eligible = sector_recovery[sector_recovery["pre_sqft_Pre-COVID" if False else "sqft_Pre-COVID"] >= 100000].copy()
    top_markets = (
        eligible.groupby("market")["sqft_Recovery"].sum().sort_values(ascending=False).head(12).index.tolist()
    )
    heat = sector_recovery[sector_recovery["market"].isin(top_markets)].pivot(
        index="sector_label",
        columns="market",
        values="recovery_index",
    )
    heat = heat.loc[["Finance", "Tech", "Legal"]]
    heat = heat[top_markets]

    fig, ax = plt.subplots(figsize=(14, 4.8))
    im = ax.imshow(heat.values, cmap="coolwarm", aspect="auto", vmin=0.6, vmax=1.8)
    ax.set_xticks(range(len(heat.columns)))
    ax.set_xticklabels(heat.columns, rotation=45, ha="right")
    ax.set_yticks(range(len(heat.index)))
    ax.set_yticklabels(heat.index)
    for i in range(len(heat.index)):
        for j in range(len(heat.columns)):
            val = heat.iloc[i, j]
            label = "" if pd.isna(val) else f"{val:.2f}"
            ax.text(j, i, label, ha="center", va="center", color="black", fontsize=9)
    ax.set_title("Recovery Index by Sector and Market\nRecovery sqft / Pre-COVID sqft for 10,000+ SF leases")
    fig.colorbar(im, ax=ax, shrink=0.9)
    fig.tight_layout()
    fig.savefig(CHART_DIR / "sector_recovery_heatmap.png", dpi=180)
    plt.close(fig)


def chart_strongest_contrast(
    sector_recovery: pd.DataFrame, market_context: pd.DataFrame
) -> None:
    focus = sector_recovery[
        sector_recovery["market"].isin(["Manhattan", "San Francisco"])
        & sector_recovery["sector_label"].isin(["Finance", "Tech", "Legal"])
    ].copy()
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

    bar_width = 0.35
    sectors = ["Finance", "Tech", "Legal"]
    x = np.arange(len(sectors))
    manhattan = (
        focus[focus["market"] == "Manhattan"].set_index("sector_label").reindex(sectors)["recovery_index"]
    )
    sf = (
        focus[focus["market"] == "San Francisco"].set_index("sector_label").reindex(sectors)["recovery_index"]
    )
    axes[0].bar(x - bar_width / 2, manhattan.values, width=bar_width, label="Manhattan", color="#1f77b4")
    axes[0].bar(x + bar_width / 2, sf.values, width=bar_width, label="San Francisco", color="#d62728")
    axes[0].axhline(1.0, color="gray", linestyle="--", linewidth=1)
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(sectors)
    axes[0].set_ylabel("Recovery index")
    axes[0].set_title("Same occupancy story? No.\nLeasing recovery splits by sector")
    axes[0].legend()

    ctx = market_context.set_index("market").loc[["Manhattan", "San Francisco"]]
    metrics = ["avg_occ", "availability_change", "leasing_change_pct"]
    labels = ["Avg occupancy", "Availability change", "Leasing change"]
    x2 = np.arange(len(metrics))
    axes[1].bar(x2 - bar_width / 2, ctx.loc["Manhattan", metrics].values, width=bar_width, label="Manhattan", color="#1f77b4")
    axes[1].bar(x2 + bar_width / 2, ctx.loc["San Francisco", metrics].values, width=bar_width, label="San Francisco", color="#d62728")
    axes[1].set_xticks(x2)
    axes[1].set_xticklabels(labels, rotation=15)
    axes[1].set_title("Market context")
    axes[1].axhline(0, color="gray", linewidth=1)
    axes[1].legend()

    fig.tight_layout()
    fig.savefig(CHART_DIR / "manhattan_vs_san_francisco.png", dpi=180)
    plt.close(fig)


def chart_quality_shift(sector_recovery: pd.DataFrame) -> None:
    subset = sector_recovery[
        sector_recovery["sector_label"].isin(["Finance", "Legal"])
        & sector_recovery["market"].isin(
            ["Manhattan", "Boston", "Los Angeles", "Washington D.C.", "Chicago", "Dallas/Ft Worth"]
        )
    ].copy()
    subset["label"] = subset["sector_label"] + " | " + subset["market"]
    subset = subset.sort_values("class_a_change", ascending=True)

    fig, ax = plt.subplots(figsize=(10, 6))
    colors = ["#2ca02c" if sector == "Finance" else "#9467bd" for sector in subset["sector_label"]]
    ax.barh(subset["label"], subset["class_a_change"], color=colors)
    ax.axvline(0, color="gray", linewidth=1)
    ax.set_title("Finance and Legal Mostly Moved Further Toward Class A Space")
    ax.set_xlabel("Recovery minus pre-COVID Class A share")
    fig.tight_layout()
    fig.savefig(CHART_DIR / "class_a_shift_finance_legal.png", dpi=180)
    plt.close(fig)


def chart_submarket_leaders(submarkets: pd.DataFrame) -> None:
    fig, axes = plt.subplots(1, 3, figsize=(15, 8))
    for ax, sector in zip(axes, ["Finance", "Tech", "Legal"]):
        subset = (
            submarkets[submarkets["sector_label"] == sector]
            .head(7)
            .sort_values("sqft", ascending=True)
        )
        labels = subset["market"] + " | " + subset["internal_submarket"]
        ax.barh(labels, subset["sqft"], color="#4c78a8")
        ax.set_title(sector)
        ax.tick_params(axis="y", labelsize=8)
    fig.suptitle("Recovery Was Concentrated in Specific Submarkets", y=0.98)
    fig.tight_layout()
    fig.savefig(CHART_DIR / "top_recovery_submarkets.png", dpi=180)
    plt.close(fig)


def main() -> None:
    ensure_dirs()
    download_sources()
    leases, price, occupancy, _ = load_data()
    sector_recovery = build_sector_recovery(leases)
    market_context = build_market_context(price, occupancy)
    submarkets = build_submarket_leaders(leases)
    build_company_examples(leases)
    build_focus_story(sector_recovery, market_context)
    advice_df = build_client_advice(sector_recovery, market_context)
    build_summary_json(sector_recovery, market_context, advice_df)
    chart_heatmap(sector_recovery)
    chart_strongest_contrast(sector_recovery, market_context)
    chart_quality_shift(sector_recovery)
    chart_submarket_leaders(submarkets)
    print("Retrospective outputs written to:")
    print(f"- {DERIVED_DIR}")
    print(f"- {CHART_DIR}")


if __name__ == "__main__":
    main()
