# Teacher Guide v1

This guide is for instructors who need the repository to function as a teaching extension of the textbook logic.

## Teaching goal

- Use the same public-data backbone as the textbook theme.
- Keep the data transparent enough that students can inspect the logic.
- Show short-run versus long-run interpretation without adding new datasets.

## Core packages

- Package 1: cross-country oil demand panel
- Package 2: U.S. monthly gasoline demand series
- Package 3: optional extension for EV and trade

## Recommended teaching order

1. Start with Package 1 and the static demand picture.
2. Introduce income elasticity with a log-log model.
3. Add lagged demand to explain adjustment and long-run effects.
4. Move to Package 2 for short-run gasoline demand.
5. Use Package 3 only after students understand the core elasticity logic.

## Key teaching messages

- `real_oil_price` is a benchmark price.
- `gasoline_consumption` is an EIA proxy.
- The repo extends textbook logic; it does not claim to reproduce textbook coefficients exactly.
- The dynamic layer is a teaching device for short-run and long-run interpretation.

## What to emphasize in class

- Static correlation is not the same as dynamic adjustment.
- Benchmark price is not the same as a local retail price.
- Proxy consumption is useful, but it is not the same as direct retail demand.
- Students should always state whether an elasticity is short-run or long-run.

## Suggested classroom structure

### Package 1

- Begin with cross-country graphs.
- Then show a fixed-effects panel regression.
- Then introduce lagged consumption for partial adjustment.

### Package 2

- Begin with monthly graphs and seasonality.
- Then show a reduced-form demand regression.
- Then discuss how trend and seasonality can distort elasticity.

### Package 3

- Use as a post-core extension.
- Frame it as structural change and substitution, not as the main elasticity result.

## Cautions

- Do not present the benchmark oil price as a country retail price.
- Do not present the gasoline proxy as direct consumer purchases.
- Do not force a full year fixed effect on the common benchmark price.
- Do not treat the baseline dynamic extension as a final published estimate.

## Suggested instructor language

- "This is a teaching-oriented extension of the textbook logic."
- "The elasticity results are benchmarks for discussion unless the model is explicitly dynamic."
- "We use transparent public data, not a hidden proprietary sample."
