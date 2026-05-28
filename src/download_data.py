from __future__ import annotations

from pathlib import Path
import csv

from utils import RAW_DIR, download_file, download_text, ensure_dir


DOWNLOAD_SPECS = [
    {
        "category": "owid",
        "name": "owid_energy",
        "url": "https://raw.githubusercontent.com/owid/energy-data/master/owid-energy-data.csv",
        "relative_path": "owid/owid_energy_data.csv",
        "type": "file",
    },
    {
        "category": "world_bank",
        "name": "wb_gdp_constant",
        "url": "https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.KD?downloadformat=csv",
        "relative_path": "world_bank/NY.GDP.MKTP.KD.zip",
        "type": "file",
    },
    {
        "category": "world_bank",
        "name": "wb_gdp_per_capita_constant",
        "url": "https://api.worldbank.org/v2/country/all/indicator/NY.GDP.PCAP.KD?downloadformat=csv",
        "relative_path": "world_bank/NY.GDP.PCAP.KD.zip",
        "type": "file",
    },
    {
        "category": "world_bank",
        "name": "wb_gni_per_capita_constant",
        "url": "https://api.worldbank.org/v2/country/all/indicator/NY.GNP.PCAP.KD?downloadformat=csv",
        "relative_path": "world_bank/NY.GNP.PCAP.KD.zip",
        "type": "file",
    },
    {
        "category": "world_bank",
        "name": "wb_population_total",
        "url": "https://api.worldbank.org/v2/country/all/indicator/SP.POP.TOTL?downloadformat=csv",
        "relative_path": "world_bank/SP.POP.TOTL.zip",
        "type": "file",
    },
    {
        "category": "world_bank",
        "name": "wb_urbanization",
        "url": "https://api.worldbank.org/v2/country/all/indicator/SP.URB.TOTL.IN.ZS?downloadformat=csv",
        "relative_path": "world_bank/SP.URB.TOTL.IN.ZS.zip",
        "type": "file",
    },
    {
        "category": "world_bank",
        "name": "wb_industry_share",
        "url": "https://api.worldbank.org/v2/country/all/indicator/NV.IND.TOTL.ZS?downloadformat=csv",
        "relative_path": "world_bank/NV.IND.TOTL.ZS.zip",
        "type": "file",
    },
    {
        "category": "world_bank",
        "name": "wb_container_port_traffic",
        "url": "https://api.worldbank.org/v2/country/all/indicator/IS.SHP.GOOD.TU?downloadformat=csv",
        "relative_path": "world_bank/IS.SHP.GOOD.TU.zip",
        "type": "file",
    },
    {
        "category": "fred",
        "name": "fred_wti",
        "url": "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DCOILWTICO",
        "relative_path": "fred/DCOILWTICO.csv",
        "type": "file",
    },
    {
        "category": "fred",
        "name": "fred_cpi",
        "url": "https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCSL",
        "relative_path": "fred/CPIAUCSL.csv",
        "type": "file",
    },
    {
        "category": "fred",
        "name": "fred_real_disposable_income",
        "url": "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DSPIC96",
        "relative_path": "fred/DSPIC96.csv",
        "type": "file",
    },
    {
        "category": "fred",
        "name": "fred_unemployment_rate",
        "url": "https://fred.stlouisfed.org/graph/fredgraph.csv?id=UNRATE",
        "relative_path": "fred/UNRATE.csv",
        "type": "file",
    },
    {
        "category": "fred",
        "name": "fred_industrial_production",
        "url": "https://fred.stlouisfed.org/graph/fredgraph.csv?id=INDPRO",
        "relative_path": "fred/INDPRO.csv",
        "type": "file",
    },
    {
        "category": "eia",
        "name": "eia_us_regular_gasoline_price_monthly_history",
        "url": "https://www.eia.gov/dnav/pet/hist/leafhandler.ashx?f=m&n=pet&s=emm_epmr_pte_nus_dpg",
        "relative_path": "eia/us_regular_gasoline_price_monthly_history.html",
        "type": "text",
    },
    {
        "category": "eia",
        "name": "eia_us_finished_motor_gasoline_product_supplied_monthly_history",
        "url": "https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?f=M&n=PET&s=MGFUPUS2",
        "relative_path": "eia/us_finished_motor_gasoline_product_supplied_monthly_history.html",
        "type": "text",
    },
    {
        "category": "owid",
        "name": "owid_ev_sales",
        "url": "https://ourworldindata.org/grapher/electric-car-sales.csv?v=1&csvType=full&useColumnShortNames=false",
        "relative_path": "owid/electric_car_sales.csv",
        "type": "file",
    },
    {
        "category": "owid",
        "name": "owid_ev_sales_share",
        "url": "https://ourworldindata.org/grapher/electric-car-sales-share.csv?v=1&csvType=full&useColumnShortNames=false",
        "relative_path": "owid/electric_car_sales_share.csv",
        "type": "file",
    },
    {
        "category": "eia_reference",
        "name": "eia_gasoline_price_reference_page",
        "url": "https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?f=W&n=PET&os=fuzzscanazstr&s=EMM_EPMR_PTE_NUS_DPG",
        "relative_path": "eia_reference/eia_gasoline_price_reference.html",
        "type": "text",
    },
    {
        "category": "eia_reference",
        "name": "eia_gasoline_consumption_reference_page",
        "url": "https://www.eia.gov/dnav/pet/pet_cons_psup_a_epm0f_vpp_mbblpd_m.htm",
        "relative_path": "eia_reference/eia_finished_motor_gasoline_product_supplied_monthly.html",
        "type": "text",
    },
]


def write_manifest(manifest_path: Path) -> None:
    ensure_dir(manifest_path.parent)
    with manifest_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["category", "name", "url", "relative_path", "type"],
        )
        writer.writeheader()
        writer.writerows(DOWNLOAD_SPECS)


def run() -> None:
    manifest_path = RAW_DIR / "download_manifest.csv"
    write_manifest(manifest_path)
    results = []

    for spec in DOWNLOAD_SPECS:
        destination = RAW_DIR / spec["relative_path"]
        already_exists = destination.exists() and destination.stat().st_size > 0
        action = "Skipping" if already_exists else "Downloading"
        print(f"{action} {spec['name']} -> {destination}")
        try:
            if spec["type"] == "file":
                download_file(spec["url"], destination)
            else:
                download_text(spec["url"], destination)
            results.append({"name": spec["name"], "status": "ok", "path": str(destination)})
        except Exception as exc:
            results.append({"name": spec["name"], "status": "failed", "path": str(destination), "error": str(exc)})
            print(f"FAILED: {spec['name']} -> {exc}")

    success_count = sum(result["status"] == "ok" for result in results)
    failure_count = sum(result["status"] == "failed" for result in results)
    print(f"Download complete. success={success_count}, failed={failure_count}")

    if failure_count:
        print("Failed items:")
        for result in results:
            if result["status"] == "failed":
                print(f"- {result['name']}: {result['error']}")


if __name__ == "__main__":
    run()
