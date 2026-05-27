from __future__ import annotations

from pathlib import Path

import pandas as pd

from utils import PROCESSED_DIR, RAW_DIR, ensure_dir, extract_zip, find_first_file


INDICATOR_CONFIG = {
    "NY.GDP.MKTP.KD": "gdp",
    "NY.GDP.PCAP.KD": "gdp_per_capita",
    "NY.GNP.PCAP.KD": "gni_per_capita",
    "SP.POP.TOTL": "population",
    "SP.URB.TOTL.IN.ZS": "urbanization",
    "NV.IND.TOTL.ZS": "industry_share",
    "IS.SHP.GOOD.TU": "container_port_traffic",
}


def transform_indicator(indicator_code: str) -> Path:
    variable_name = INDICATOR_CONFIG[indicator_code]
    zip_path = RAW_DIR / "world_bank" / f"{indicator_code}.zip"
    extract_dir = RAW_DIR / "world_bank" / indicator_code
    extract_zip(zip_path, extract_dir)

    data_file = find_first_file(extract_dir, [f"API_{indicator_code}_*.csv"])
    if data_file is None:
        raise FileNotFoundError(f"World Bank data file not found for {indicator_code}")

    df = pd.read_csv(data_file, skiprows=4)
    year_columns = [col for col in df.columns if col.isdigit()]

    tidy = df[
        ["Country Name", "Country Code", "Indicator Name", "Indicator Code", *year_columns]
    ].melt(
        id_vars=["Country Name", "Country Code", "Indicator Name", "Indicator Code"],
        var_name="year",
        value_name=variable_name,
    )

    tidy = tidy.rename(
        columns={
            "Country Name": "country",
            "Country Code": "iso_code",
            "Indicator Name": "indicator_name",
            "Indicator Code": "indicator_code",
        }
    )
    tidy["year"] = pd.to_numeric(tidy["year"], errors="coerce").astype("Int64")
    # Keep country-level observations only in the first teaching version.
    tidy = tidy[tidy["iso_code"].fillna("").str.len() == 3].copy()

    output_dir = ensure_dir(PROCESSED_DIR / "world_bank")
    output_path = output_dir / f"{variable_name}.csv"
    tidy.to_csv(output_path, index=False)
    return output_path


def run() -> None:
    for indicator_code in INDICATOR_CONFIG:
        output_path = transform_indicator(indicator_code)
        print(f"Wrote {output_path}")


if __name__ == "__main__":
    run()
