import pandas as pd
from src.variance_analysis import compute_variances


def test_cost_overrun_is_unfavorable():
    df = pd.DataFrame([{"period": "2026-01", "cost_center": "X", "account": "Energy", "budget": 100, "actual": 110}])
    r = compute_variances(df).iloc[0]
    assert r["variance"] == 10 and r["status"] == "Unfavorable" and r["material"]


def test_revenue_above_budget_is_favorable():
    df = pd.DataFrame([{"period": "2026-01", "cost_center": "X", "account": "Revenue", "budget": 100, "actual": 102}])
    r = compute_variances(df).iloc[0]
    assert r["status"] == "Favorable" and not r["material"]
