from __future__ import annotations

from pathlib import Path

import pandas as pd

from utils import FINAL_DIR, PROCESSED_DIR, ensure_dir


WORLD_BANK_VARIABLES = [
    "gdp",
    "gdp_per_capita",
    "gni_per_capita",
    "population",
    "urbanization",
    "industry_share",
    "container_port_traffic",
]


def load_world_bank_wide() -> pd.DataFrame:
    frames = []
    for variable in WORLD_BANK_VARIABLES:
        path = PROCESSED_DIR / "world_bank" / f"{variable}.csv"
        df = pd.read_csv(path, usecols=["country", "iso_code", "year", variable])
        frames.append(df)

    merged = frames[0]
    for frame in frames[1:]:
        merged = merged.merge(frame, on=["country", "iso_code", "year"], how="outer")

    return merged


def run() -> None:
    owid = pd.read_csv(PROCESSED_DIR / "owid" / "owid_energy_core.csv")
    world_bank = load_world_bank_wide()

    # Use OWID as the country-year backbone to avoid pulling in WDI aggregate regions.
    panel = owid.merge(world_bank, on=["country", "iso_code", "year"], how="left")

    fred_path = PROCESSED_DIR / "fred" / "fred_annual_oil_price.csv"
    has_fred_price = Path(fred_path).exists()
    if has_fred_price:
        fred_annual = pd.read_csv(fred_path)
        panel = panel.merge(fred_annual, on="year", how="left")
        panel = panel.rename(columns={"real_oil_price_1982_84_usd": "real_oil_price"})
    else:
        panel["wti_price_nominal_usd_per_barrel"] = pd.NA
        panel["cpi_index"] = pd.NA
        panel["real_oil_price"] = pd.NA

    if "population" in panel.columns and "oil_consumption" in panel.columns:
        panel["oil_consumption_per_capita"] = panel["oil_consumption"] / panel["population"]

    core_value_columns = [
        "oil_consumption",
        "gdp",
        "gdp_per_capita",
        "gni_per_capita",
        "population",
        "urbanization",
        "industry_share",
        "container_port_traffic",
    ]
    existing_core_value_columns = [col for col in core_value_columns if col in panel.columns]
    panel = panel.dropna(subset=existing_core_value_columns, how="all").copy()

    panel["data_quality_flag"] = ""
    if not has_fred_price:
        panel["data_quality_flag"] = "fred_price_missing_in_v1_download"

    output_dir = ensure_dir(FINAL_DIR)
    output_path = output_dir / "global_oil_demand_panel.csv"
    panel.to_csv(output_path, index=False)
    print(f"Wrote {output_path}")


if __name__ == "__main__":
    run()
