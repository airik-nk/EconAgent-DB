from __future__ import annotations

import pandas as pd

from utils import FINAL_DIR, PROCESSED_DIR, RAW_DIR, ensure_dir


def load_ev_sales_share() -> pd.DataFrame:
    path = RAW_DIR / "owid" / "electric_car_sales_share.csv"
    df = pd.read_csv(path)
    df = df.rename(
        columns={
            "Entity": "country",
            "Code": "iso_code",
            "Year": "year",
            "Share of new cars that are electric": "ev_sales_share",
        }
    )
    df["year"] = pd.to_numeric(df["year"], errors="coerce").astype("Int64")
    df = df[df["iso_code"].fillna("").str.len() == 3].copy()
    return df[["country", "iso_code", "year", "ev_sales_share"]]


def load_ev_sales() -> pd.DataFrame:
    path = RAW_DIR / "owid" / "electric_car_sales.csv"
    df = pd.read_csv(path)
    df = df.rename(
        columns={
            "Entity": "country",
            "Code": "iso_code",
            "Year": "year",
            "Electric cars sold": "ev_sales",
        }
    )
    df["year"] = pd.to_numeric(df["year"], errors="coerce").astype("Int64")
    df = df[df["iso_code"].fillna("").str.len() == 3].copy()
    return df[["country", "iso_code", "year", "ev_sales"]]


def run() -> None:
    ev_share = load_ev_sales_share()
    ev_sales = load_ev_sales()
    port_traffic = pd.read_csv(
        PROCESSED_DIR / "world_bank" / "container_port_traffic.csv",
        usecols=["country", "iso_code", "year", "container_port_traffic"],
    )

    merged = ev_share.merge(ev_sales, on=["country", "iso_code", "year"], how="outer")
    merged = merged.merge(port_traffic, on=["country", "iso_code", "year"], how="left")
    merged = merged.sort_values(["country", "year"]).reset_index(drop=True)

    output_dir = ensure_dir(FINAL_DIR)
    output_path = output_dir / "ev_trade_extension.csv"
    merged.to_csv(output_path, index=False)
    print(f"Wrote {output_path}")


if __name__ == "__main__":
    run()
