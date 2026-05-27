from __future__ import annotations

from pathlib import Path

import pandas as pd

from utils import FINAL_DIR, PROCESSED_DIR, RAW_DIR, ensure_dir


def load_monthly_eia_csv(path: Path, date_column: str, value_column: str, renamed_value: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    df = df.rename(columns={date_column: "date", value_column: renamed_value})
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df[renamed_value] = pd.to_numeric(df[renamed_value], errors="coerce")
    return df[["date", renamed_value]]


def run() -> None:
    macro = pd.read_csv(PROCESSED_DIR / "fred" / "fred_us_monthly_macro.csv")
    macro["date"] = pd.to_datetime(macro["date"], errors="coerce")

    price_path = RAW_DIR / "eia" / "us_regular_gasoline_price_monthly.csv"
    consumption_path = RAW_DIR / "eia" / "us_finished_motor_gasoline_product_supplied_monthly.csv"

    if not price_path.exists() or not consumption_path.exists():
        raise FileNotFoundError(
            "Expected EIA monthly CSV files are missing. "
            "Please place the following files in data/raw/eia/: "
            "'us_regular_gasoline_price_monthly.csv' and "
            "'us_finished_motor_gasoline_product_supplied_monthly.csv'."
        )

    gasoline_price = load_monthly_eia_csv(
        price_path,
        date_column="date",
        value_column="gasoline_price_nominal",
        renamed_value="gasoline_price_nominal",
    )
    gasoline_consumption = load_monthly_eia_csv(
        consumption_path,
        date_column="date",
        value_column="gasoline_consumption",
        renamed_value="gasoline_consumption",
    )

    merged = gasoline_consumption.merge(gasoline_price, on="date", how="outer")
    merged = merged.merge(macro, on="date", how="left")
    merged["gasoline_price_real"] = merged["gasoline_price_nominal"] / (merged["cpi_index"] / 100.0)
    merged["year"] = merged["date"].dt.year
    merged["month"] = merged["date"].dt.month
    merged["recession_dummy"] = 0
    merged["covid_dummy"] = (
        (merged["date"] >= pd.Timestamp("2020-03-01"))
        & (merged["date"] <= pd.Timestamp("2021-12-01"))
    ).astype(int)
    merged["data_quality_flag"] = ""

    output_dir = ensure_dir(FINAL_DIR)
    output_path = output_dir / "us_gasoline_demand_timeseries.csv"
    merged.to_csv(output_path, index=False)
    print(f"Wrote {output_path}")


if __name__ == "__main__":
    run()
