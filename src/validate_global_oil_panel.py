from __future__ import annotations

from pathlib import Path

import pandas as pd

from utils import FINAL_DIR, ROOT_DIR, ensure_dir


CORE_COLUMNS = [
    "oil_consumption",
    "gdp",
    "gdp_per_capita",
    "gni_per_capita",
    "population",
    "urbanization",
    "industry_share",
    "container_port_traffic",
    "real_oil_price",
]


def dataframe_to_markdown_table(df: pd.DataFrame) -> str:
    headers = [str(col) for col in df.columns]
    rows = [[str(value) for value in row] for row in df.fillna("").to_numpy().tolist()]
    header_line = "| " + " | ".join(headers) + " |"
    separator_line = "| " + " | ".join(["---"] * len(headers)) + " |"
    body_lines = ["| " + " | ".join(row) + " |" for row in rows]
    return "\n".join([header_line, separator_line, *body_lines])


def build_coverage_summary(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for column in CORE_COLUMNS:
        rows.append(
            {
                "variable": column,
                "non_missing_count": int(df[column].notna().sum()) if column in df.columns else 0,
                "coverage_pct": round(float(df[column].notna().mean() * 100), 1) if column in df.columns else 0.0,
            }
        )
    return pd.DataFrame(rows)


def build_year_summary(df: pd.DataFrame) -> pd.DataFrame:
    year_bins = [
        ("1960_1979", 1960, 1979),
        ("1980_1989", 1980, 1989),
        ("1990_1999", 1990, 1999),
        ("2000_2009", 2000, 2009),
        ("2010_2019", 2010, 2019),
        ("2020_2024", 2020, 2024),
    ]
    rows = []
    for label, start, end in year_bins:
        subset = df[(df["year"] >= start) & (df["year"] <= end)]
        rows.append(
            {
                "period": label,
                "rows": int(len(subset)),
                "countries": int(subset["iso_code"].nunique()),
                "oil_coverage_pct": round(float(subset["oil_consumption"].notna().mean() * 100), 1),
                "gdp_coverage_pct": round(float(subset["gdp"].notna().mean() * 100), 1),
                "population_coverage_pct": round(float(subset["population"].notna().mean() * 100), 1),
            }
        )
    return pd.DataFrame(rows)


def build_teaching_dataset(df: pd.DataFrame) -> pd.DataFrame:
    teaching = df[df["year"] >= 1980].copy()
    teaching = teaching.dropna(subset=["oil_consumption", "gdp", "population"]).copy()
    teaching["teaching_sample_flag"] = "core_1980plus_complete_for_oil_gdp_population"
    return teaching.sort_values(["country", "year"]).reset_index(drop=True)


def write_markdown_report(
    df: pd.DataFrame,
    teaching_df: pd.DataFrame,
    coverage_summary: pd.DataFrame,
    year_summary: pd.DataFrame,
    output_path: Path,
) -> None:
    overall_year_min = int(df["year"].min())
    overall_year_max = int(df["year"].max())
    oil_year_min = int(df.loc[df["oil_consumption"].notna(), "year"].min())
    oil_year_max = int(df.loc[df["oil_consumption"].notna(), "year"].max())
    real_price_coverage = coverage_summary.loc[
        coverage_summary["variable"] == "real_oil_price", "coverage_pct"
    ].iloc[0]

    lines = [
        "# Global Oil Panel Validation Summary v1",
        "",
        "## What this report checks",
        "",
        "- overall panel size",
        "- country coverage",
        "- variable coverage",
        "- teaching-sample recommendation",
        "",
        "## Overall summary",
        "",
        f"- Full panel rows: {len(df):,}",
        f"- Full panel countries: {df['iso_code'].nunique():,}",
        f"- Full panel year range: {overall_year_min} to {overall_year_max}",
        f"- Oil consumption observed from: {oil_year_min} to {oil_year_max}",
        f"- Teaching sample rows: {len(teaching_df):,}",
        f"- Teaching sample countries: {teaching_df['iso_code'].nunique():,}",
        f"- Teaching sample year range: {int(teaching_df['year'].min())} to {int(teaching_df['year'].max())}",
        "",
        "## Recommended teaching sample",
        "",
        "- Use `data/final/global_oil_demand_panel_teaching_v1.csv` for first-pass class exercises.",
        "- Rule used: `year >= 1980` and non-missing `oil_consumption`, `gdp`, and `population`.",
        "- Why: this balances long-run coverage with cleaner macro and demand coverage.",
        f"- Current benchmark oil price coverage in the full panel: {real_price_coverage}%.",
        "- Interpretation note: `real_oil_price` is a benchmark price based on FRED WTI deflated by U.S. CPI, not a country-specific end-user oil price.",
        "",
        "## Variable coverage",
        "",
        dataframe_to_markdown_table(coverage_summary),
        "",
        "## Coverage by period",
        "",
        dataframe_to_markdown_table(year_summary),
        "",
        "## Teaching note",
        "",
        "- This dataset is appropriate for descriptive analysis, panel plots, per-capita transformations, and simple regression demonstrations.",
        "- It is now suitable for first-pass price sensitivity teaching, with the caveat that the price measure is a global benchmark rather than a country retail price.",
    ]
    output_path.write_text("\n".join(lines), encoding="utf-8")


def run() -> None:
    final_path = FINAL_DIR / "global_oil_demand_panel.csv"
    df = pd.read_csv(final_path)

    coverage_summary = build_coverage_summary(df)
    year_summary = build_year_summary(df)
    teaching_df = build_teaching_dataset(df)

    tables_dir = ensure_dir(ROOT_DIR / "outputs" / "tables")
    notes_dir = ensure_dir(ROOT_DIR / "docs" / "teaching_notes")

    teaching_output_path = FINAL_DIR / "global_oil_demand_panel_teaching_v1.csv"
    coverage_output_path = tables_dir / "global_oil_panel_variable_coverage_v1.csv"
    year_output_path = tables_dir / "global_oil_panel_period_coverage_v1.csv"
    report_output_path = notes_dir / "global_oil_panel_validation_summary_v1.md"

    teaching_df.to_csv(teaching_output_path, index=False)
    coverage_summary.to_csv(coverage_output_path, index=False)
    year_summary.to_csv(year_output_path, index=False)
    write_markdown_report(df, teaching_df, coverage_summary, year_summary, report_output_path)

    print(f"Wrote {teaching_output_path}")
    print(f"Wrote {coverage_output_path}")
    print(f"Wrote {year_output_path}")
    print(f"Wrote {report_output_path}")


if __name__ == "__main__":
    run()
