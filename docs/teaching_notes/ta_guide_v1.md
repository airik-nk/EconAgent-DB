# TA Guide v1

This guide is for teaching assistants who need to check student work, spot common mistakes, and help keep the classroom logic consistent.

## Your job

- Check whether students use the right dataset for the right question.
- Check whether they respect the variable definitions.
- Check whether they report missingness and proxy warnings.
- Check whether they distinguish static and dynamic results.

## Package 1 checks

- `oil_consumption` should be treated as the dependent variable candidate.
- `real_oil_price` should be treated as a benchmark oil price.
- `gdp_per_capita` and `population` should be discussed as scale and income variables.
- If students add a lagged dependent variable, they should say whether they mean short-run or long-run elasticity.

## Package 2 checks

- `gasoline_consumption` should be described as an EIA product-supplied proxy.
- Students should keep nominal and real gasoline prices separate.
- Monthly seasonality should not be ignored if the specification needs it.
- Students should not interpret a simple level regression as a final demand result.

## Package 3 checks

- This package should remain optional.
- EV variables should not be mixed into the core elasticity result unless the assignment explicitly says so.
- Missing port traffic should not be interpreted as zero activity.

## Common mistakes

- Calling benchmark oil price a local retail price.
- Calling proxy gasoline consumption direct retail demand.
- Reporting one elasticity number without saying whether it is short-run or long-run.
- Mixing static and dynamic coefficients in one table without labels.
- Treating the teaching baseline as a final causal estimate.

## What to look for in a good answer

- Correct dataset choice.
- Clear unit of observation.
- Clear dependent variable.
- Explicit missingness check.
- Explicit short-run or long-run label.
- A plain-English interpretation that matches the data definition.

## Helpful TA response language

- "Please state whether this coefficient is short-run or long-run."
- "Please label the price variable as benchmark or local retail price."
- "Please explain whether gasoline consumption is a proxy or direct sales series."
- "Please keep the static and dynamic results separate."
