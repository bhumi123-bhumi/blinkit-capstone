"""Part C: what drives delivery time, three fixes sized, and what the model misses.

Run from the repository root:  python3 code/part_c.py
"""
import sys
sys.path.insert(0, ".")

import pandas as pd

from helpers import fmt, ols_report
from part_a import build_clean_table

ALL_PREDICTORS = ["items", "distance_km", "evening_peak", "fruits_veg", "riders_per_open_order"]
FINAL_PREDICTORS = ["items", "distance_km", "evening_peak", "fruits_veg"]


def main():
    df, _ = build_clean_table()
    res = {}

    # C.1 step 1 - check the predictors for double counting
    corr = df[ALL_PREDICTORS].corr()
    res["corr_riders_evening_peak"] = corr.loc["riders_per_open_order", "evening_peak"]
    res["corr_items_distance"] = corr.loc["items", "distance_km"]

    # C.1 step 2 - full model with all five predictors
    full_table, full_r2, _ = ols_report(df[ALL_PREDICTORS], df["delivery_min"])
    res["full_model_r2"] = full_r2
    res["full_model_coef_evening_peak"] = full_table.loc["evening_peak", "coef"]
    res["full_model_coef_riders"] = full_table.loc["riders_per_open_order", "coef"]

    # C.1 step 3 - final model without riders_per_open_order
    table, r2, n = ols_report(df[FINAL_PREDICTORS], df["delivery_min"])
    table.to_csv("outputs/part_c_regression.csv", index_label="term", float_format="%.4f")
    res["model_n"] = n
    res["model_r2"] = r2
    for term in ["intercept"] + FINAL_PREDICTORS:
        res[f"coef_{term}"] = table.loc[term, "coef"]
        res[f"p_{term}"] = table.loc[term, "p_value"]

    # C.2 - size three fixes in minutes saved over the four weeks (pinned formulas)
    evening_peak_orders = int(df["evening_peak"].sum())
    fruits_veg_orders = int(df["fruits_veg"].sum())
    fixes = {
        "evening_peak_capacity": res["coef_evening_peak"] * evening_peak_orders,
        "fruits_veg_picking": res["coef_fruits_veg"] * fruits_veg_orders,
        "shorter_radius_0_5km": res["coef_distance_km"] * 0.5 * n,
    }
    ranked = sorted(fixes.items(), key=lambda kv: kv[1], reverse=True)
    for i, (name, minutes) in enumerate(ranked, start=1):
        res[f"fix_rank_{i}"] = name
        res[f"fix_rank_{i}_minutes_saved"] = minutes

    # C.2 - what the model misses: residual = actual - predicted
    coef = table["coef"]

    def predict(row):
        return (coef["intercept"]
                + coef["items"] * row["items"]
                + coef["distance_km"] * row["distance_km"]
                + coef["evening_peak"] * row["evening_peak"]
                + coef["fruits_veg"] * row["fruits_veg"])

    df["prediction"] = df.apply(predict, axis=1)
    df["residual"] = df["delivery_min"] - df["prediction"]
    resid_table = pd.DataFrame({"residual": df.groupby("cluster")["residual"].mean()})
    resid_table = resid_table.sort_values(by="residual", ascending=False)
    resid_table.to_csv("outputs/part_c_residual_by_cluster.csv", index_label="cluster", float_format="%.4f")

    flagged = sorted(resid_table[resid_table["residual"] > 0.5].index)
    res["clusters_flagged_residual_gt_0_5"] = "; ".join(flagged) if flagged else "none"
    res["top_residual_cluster"] = resid_table.index[0]
    res["top_residual_cluster_mean"] = resid_table["residual"].iloc[0]

    with open("outputs/part_c_results.txt", "w") as f:
        for key, value in res.items():
            f.write(f"{key} = {fmt(value)}\n")
    print("Wrote outputs/part_c_results.txt and 2 tables")


if __name__ == "__main__":
    main()