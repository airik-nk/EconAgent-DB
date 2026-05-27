from __future__ import annotations

from pathlib import Path

import pandas as pd

from utils import PROCESSED_DIR, RAW_DIR, ensure_dir


SERIES_CONFIG = {
    "DCOILWTICO": {"variable_name": "wti_price_nominal_usd_per_barrel"},
    "CPIAUCSL": {"variable_name": "cpi_index"},
    "DSPIC96": {"variable_name": "disposable_income_real"},
    "UNRATE": {"variable_name": "unemployment_rate"},
    "INDPRO": {"variable_name": "industrial_production_index"},
}


def read_fred_series(series_id: str) -> pd.DataFrame:
    path = RAW_DIR / "fred" / f"{series_id}.csv"
    df = pd.read_csv(path)
    date_column_candidates = ["DATE", "observation_date"]
    date_column = next((col for col in date_column_candidates if col in df.columns), None)
    if date_column is None:
        raise ValueError(f"FRED file {path} is missing a recognized date column. Columns: {list(df.columns)}")

    value_column = [col for col in df.columns if col != date_column][0]
    df = df.rename(
        columns={
            date_column: "date",
            value_column: SERIES_CONFIG[series_id]["variable_name"],
        }
    )
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df[SERIES_CONFIG[series_id]["variable_name"]] = pd.to_numeric(
        df[SERIES_CONFIG[series_id]["variable_name"]], errors="coerce"
    )
    return df


def build_monthly_macro_dataset() -> Path:
    monthly_frames = []
    for series_id in ["CPIAUCSL", "DSPIC96", "UNRATE", "INDPRO"]:
        monthly_frames.append(read_fred_series(series_id))

    monthly = monthly_frames[0]
    for frame in monthly_frames[1:]:
        monthly = monthly.merge(frame, on="date", how="outer")

    monthly = monthly.sort_values("date").reset_index(drop=True)
    monthly["year"] = monthly["date"].dt.year
    monthly["month"] = monthly["date"].dt.month

    output_dir = ensure_dir(PROCESSED_DIR / "fred")
    output_path = output_dir / "fred_us_monthly_macro.csv"
    monthly.to_csv(output_path, index=False)
    return output_path


def build_annual_price_dataset() -> Path:
    wti = read_fred_series("DCOILWTICO")
    cpi = read_fred_series("CPIAUCSL")

    annual_wti = (
        wti.assign(year=wti["date"].dt.year)
        .groupby("year", as_index=False)["wti_price_nominal_usd_per_barrel"]
        .mean()
    )
    annual_cpi = (
        cpi.assign(year=cpi["date"].dt.year)
        .groupby("year", as_index=False)["cpi_index"]
        .mean()
    )

    annual = annual_wti.merge(annual_cpi, on="year", how="outer")
    annual["real_oil_price_1982_84_usd"] = (
        annual["wti_price_nominal_usd_per_barrel"] / (annual["cpi_index"] / 100.0)
    )

    output_dir = ensure_dir(PROCESSED_DIR / "fred")
    output_path = output_dir / "fred_annual_oil_price.csv"
    annual.to_csv(output_path, index=False)
    return output_path


def run() -> None:
    monthly_path = build_monthly_macro_dataset()
    annual_path = build_annual_price_dataset()
    print(f"Wrote {monthly_path}")
    print(f"Wrote {annual_path}")


if __name__ == "__main__":
    run()
