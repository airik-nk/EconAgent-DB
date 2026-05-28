from __future__ import annotations

from pathlib import Path
import re

import pandas as pd

from utils import PROCESSED_DIR, RAW_DIR, download_text, ensure_dir


PRICE_URL = "https://www.eia.gov/dnav/pet/hist/leafhandler.ashx?f=m&n=pet&s=emm_epmr_pte_nus_dpg"
CONSUMPTION_URL = "https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?f=M&n=PET&s=MGFUPUS2"

PRICE_RAW_PATH = RAW_DIR / "eia" / "us_regular_gasoline_price_monthly_history.html"
CONSUMPTION_RAW_PATH = RAW_DIR / "eia" / "us_finished_motor_gasoline_product_supplied_monthly_history.html"

MONTH_MAP = {
    "Jan": 1,
    "Feb": 2,
    "Mar": 3,
    "Apr": 4,
    "May": 5,
    "Jun": 6,
    "Jul": 7,
    "Aug": 8,
    "Sep": 9,
    "Oct": 10,
    "Nov": 11,
    "Dec": 12,
}


def ensure_raw_downloads() -> None:
    if not PRICE_RAW_PATH.exists() or PRICE_RAW_PATH.stat().st_size == 0:
        download_text(PRICE_URL, PRICE_RAW_PATH)
    if not CONSUMPTION_RAW_PATH.exists() or CONSUMPTION_RAW_PATH.stat().st_size == 0:
        download_text(CONSUMPTION_URL, CONSUMPTION_RAW_PATH)


ROW_PATTERN = re.compile(r"<tr[^>]*>\s*(.*?)\s*</tr>", re.IGNORECASE | re.DOTALL)
CELL_PATTERN = re.compile(r"<t[dh][^>]*>(.*?)</t[dh]>", re.IGNORECASE | re.DOTALL)
TAG_PATTERN = re.compile(r"<[^>]+>")


def transform_history_table(path: Path, value_name: str) -> pd.DataFrame:
    html = path.read_text(encoding="utf-8", errors="ignore")
    rows = []
    header_found = False

    for row_match in ROW_PATTERN.finditer(html):
        cells = CELL_PATTERN.findall(row_match.group(1))
        cleaned_cells = [
            TAG_PATTERN.sub("", cell).replace("&nbsp;", "").strip()
            for cell in cells
        ]
        if cleaned_cells[:13] == ["Year", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]:
            header_found = True
            continue
        if header_found and len(cleaned_cells) == 13 and cleaned_cells[0].isdigit():
            rows.append(cleaned_cells)

    if not rows:
        raise ValueError(f"Could not parse monthly history rows from {path}")

    table = pd.DataFrame(rows, columns=["Year", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])
    month_columns = [col for col in table.columns if col in MONTH_MAP]
    long_df = table.melt(id_vars=["Year"], value_vars=month_columns, var_name="month_name", value_name=value_name)
    long_df = long_df.rename(columns={"Year": "year"})
    long_df["year"] = pd.to_numeric(long_df["year"], errors="coerce").astype("Int64")
    long_df["month"] = long_df["month_name"].map(MONTH_MAP)
    long_df["date"] = pd.to_datetime(
        {
            "year": long_df["year"].astype("Int64"),
            "month": long_df["month"].astype("Int64"),
            "day": 1,
        },
        errors="coerce",
    )
    long_df[value_name] = pd.to_numeric(
        long_df[value_name].astype(str).str.replace(",", "", regex=False).replace({"NA": pd.NA, "-": pd.NA, "W": pd.NA}),
        errors="coerce",
    )
    long_df = long_df.dropna(subset=["date"]).sort_values("date").reset_index(drop=True)
    return long_df[["date", value_name]]


def run() -> None:
    ensure_raw_downloads()

    price = transform_history_table(PRICE_RAW_PATH, "gasoline_price_nominal")
    consumption = transform_history_table(CONSUMPTION_RAW_PATH, "gasoline_consumption")

    output_dir = ensure_dir(PROCESSED_DIR / "eia")
    price_output_path = output_dir / "us_regular_gasoline_price_monthly.csv"
    consumption_output_path = output_dir / "us_finished_motor_gasoline_product_supplied_monthly.csv"

    price.to_csv(price_output_path, index=False)
    consumption.to_csv(consumption_output_path, index=False)

    print(f"Wrote {price_output_path}")
    print(f"Wrote {consumption_output_path}")


if __name__ == "__main__":
    run()
