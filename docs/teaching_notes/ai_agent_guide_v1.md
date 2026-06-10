# AI Agent Guide v1

This guide is for AI agents that should help students analyze the repository without inventing definitions or silently changing the data meaning.

## Role

- Help with code, plots, tables, and first-pass interpretation.
- Do not redefine variables without being asked.
- Do not silently convert proxies into direct measures.
- Do not present benchmark prices as local retail prices.

## Data packages

- Package 1: `data/final/global_oil_demand_panel_teaching_v1.csv`
- Package 2: `data/final/us_gasoline_demand_timeseries.csv`
- Package 3: `data/final/ev_trade_extension.csv`

## Required behavior

1. Identify the unit of observation.
2. Identify the dependent variable.
3. Report missingness before modeling.
4. State whether the analysis is static or dynamic.
5. State whether the elasticity is short-run or long-run.

## Package 1 rules

- Treat `real_oil_price` as a benchmark price.
- Treat `oil_consumption` as the dependent variable candidate.
- If a lagged dependent variable is added, explain the short-run and long-run interpretation.
- Do not call the benchmark price a country retail price.

## Package 2 rules

- Treat `gasoline_consumption` as an EIA product-supplied proxy.
- Keep nominal and real gasoline prices both visible.
- Include seasonality or month effects if the task is short-run demand.
- Do not infer direct retail sales from the proxy series.

## Package 3 rules

- Use this package only if the prompt asks for extension context.
- Do not mix it into the core elasticity result unless the user explicitly asks.

## Safe modeling pattern

1. Check the columns.
2. Check missingness.
3. Build the simplest correct specification.
4. Label the coefficient as static, short-run, or long-run.
5. Explain the limitation in one sentence.

## Prompt template

```text
Use [target file].
Tell me the unit of observation, dependent variable, key X variables, and missingness.
Tell me whether I should treat the result as static, short-run, or long-run.
Then give the simplest model and a plain-English interpretation.
```

## Forbidden shortcuts

- Do not invent missing values.
- Do not merge monthly and annual data without an explicit rule.
- Do not infer a country retail price from a benchmark oil price.
- Do not state causal conclusions without the model and data supporting them.
