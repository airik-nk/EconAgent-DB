# AI EMBA Oil Demand Teaching Dataset

This repository builds an AI-friendly teaching dataset for EMBA Managerial Economics x AI Collaboration, starting with oil demand analysis.

The design principle is clarity over complexity:

- Use transparent data sources.
- Preserve raw data separately from cleaned data.
- Keep variable names readable.
- Treat regressions as teaching tools, not causal proof.
- Document managerial interpretation alongside technical steps.

## Current scope

Phase 1 focuses on:

- Global oil demand panel data for country-year analysis
- U.S. gasoline demand time series for short-run elasticity teaching
- EV and shipping/trade proxy variables suggested by the literature
- Literature review and source documentation that AI agents can parse easily

Rolex is out of scope unless requested later.

## Repository structure

```text
.
|-- README.md
|-- data
|   |-- raw
|   |-- processed
|   `-- final
|-- docs
|   |-- literature
|   |-- data_dictionary
|   `-- teaching_notes
|-- notebooks
|-- outputs
|   |-- figures
|   `-- tables
`-- src
```

## Python environment

Recommended approach for this repository:

- Use the bundled Codex Python instead of the broken Windows Store `python` alias.
- Create a local virtual environment in `.venv`.
- Install dependencies from `requirements.txt`.
- Set `MPLCONFIGDIR` to a writable repo-local cache path on Windows.

Example setup on this machine:

```powershell
& 'C:\Users\vicky\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe' -m venv .venv
.venv\Scripts\python.exe -m pip install -U pip
.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:MPLCONFIGDIR="$PWD\.cache\matplotlib"
```

One-command setup:

```powershell
.\setup_python_env.ps1
```

## Initial planned outputs

1. Literature review table
2. Data source inventory
3. Data collection strategy
4. Clean dataset schemas
5. Data dictionary
6. Reproducible Python download/clean/merge scripts
7. Baseline EDA and simple regression examples
8. Class-facing README and teaching notes

## Data engineering rules

- Do not overwrite raw data.
- Store raw files in `data/raw/`.
- Store cleaned intermediate files in `data/processed/`.
- Store teaching-ready outputs in `data/final/`.
- Keep source URLs and license notes in documentation.
- Track units carefully.
- Keep both original and transformed variables when useful.
- Prefer `pandas`, `numpy`, `requests`, `statsmodels`, and `matplotlib`.

## Current documentation

- Literature review template:
  - `docs/literature/literature_review_template.md`
  - `docs/literature/literature_review_template.csv`
- Data source inventory:
  - `docs/data_dictionary/data_source_inventory.md`
  - `docs/data_dictionary/data_source_inventory.csv`
- First-pass schemas and data dictionary:
  - `docs/data_dictionary/global_oil_demand_panel_schema_v1.md`
  - `docs/data_dictionary/us_gasoline_demand_timeseries_schema_v1.md`
  - `docs/data_dictionary/data_dictionary_v1.md`

## Layer 1 status

Current Layer 1 outputs available in this repository:

- `data/final/global_oil_demand_panel.csv`
- `data/final/global_oil_demand_panel_teaching_v1.csv`
- `docs/teaching_notes/global_oil_panel_validation_summary_v1.md`
- `outputs/tables/global_oil_panel_variable_coverage_v1.csv`
- `outputs/tables/global_oil_panel_period_coverage_v1.csv`

These files support:

- cross-country oil demand teaching examples
- income elasticity discussion
- first-pass price sensitivity discussion using benchmark oil prices
- validation of coverage and teaching-sample design

## Layer 2 status

Current Layer 2 outputs available in this repository:

- `data/final/us_gasoline_demand_timeseries.csv`
- `docs/teaching_notes/us_gasoline_timeseries_validation_summary_v1.md`
- `outputs/tables/us_gasoline_variable_coverage_v1.csv`
- `outputs/tables/us_gasoline_period_coverage_v1.csv`

These files support:

- short-run gasoline demand teaching
- real versus nominal gasoline price examples
- macro-control examples using income, unemployment, and industrial production
- validation of coverage and reduced-form teaching use

## Layer 3 status

Current Layer 3 outputs available in this repository:

- `data/final/ev_trade_extension.csv`
- `docs/teaching_notes/teaching_package_design_v1.md`

These files support:

- EV adoption discussion
- shipping / trade proxy discussion
- a lightweight extension package for AI-agent-assisted analysis

## First-pass workflow

Suggested script order:

1. `python src/download_data.py`
2. `python src/clean_owid_energy.py`
3. `python src/clean_world_bank.py`
4. `python src/clean_fred.py`
5. `python src/clean_eia.py`
6. `python src/merge_global_oil_panel.py`
7. `python src/validate_global_oil_panel.py`
8. `python src/merge_us_gasoline_timeseries.py`
9. `python src/validate_us_gasoline_timeseries.py`
10. `python src/merge_ev_trade_extension.py`

Expected outputs:

- `data/final/global_oil_demand_panel.csv`
- `data/final/global_oil_demand_panel_teaching_v1.csv`
- `data/final/us_gasoline_demand_timeseries.csv`
- `data/final/ev_trade_extension.csv`

## Important modeling cautions

- Do not overclaim causality.
- Distinguish correlation from elasticity and causal effects.
- Be careful with price endogeneity.
- Separate short-run from long-run elasticity analysis.
- Be cautious when combining global oil price series with year fixed effects.
- Always include a managerial interpretation for class use.

## Next build steps

1. Finalize exact download scripts for the core public sources.
2. Populate the literature review table with the first batch of papers and reports.
3. Build cleaned Layer 1 and Layer 2 schemas into reproducible Python pipelines.
4. Add baseline EDA notebooks for teaching.
