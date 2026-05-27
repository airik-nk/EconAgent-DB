# Data Source Inventory

This inventory is a first-pass shortlist of public sources for the oil demand teaching dataset.

Assumptions used in this version:

- Preference is given to sources with stable public URLs, documentation, and broad teaching usability.
- When an API requires a key or more route design work, the documentation page is listed now and the exact scripted endpoint can be finalized in the next build step.
- For shipping variables, a practical proxy may be more teachable than a niche fuel-consumption series with difficult licensing.

## Priority 1: Core Global Oil Demand Panel

| Layer | Variable group | Source | Download type | Exact URL | Notes |
|---|---|---|---|---|---|
| Layer 1 | Oil consumption and related energy variables | Our World in Data Energy Dataset | CSV | `https://raw.githubusercontent.com/owid/energy-data/master/owid-energy-data.csv` | Good starting point for country-year panel construction. |
| Layer 1 | GDP, GDP per capita | World Bank WDI | CSV ZIP | `https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.KD?downloadformat=csv` | Real GDP, constant prices. |
| Layer 1 | Population | World Bank WDI | CSV ZIP | `https://api.worldbank.org/v2/country/all/indicator/SP.POP.TOTL?downloadformat=csv` | Standard cross-country population series. |
| Layer 1 | Urbanization | World Bank WDI | CSV ZIP | `https://api.worldbank.org/v2/country/all/indicator/SP.URB.TOTL.IN.ZS?downloadformat=csv` | Urban population as percent of total population. |
| Layer 1 | Industry share | World Bank WDI | CSV ZIP | `https://api.worldbank.org/v2/country/all/indicator/NV.IND.TOTL.ZS?downloadformat=csv` | Industry value added as percent of GDP. |
| Layer 1 | GNI per capita | World Bank WDI | CSV ZIP | `https://api.worldbank.org/v2/country/all/indicator/NY.GNP.PCAP.KD?downloadformat=csv` | Useful income proxy for development comparisons. |
| Layer 1 | Global oil price benchmark | FRED | CSV | `https://fred.stlouisfed.org/graph/fredgraph.csv?id=DCOILWTICO` | Daily WTI series; annual aggregation will be needed for Layer 1. |
| Layer 1 | CPI deflator for U.S.-based real-price conversion | FRED | CSV | `https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCSL` | Practical first-pass deflator for teaching; not country-specific. |

## Priority 2: U.S. Gasoline Demand Time Series

| Layer | Variable group | Source | Download type | Exact URL | Notes |
|---|---|---|---|---|---|
| Layer 2 | Gasoline price | EIA retail gasoline price page | Download page / API doc | `https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?f=W&n=PET&os=fuzzscanazstr&s=EMM_EPMR_PTE_NUS_DPG` | Weekly U.S. regular gasoline price history page; good for quick manual validation. |
| Layer 2 | Gasoline price API documentation | EIA Open Data | API browser | `https://www.eia.gov/opendata/browser/petroleum/pri` | Exact API route selection still needs implementation review. |
| Layer 2 | Gasoline consumption proxy: finished motor gasoline product supplied | EIA product supplied page | Download page / API doc | `https://www.eia.gov/dnav/pet/pet_cons_psup_a_epm0f_vpp_mbblpd_a.htm` | Annual page confirms series concept and units. |
| Layer 2 | Petroleum consumption API documentation | EIA Open Data | API browser | `https://www.eia.gov/opendata/index.php/browser/petroleum/` | Needed for scripted U.S. gasoline consumption pulls. |
| Layer 2 | CPI | FRED | CSV | `https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCSL` | Monthly CPI for real gasoline price conversion. |
| Layer 2 | Real disposable income | FRED | CSV | `https://fred.stlouisfed.org/graph/fredgraph.csv?id=DSPIC96` | Monthly real disposable personal income. |
| Layer 2 | Unemployment rate | FRED | CSV | `https://fred.stlouisfed.org/graph/fredgraph.csv?id=UNRATE` | Standard macro control. |
| Layer 2 | Industrial production | FRED | CSV | `https://fred.stlouisfed.org/graph/fredgraph.csv?id=INDPRO` | Practical business-cycle proxy. |

## Priority 3: EV Variables

| Layer | Variable group | Source | Download type | Exact URL | Notes |
|---|---|---|---|---|---|
| Layer 3 | EV sales | OWID grapher | CSV | `https://ourworldindata.org/grapher/electric-car-sales.csv?v=1&csvType=full&useColumnShortNames=false` | Easy public access, derived from IEA. |
| Layer 3 | EV share of new car sales | OWID grapher | CSV | `https://ourworldindata.org/grapher/electric-car-sales-share.csv?v=1&csvType=full&useColumnShortNames=false` | Very teachable for substitution stories. |
| Layer 3 | EV stock, charging, oil displacement | IEA Global EV Data Explorer | Data explorer / downloadable dataset | `https://www.iea.org/data-and-statistics/data-tools/global-ev-data-explorer` | Richer source, but script design depends on explorer download structure. |

## Priority 4: Shipping / Trade Proxies

| Layer | Variable group | Source | Download type | Exact URL | Notes |
|---|---|---|---|---|---|
| Layer 3 | Container port traffic | World Bank WDI | CSV ZIP | `https://api.worldbank.org/v2/country/all/indicator/IS.SHP.GOOD.TU?downloadformat=csv` | Strong cross-country trade activity proxy. |
| Layer 3 | Liner shipping connectivity | UNCTAD | Portal / profile output | `https://unctadstat.unctad.org` | Important conceptually, but scripted bulk download still needs review. |
| Layer 3 | U.S. industrial production | FRED | CSV | `https://fred.stlouisfed.org/graph/fredgraph.csv?id=INDPRO` | Good fallback proxy for cyclical freight and fuel demand. |

## Recommended first implementation order

1. OWID energy
2. World Bank WDI indicators
3. FRED macro and price series
4. EIA gasoline price and product supplied
5. OWID EV series
6. Shipping proxy variables

## Known limitations

- WTI is a U.S. benchmark, not a country-specific retail oil price.
- World Bank indicators have uneven country coverage for some structural variables.
- EIA series selection needs one more validation pass before scripting.
- IEA EV explorer is rich but may not be as script-friendly as OWID mirrors.
- Shipping fuel demand is harder to source consistently than shipping activity proxies.
