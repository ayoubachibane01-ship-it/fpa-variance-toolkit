"""Budget vs Actual variance analysis for FP&A / management control."""
import argparse
import pandas as pd

REVENUE_ACCOUNTS = {"Revenue"}


def load(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    required = {"period", "cost_center", "account", "budget", "actual"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    return df


def compute_variances(df: pd.DataFrame, threshold_pct: float = 5.0) -> pd.DataFrame:
    out = df.copy()
    out["variance"] = out["actual"] - out["budget"]
    out["variance_pct"] = (out["variance"] / out["budget"].where(out["budget"] != 0) * 100).round(1)
    is_revenue = out["account"].isin(REVENUE_ACCOUNTS)
    favorable = (is_revenue & (out["variance"] > 0)) | (~is_revenue & (out["variance"] < 0))
    out["status"] = favorable.map({True: "Favorable", False: "Unfavorable"})
    out.loc[out["variance"] == 0, "status"] = "On budget"
    out["material"] = out["variance_pct"].abs() >= threshold_pct
    return out


def summary_by_cost_center(df: pd.DataFrame) -> pd.DataFrame:
    s = df.groupby("cost_center")[["budget", "actual", "variance"]].sum()
    s["variance_pct"] = (s["variance"] / s["budget"] * 100).round(1)
    return s.sort_values("variance", key=abs, ascending=False)


def main():
    p = argparse.ArgumentParser(description="Budget vs Actual variance analysis")
    p.add_argument("input", help="CSV with period, cost_center, account, budget, actual")
    p.add_argument("-o", "--output", default="variance_report.xlsx")
    p.add_argument("-t", "--threshold", type=float, default=5.0, help="Materiality threshold in %%")
    a = p.parse_args()

    detail = compute_variances(load(a.input), a.threshold)
    with pd.ExcelWriter(a.output) as xw:
        detail.to_excel(xw, sheet_name="Detail", index=False)
        summary_by_cost_center(detail).to_excel(xw, sheet_name="By cost center")
        detail[detail["material"]].to_excel(xw, sheet_name="Material variances", index=False)
    n = int(detail["material"].sum())
    print(f"Report written to {a.output} - {n} material variance(s) above {a.threshold}%")


if __name__ == "__main__":
    main()
