from __future__ import annotations

from pathlib import Path

import pandas as pd

from utils import PROCESSED_DIR, RAW_DIR, ensure_dir


PREFERRED_COLUMNS = [
    "country",
    "iso_code",
    "year",
    "oil_consumption",
    "oil_consumption_per_capita",
]


def run() -> None:
    source_path = RAW_DIR / "owid" / "owid_energy_data.csv"
    df = pd.read_csv(source_path)

    existing_columns = [col for col in PREFERRED_COLUMNS if col in df.columns]
    missing_columns = [col for col in ["country", "iso_code", "year"] if col not in df.columns]
    if missing_columns:
        raise ValueError(
            f"OWID energy file is missing required columns: {missing_columns}. "
            f"Available columns include: {list(df.columns[:20])}"
        )

    tidy = df[existing_columns].copy()
    tidy["year"] = pd.to_numeric(tidy["year"], errors="coerce").astype("Int64")
    # Keep country-level observations only in the first teaching version.
    tidy = tidy[tidy["iso_code"].fillna("").str.len() == 3].copy()

    output_dir = ensure_dir(PROCESSED_DIR / "owid")
    output_path = output_dir / "owid_energy_core.csv"
    tidy.to_csv(output_path, index=False)
    print(f"Wrote {output_path}")


if __name__ == "__main__":
    run()
