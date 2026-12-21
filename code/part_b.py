import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

import pandas as pd
from helpers import fmt, welch_test
from part_a import build_clean_data


def make_agg_table(df, key_col):
    orders = df.groupby(key_col)["delivery_min"].count()
    on_time_pct = df.groupby(key_col)["on_time"].mean() * 100.0
    mean_delivery_min = df.groupby(key_col)["delivery_min"].mean()
    table = pd.DataFrame({
        "orders": orders,
        "on_time_pct": on_time_pct,
        "mean_delivery_min": mean_delivery_min,
    })
    table = table.sort_values(by="on_time_pct", ascending=True)
    return table


def run_part_b():
    df, _ = build_clean_data()
    df = df.copy()
    df["cell"] = df["cluster"] + " | " + df["band"]

    cell_table_all = make_agg_table(df, "cell")
    cell_table = cell_table_all[cell_table_all["orders"] >= 150].copy()
    band_table = make_agg_table(df, "band")
    category_table = make_agg_table(df, "category")
    cluster_table = make_agg_table(df, "cluster")

    cell_table.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")
    band_table.to_csv("outputs/part_b_band_table.csv", index_label="band", float_format="%.4f")
    category_table.to_csv("outputs/part_b_category_table.csv", index_label="category", float_format="%.4f")
    cluster_table.to_csv("outputs/part_b_cluster_table.csv", index_label="cluster", float_format="%.4f")

    b1 = cell_table.index[0]
    b1_pct = float(cell_table.loc[b1, "on_time_pct"])
    b2 = cell_table.index[1]
    b2_pct = float(cell_table.loc[b2, "on_time_pct"])
    b3 = cell_table.index[2]
    b3_pct = float(cell_table.loc[b3, "on_time_pct"])
    b4 = cell_table.index[3]
    b4_pct = float(cell_table.loc[b4, "on_time_pct"])

    lowest_band = band_table.index[0]
    lowest_band_pct = float(band_table.loc[lowest_band, "on_time_pct"])
    lowest_category = category_table.index[0]
    lowest_category_pct = float(category_table.loc[lowest_category, "on_time_pct"])
    lowest_cluster = cluster_table.index[0]
    lowest_cluster_pct = float(cluster_table.loc[lowest_cluster, "on_time_pct"])

    top3_cells = [b1, b2, b3]
    in_bottleneck = df["cell"].isin(top3_cells)
    bottleneck_orders = int(in_bottleneck.sum())

    # Test 1: a = not in top 3 bottleneck cells, b = in top 3 bottleneck cells
    a1 = df.loc[~in_bottleneck, "delivery_min"]
    b1_series = df.loc[in_bottleneck, "delivery_min"]
    t1_mean_a, t1_mean_b, t1_t, t1_df, t1_p = welch_test(a1, b1_series)
    t1_reject = bool(t1_p < 0.05)

    # Test 2: a = Thane, b = Powai
    a2 = df.loc[df["cluster"] == "Thane", "delivery_min"]
    b2_series = df.loc[df["cluster"] == "Powai", "delivery_min"]
    t2_mean_a, t2_mean_b, t2_t, t2_df, t2_p = welch_test(a2, b2_series)
    t2_reject = bool(t2_p < 0.05)

    results = {
        "cells_with_150_or_more": int(len(cell_table)),
        "bottleneck_1": b1,
        "bottleneck_1_on_time_pct": b1_pct,
        "bottleneck_2": b2,
        "bottleneck_2_on_time_pct": b2_pct,
        "bottleneck_3": b3,
        "bottleneck_3_on_time_pct": b3_pct,
        "fourth_lowest_cell": b4,
        "fourth_lowest_on_time_pct": b4_pct,
        "lowest_band": lowest_band,
        "lowest_band_on_time_pct": lowest_band_pct,
        "lowest_category": lowest_category,
        "lowest_category_on_time_pct": lowest_category_pct,
        "lowest_cluster": lowest_cluster,
        "lowest_cluster_on_time_pct": lowest_cluster_pct,
        "bottleneck_orders": bottleneck_orders,
        "test1_mean_a": float(t1_mean_a),
        "test1_mean_b": float(t1_mean_b),
        "test1_t": float(t1_t),
        "test1_df": float(t1_df),
        "test1_p_one_tail": float(t1_p),
        "test1_reject_h0": t1_reject,
        "test2_mean_a": float(t2_mean_a),
        "test2_mean_b": float(t2_mean_b),
        "test2_t": float(t2_t),
        "test2_df": float(t2_df),
        "test2_p_one_tail": float(t2_p),
        "test2_reject_h0": t2_reject,
    }
    return results


if __name__ == "__main__":
    res = run_part_b()
    with open("outputs/part_b_results.txt", "w") as f:
        for k, v in res.items():
            f.write(f"{k} = {fmt(v)}\n")
