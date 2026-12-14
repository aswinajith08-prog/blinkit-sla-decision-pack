---

### `code/part_a.py`
```python
import sys
sys.path.insert(0, ".")

import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt


def clean_cluster(val):
    s = str(val).strip().lower()
    mapping = {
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
    return mapping[s]


def clean_category(val):
    s = str(val).strip().lower().replace("and", "&")
    return s.title()


def get_hour(ts):
    return int(ts[11:13])


def get_band(hour):
    if 6 <= hour <= 10:
        return "Morning"
    elif 11 <= hour <= 14:
        return "Lunch"
    elif 15 <= hour <= 18:
        return "Afternoon"
    else:
        return "Evening"


def build_clean_data():
    df_raw = load_csv("data/orders_raw.csv")
    raw_rows = len(df_raw)

    # 1. Duplicates
    df = drop_exact_duplicates(df_raw).copy()
    rows_after_dedupe = len(df)
    duplicate_rows = raw_rows - rows_after_dedupe

    # 2. Count defects
    blank_delivery_min = int(df["delivery_min"].isna().sum())
    impossible_delivery = int((df["delivery_min"] > 90).sum())
    impossible_distance = int((df["distance_km"] > 10).sum())
    distinct_cluster_spellings_before = count_distinct(df["cluster"])
    distinct_category_spellings_before = count_distinct(df["category"])

    # 3. Standardise text
    df["cluster"] = df["cluster"].map(clean_cluster)
    df["category"] = df["category"].map(clean_category)
    distinct_cluster_after = count_distinct(df["cluster"])
    distinct_category_after = count_distinct(df["category"])

    # 4. Impossible values (medians computed before replacement)
    median_valid_delivery = float(df.loc[df["delivery_min"] <= 90, "delivery_min"].median())
    median_valid_distance = float(df.loc[df["distance_km"] <= 10, "distance_km"].median())

    df.loc[df["delivery_min"] > 90, "delivery_min"] = median_valid_delivery
    df.loc[df["distance_km"] > 10, "distance_km"] = median_valid_distance

    # 5. Blank delivery times
    df = df.dropna().copy()
    rows_clean = len(df)

    # 6. Derived columns
    df["order_date"] = pd.to_datetime(df["order_ts"]).dt.normalize()
    df["order_hour"] = df["order_ts"].map(get_hour)
    df["band"] = df["order_hour"].map(get_band)
    df["on_time"] = (df["delivery_min"] <= 10).astype(int)
    df["on_time_strict"] = (df["delivery_min"] < 10).astype(int)
    df["fruits_veg"] = (df["category"] == "Fruits & Vegetables").astype(int)
    df["evening_peak"] = (df["band"] == "Evening").astype(int)

    metrics = {
        "raw_rows": int(raw_rows),
        "duplicate_rows": int(duplicate_rows),
        "rows_after_dedupe": int(rows_after_dedupe),
        "blank_delivery_min": int(blank_delivery_min),
        "impossible_delivery": int(impossible_delivery),
        "impossible_distance": int(impossible_distance),
        "distinct_cluster_spellings_before": int(distinct_cluster_spellings_before),
        "distinct_category_spellings_before": int(distinct_category_spellings_before),
        "distinct_cluster_after": int(distinct_cluster_after),
        "distinct_category_after": int(distinct_category_after),
        "median_valid_delivery": float(median_valid_delivery),
        "median_valid_distance": float(median_valid_distance),
        "rows_clean": int(rows_clean),
        "distinct_order_dates": count_distinct(df["order_date"]),
        "orders_mumbai": int((df["city"] == "Mumbai").sum()),
        "orders_bengaluru": int((df["city"] == "Bengaluru").sum()),
        "on_time_pct": float(df["on_time"].mean() * 100.0),
        "on_time_pct_strict": float(df["on_time_strict"].mean() * 100.0),
        "mean_delivery_min": float(df["delivery_min"].mean()),
        "median_delivery_min": float(df["delivery_min"].median()),
        "fruits_veg_orders": int(df["fruits_veg"].sum()),
        "evening_peak_orders": int(df["evening_peak"].sum()),
    }
    return df, metrics


if __name__ == "__main__":
    df_raw = load_csv("data/orders_raw.csv")
    with open("outputs/fingerprint.txt", "w") as f:
        f.write(f"orders_raw.csv rows = {int(len(df_raw))}\n")
        f.write(f"sum of items = {int(df_raw['items'].sum())}\n")
        f.write(f"sum of store_id = {int(df_raw['store_id'].sum())}\n")

    _, metrics = build_clean_data()
    with open("outputs/part_a_results.txt", "w") as f:
        for k, v in metrics.items():
            f.write(f"{k} = {fmt(v)}\n")
