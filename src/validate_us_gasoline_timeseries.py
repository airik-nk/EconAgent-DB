from __future__ import annotations

import pandas as pd

from utils import FINAL_DIR, ROOT_DIR, ensure_dir


CORE_COLUMNS = [
    "gasoline_consumption",
    "gasoline_price_nominal",
    "gasoline_price_real",
    "cpi_index",
    "disposable_income_real",
    "unemployment_rate",
    "industrial_production_index",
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
                "non_missing_count": int(df[column].notna().sum()),
                "coverage_pct": round(float(df[column].notna().mean() * 100), 1),
            }
        )
    return pd.DataFrame(rows)


def build_period_summary(df: pd.DataFrame) -> pd.DataFrame:
    periods = [
        ("1990s", "1990-01-01", "1999-12-01"),
        ("2000s", "2000-01-01", "2009-12-01"),
        ("2010s", "2010-01-01", "2019-12-01"),
        ("2020s", "2020-01-01", "2026-12-01"),
    ]
    rows = []
    for label, start, end in periods:
        subset = df[df["date"].between(pd.Timestamp(start), pd.Timestamp(end))]
        rows.append(
            {
                "period": label,
                "rows": int(len(subset)),
                "gasoline_price_real_coverage_pct": round(float(subset["gasoline_price_real"].notna().mean() * 100), 1),
                "income_coverage_pct": round(float(subset["disposable_income_real"].notna().mean() * 100), 1),
                "unemployment_coverage_pct": round(float(subset["unemployment_rate"].notna().mean() * 100), 1),
            }
        )
    return pd.DataFrame(rows)


def write_report(df: pd.DataFrame, coverage_summary: pd.DataFrame, period_summary: pd.DataFrame) -> None:
    report_path = ROOT_DIR / "docs" / "teaching_notes" / "us_gasoline_timeseries_validation_summary_v1.md"
    lines = [
        "# U.S. Gasoline Demand Time Series Validation Summary v1",
        "",
        "## Overall summary",
        "",
        f"- Rows: {len(df):,}",
        f"- Date range: {df['date'].min().date()} to {df['date'].max().date()}",
        f"- Recession months flagged: {int(df['recession_dummy'].sum()):,}",
        f"- COVID months flagged: {int(df['covid_dummy'].sum()):,}",
        "",
        "## Variable coverage",
        "",
        dataframe_to_markdown_table(coverage_summary),
        "",
        "## Coverage by period",
        "",
        dataframe_to_markdown_table(period_summary),
        "",
        "## Teaching note",
        "",
        "- This dataset is suitable for first-pass short-run gasoline demand teaching.",
        "- Gasoline consumption uses EIA product supplied, which should be explained as a consumption proxy rather than direct pump sales.",
    ]
    report_path.write_text("\n".join(lines), encoding="utf-8")


def run() -> None:
    df = pd.read_csv(FINAL_DIR / "us_gasoline_demand_timeseries.csv", parse_dates=["date"])
    coverage_summary = build_coverage_summary(df)
    period_summary = build_period_summary(df)

    tables_dir = ensure_dir(ROOT_DIR / "outputs" / "tables")
    coverage_path = tables_dir / "us_gasoline_variable_coverage_v1.csv"
    period_path = tables_dir / "us_gasoline_period_coverage_v1.csv"

    coverage_summary.to_csv(coverage_path, index=False)
    period_summary.to_csv(period_path, index=False)
    write_report(df, coverage_summary, period_summary)

    print(f"Wrote {coverage_path}")
    print(f"Wrote {period_path}")
    print(f"Wrote {ROOT_DIR / 'docs' / 'teaching_notes' / 'us_gasoline_timeseries_validation_summary_v1.md'}")


if __name__ == "__main__":
    run()
