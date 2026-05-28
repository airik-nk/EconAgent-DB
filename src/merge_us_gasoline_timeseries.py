from __future__ import annotations

import pandas as pd

from utils import FINAL_DIR, PROCESSED_DIR, ensure_dir


RECESSION_PERIODS = [
    ("1990-07-01", "1991-03-01"),
    ("2001-03-01", "2001-11-01"),
    ("2007-12-01", "2009-06-01"),
    ("2020-02-01", "2020-04-01"),
]


def add_recession_dummy(df: pd.DataFrame) -> pd.Series:
    recession = pd.Series(0, index=df.index, dtype="int64")
    for start, end in RECESSION_PERIODS:
        recession = recession.where(~df["date"].between(pd.Timestamp(start), pd.Timestamp(end)), 1)
    return recession


def run() -> None:
    macro = pd.read_csv(PROCESSED_DIR / "fred" / "fred_us_monthly_macro.csv")
    macro["date"] = pd.to_datetime(macro["date"], errors="coerce")

    gasoline_price = pd.read_csv(PROCESSED_DIR / "eia" / "us_regular_gasoline_price_monthly.csv")
    gasoline_consumption = pd.read_csv(PROCESSED_DIR / "eia" / "us_finished_motor_gasoline_product_supplied_monthly.csv")
    gasoline_price["date"] = pd.to_datetime(gasoline_price["date"], errors="coerce")
    gasoline_consumption["date"] = pd.to_datetime(gasoline_consumption["date"], errors="coerce")

    merged = gasoline_consumption.merge(gasoline_price, on="date", how="inner")
    merged = merged.merge(macro, on="date", how="left")
    merged = merged.dropna(subset=["gasoline_consumption", "gasoline_price_nominal"]).copy()
    merged["gasoline_price_real"] = merged["gasoline_price_nominal"] / (merged["cpi_index"] / 100.0)
    merged["year"] = merged["date"].dt.year
    merged["month"] = merged["date"].dt.month
    merged["recession_dummy"] = add_recession_dummy(merged)
    merged["covid_dummy"] = (
        (merged["date"] >= pd.Timestamp("2020-03-01"))
        & (merged["date"] <= pd.Timestamp("2021-12-01"))
    ).astype(int)
    merged["data_quality_flag"] = "gasoline_consumption_is_eia_product_supplied_proxy"
    merged = merged.sort_values("date").reset_index(drop=True)

    output_dir = ensure_dir(FINAL_DIR)
    output_path = output_dir / "us_gasoline_demand_timeseries.csv"
    merged.to_csv(output_path, index=False)
    print(f"Wrote {output_path}")


if __name__ == "__main__":
    run()
