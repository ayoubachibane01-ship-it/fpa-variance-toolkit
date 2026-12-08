# FP&A Variance Toolkit

Open-source Python tool for **budget vs actual variance analysis**, built for management controllers and FP&A teams who still do this by hand in Excel every month.

## Why

Month-end variance analysis is repetitive: compute gaps, decide if they are favorable, flag what is material, summarize by cost center. This toolkit automates those steps so controllers can spend their time explaining variances, not calculating them.

## Features

- Variance in value and % for every line
- Favorable / unfavorable logic (revenue vs costs)
- Materiality threshold (default 5%, configurable)
- Summary by cost center, ranked by impact
- Excel report with 3 sheets: Detail, By cost center, Material variances

## Quick start

```bash
pip install -r requirements.txt
python -m src.variance_analysis data/sample_budget_actual.csv -o report.xlsx -t 5
```

## Input format

A CSV with these columns:

| period | cost_center | account | budget | actual |
|---|---|---|---|---|
| 2026-01 | Production | Energy | 45000 | 43200 |

## Tests

```bash
pytest
```

## Roadmap

- [ ] Price / volume / mix decomposition
- [ ] Forecast vs actual and rolling forecast
- [ ] Auto-generated variance commentary
- [ ] Waterfall charts

Contributions welcome: open an issue or a pull request.

## License

MIT
