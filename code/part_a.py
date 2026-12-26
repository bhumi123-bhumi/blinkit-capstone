"""Part A: load, fingerprint and clean the Blinkit order data.

Run from the repository root:  python3 code/part_a.py
Parts B and C import build_clean_table() from this file.
"""
import sys
sys.path.insert(0, ".")

import pandas as pd

from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

RAW_PATH = "data/orders_raw.csv"

# Step 3 lookup table: cleaned-up raw spelling -> standard cluster name
CLUSTER_LOOKUP = {
    "andheri": "Andheri",
    "andheri w": "Andheri",
    "powai": "Powai",
    "thane": "Thane",
    "koramangala": "Koramangala",
    "kormangala": "Koramangala",
    "whitefield": "Whitefield",
    "white field": "Whitefield",
    "hsr": "HSR Layout",
    "hsr layout": "HSR Layout",
}

def clean_cluster(text):
    """Strip spaces, lower-case, then look the spelling up in the table."""
    return CLUSTER_LOOKUP[text.strip().lower()]


def clean_category(text):
    """Strip spaces, lower-case, replace 'and' by '&', then Title Case."""
    return text.strip().lower().replace(" and ", " & ").title()


def hour_from_ts(ts):
    """'2026-10-12 19:05:33' -> 19 (characters 11 and 12 of the text)."""
    return int(ts[11:13])


def band_from_hour(hour):
    if 6 <= hour <= 10:
        return "Morning"
    if 11 <= hour <= 14:
        return "Lunch"
    if 15 <= hour <= 18:
        return "Afternoon"
    return "Evening"  # 19-22 (the data only has hours 6-22)

def build_clean_table():
    """Apply the pinned cleaning rules in order.
    Returns (clean DataFrame, dict of Part A results in the required key order)."""
    res = {}

    raw = load_csv(RAW_PATH)
    res["raw_rows"] = len(raw)

    # Step 1 - drop exact duplicates, keep the first one, keep row order
    df = drop_exact_duplicates(raw).copy()
    res["duplicate_rows"] = len(raw) - len(df)
    res["rows_after_dedupe"] = len(df)

    # Step 2 - count the defects (after de-dupe, before any fix)
    res["blank_delivery_min"] = int(df["delivery_min"].isna().sum())
    res["impossible_delivery"] = int((df["delivery_min"] > 90).sum())
    res["impossible_distance"] = int((df["distance_km"] > 10).sum())
    res["distinct_cluster_spellings_before"] = count_distinct(df["cluster"])
    res["distinct_category_spellings_before"] = count_distinct(df["category"])
    
    # Step 3 - standardise the text
    df["cluster"] = df["cluster"].map(clean_cluster)
    df["category"] = df["category"].map(clean_category)
    res["distinct_cluster_after"] = count_distinct(df["cluster"])
    res["distinct_category_after"] = count_distinct(df["category"])

    # Step 4 - medians of the VALID values, computed BEFORE replacing anything
    # (blank delivery_min is neither valid nor impossible: NaN fails both tests)
    median_delivery = df.loc[df["delivery_min"] <= 90, "delivery_min"].median()
    median_distance = df.loc[df["distance_km"] <= 10, "distance_km"].median()
    res["median_valid_delivery"] = median_delivery
    res["median_valid_distance"] = median_distance
    df.loc[df["delivery_min"] > 90, "delivery_min"] = median_delivery
    df.loc[df["distance_km"] > 10, "distance_km"] = median_distance
    
    # Step 5 - drop rows with no delivery time (the only column with blanks)
    df = df.dropna(subset=["delivery_min"]).copy()
    res["rows_clean"] = len(df)

    # Step 6 - derived columns
    df["order_date"] = pd.to_datetime(df["order_ts"]).dt.normalize()
    df["order_hour"] = df["order_ts"].map(hour_from_ts)
    df["band"] = df["order_hour"].map(band_from_hour)
    df["on_time"] = (df["delivery_min"] <= 10).astype(int)
    df["on_time_strict"] = (df["delivery_min"] < 10).astype(int)
    df["fruits_veg"] = (df["category"] == "Fruits & Vegetables").astype(int)
    df["evening_peak"] = (df["band"] == "Evening").astype(int)
    
    # Summary numbers on the clean rows
    res["distinct_order_dates"] = count_distinct(df["order_date"])
    res["orders_mumbai"] = int((df["city"] == "Mumbai").sum())
    res["orders_bengaluru"] = int((df["city"] == "Bengaluru").sum())
    res["on_time_pct"] = df["on_time"].mean() * 100
    res["on_time_pct_strict"] = df["on_time_strict"].mean() * 100
    res["mean_delivery_min"] = df["delivery_min"].mean()
    res["median_delivery_min"] = df["delivery_min"].median()
    res["fruits_veg_orders"] = int(df["fruits_veg"].sum())
    res["evening_peak_orders"] = int(df["evening_peak"].sum())

    return df, res


def fingerprint_lines():
    raw = load_csv(RAW_PATH)
    return [
        f"orders_raw.csv rows = {len(raw)}",
        f"sum of items = {int(raw['items'].sum())}",
        f"sum of store_id = {int(raw['store_id'].sum())}",
    ]


if __name__ == "__main__":
    lines = fingerprint_lines()
    with open("outputs/fingerprint.txt", "w") as f:
        f.write("\n".join(lines) + "\n")

    clean, results = build_clean_table()
    with open("outputs/part_a_results.txt", "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")

    print("\n".join(lines))
    print("Wrote outputs/fingerprint.txt and outputs/part_a_results.txt")