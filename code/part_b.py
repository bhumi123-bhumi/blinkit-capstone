"""Part B: where the 10-minute promise breaks, and is it real?

Run from the repository root:  python3 code/part_b.py
"""
import sys
sys.path.insert(0, ".")

import pandas as pd

from helpers import fmt, welch_test
from part_a import build_clean_table


def summary_table(df, key):
    """One row per value of key: orders, on_time_pct, mean_delivery_min.
    Sorted by on_time_pct ascending (worst first)."""
    table = pd.DataFrame({
        "orders": df.groupby(key)["on_time"].count(),
        "on_time_pct": df.groupby(key)["on_time"].mean() * 100,
        "mean_delivery_min": df.groupby(key)["delivery_min"].mean(),
    })
    return table.sort_values(by="on_time_pct", ascending=True)


def main():
    df, _ = build_clean_table()
    res = {}

    # B.1 - the combined key: cluster + ' | ' + band
    df["cell"] = df["cluster"] + " | " + df["band"]

    cell_table = summary_table(df, "cell")
    cell_table = cell_table[cell_table["orders"] >= 150]   # guard: tiny cells out
    band_table = summary_table(df, "band")
    category_table = summary_table(df, "category")
    cluster_table = summary_table(df, "cluster")

    cell_table.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")
    band_table.to_csv("outputs/part_b_band_table.csv", index_label="band", float_format="%.4f")
    category_table.to_csv("outputs/part_b_category_table.csv", index_label="category", float_format="%.4f")
    cluster_table.to_csv("outputs/part_b_cluster_table.csv", index_label="cluster", float_format="%.4f")

    res["cells_with_150_or_more"] = len(cell_table)

    # The three worst cells are the bottleneck patterns; the 4th is for comparison
    for i in range(3):
        res[f"bottleneck_{i + 1}"] = cell_table.index[i]
        res[f"bottleneck_{i + 1}_on_time_pct"] = cell_table["on_time_pct"].iloc[i]
    res["fourth_lowest_cell"] = cell_table.index[3]
    res["fourth_lowest_on_time_pct"] = cell_table["on_time_pct"].iloc[3]

    res["lowest_band"] = band_table.index[0]
    res["lowest_band_on_time_pct"] = band_table["on_time_pct"].iloc[0]
    res["lowest_category"] = category_table.index[0]
    res["lowest_category_on_time_pct"] = category_table["on_time_pct"].iloc[0]
    res["lowest_cluster"] = cluster_table.index[0]
    res["lowest_cluster_on_time_pct"] = cluster_table["on_time_pct"].iloc[0]

    bottleneck_cells = list(cell_table.index[:3])
    in_bottleneck = df["cell"].isin(bottleneck_cells)
    res["bottleneck_orders"] = int(in_bottleneck.sum())

    # B.2 Test 1 - a = orders NOT in the bottleneck cells, b = orders in them
    # H0: mean(a) >= mean(b)   H1: mean(a) < mean(b)   alpha = 0.05
    mean_a, mean_b, t, dof, p = welch_test(df.loc[~in_bottleneck, "delivery_min"],
                                           df.loc[in_bottleneck, "delivery_min"])
    res["test1_mean_a"] = mean_a
    res["test1_mean_b"] = mean_b
    res["test1_t"] = t
    res["test1_df"] = dof
    res["test1_p_one_tail"] = p
    res["test1_reject_h0"] = bool(p < 0.05)

    # B.2 Test 2 - control: a = Thane orders, b = Powai orders
    mean_a, mean_b, t, dof, p = welch_test(df.loc[df["cluster"] == "Thane", "delivery_min"],
                                           df.loc[df["cluster"] == "Powai", "delivery_min"])
    res["test2_mean_a"] = mean_a
    res["test2_mean_b"] = mean_b
    res["test2_t"] = t
    res["test2_df"] = dof
    res["test2_p_one_tail"] = p
    res["test2_reject_h0"] = bool(p < 0.05)

    with open("outputs/part_b_results.txt", "w") as f:
        for key, value in res.items():
            f.write(f"{key} = {fmt(value)}\n")
    print("Wrote outputs/part_b_results.txt and 4 tables")


if __name__ == "__main__":
    main()