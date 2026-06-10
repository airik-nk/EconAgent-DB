# Student Guide v1

This guide is for students who should be able to open the data, understand the variables, and start analysis without first learning the whole data-engineering pipeline.

## What to use

- Package 1: `data/final/global_oil_demand_panel_teaching_v1.csv`
- Package 2: `data/final/us_gasoline_demand_timeseries.csv`
- Package 3: `data/final/ev_trade_extension.csv` only as an extension

## Main idea

- Package 1 is for cross-country oil demand.
- Package 2 is for short-run U.S. gasoline demand.
- Package 3 is for energy transition and trade discussion after the core lessons.

## What to remember

- `real_oil_price` is a benchmark oil price, not a country retail price.
- `gasoline_consumption` is an EIA product-supplied proxy, not direct retail sales.
- Elasticity should always be labeled as short-run or long-run when possible.

## Simple workflow

1. Open the package assigned by the instructor.
2. Check the unit of observation.
3. Check the dependent variable.
4. Check missingness.
5. Start with plots before regression.
6. Move from static relationships to dynamic adjustment only after the basic graph is understood.

## Package 1

Use this package to learn:

- country comparisons
- income elasticity intuition
- cross-country demand patterns

Suggested first questions:

- Which countries consume more oil?
- How does oil consumption change with income?
- What happens if we add a lagged dependent variable?

## Package 2

Use this package to learn:

- short-run gasoline demand
- monthly time-series intuition
- nominal versus real price
- recession and COVID effects

Suggested first questions:

- Does gasoline consumption move with the real price?
- How do income and unemployment matter?
- Does seasonality matter?

## Package 3

Use this package only after the core lessons.

Suggested first questions:

- Are EV sales rising where oil demand might be changing?
- Is port traffic a useful proxy for trade activity?

## Good student rules

- Do not treat benchmark oil price as a local retail price.
- Do not drop the proxy warning when interpreting gasoline consumption.
- Do not call a baseline regression a final causal result unless the instructor says so.
- Ask the AI agent for help with code, but keep the economic interpretation yourself.
