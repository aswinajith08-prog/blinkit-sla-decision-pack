import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

import pandas as pd
from helpers import fmt, ols_report
from part_a import build_clean_data


def run_part_c():
    df, metrics_a = build_clean_data()
    df = df.copy()

    # 1. Correlation check
    predictors_full = ["items", "distance_km", "evening_peak", "fruits_veg", "riders_per_open_order"]
    corr_mat = df[predictors_full].corr()
    corr_riders_evening_peak = float(corr_mat.loc["riders_per_open_order", "evening_peak"])
    corr_items_distance = float(corr_mat.loc["items", "distance_km"])

    # 2. Full model
    full_table, full_r2, _ = ols_report(df[predictors_full], df["delivery_min"])
    full_model_r2 = float(full_r2)
    full_model_coef_evening_peak = float(full_table.loc["evening_peak", "coef"])
    full_model_coef_riders = float(full_table.loc["riders_per_open_order", "coef"])

    # 3. Final model (drop riders_per_open_order)
    predictors_final = ["items", "distance_km", "evening_peak", "fruits_veg"]
    final_table, final_r2, model_n = ols_report(df[predictors_final], df["delivery_min"])
    final_table.to_csv("outputs/part_c_regression.csv", index_label="term", float_format="%.4f")

    coef_intercept = float(final_table.loc["intercept", "coef"])
    p_intercept = float(final_table.loc["intercept", "p_value"])
    coef_items = float(final_table.loc["items", "coef"])
    p_items = float(final_table.loc["items", "p_value"])
    coef_distance_km = float(final_table.loc["distance_km", "coef"])
    p_distance_km = float(final_table.loc["distance_km", "p_value"])
    coef_evening_peak = float(final_table.loc["evening_peak", "coef"])
    p_evening_peak = float(final_table.loc["evening_peak", "p_value"])
    coef_fruits_veg = float(final_table.loc["fruits_veg", "coef"])
    p_fruits_veg = float(final_table.loc["fruits_veg", "p_value"])

    # 4. Size three fixes
    evening_peak_orders = metrics_a["evening_peak_orders"]
    fruits_veg_orders = metrics_a["fruits_veg_orders"]

    fixes = [
        ("evening_peak_capacity", coef_evening_peak * evening_peak_orders),
        ("fruits_veg_picking", coef_fruits_veg * fruits_veg_orders),
        ("shorter_radius_0_5km", coef_distance_km * 0.5 * model_n),
    ]
    fixes_sorted = sorted(fixes, key=lambda x: x[1], reverse=True)

    # 5. Residuals by cluster
    def predict_row(row):
        return (
            coef_intercept
            + coef_items * row["items"]
            + coef_distance_km * row["distance_km"]
            + coef_evening_peak * row["evening_peak"]
            + coef_fruits_veg * row["fruits_veg"]
        )

    df["prediction"] = df.apply(predict_row, axis=1)
    df["residual"] = df["delivery_min"] - df["prediction"]

    res_by_cluster = df.groupby("cluster")["residual"].mean().sort_values(ascending=False)
    res_table = pd.DataFrame({"residual": res_by_cluster})
    res_table.to_csv("outputs/part_c_residual_by_cluster.csv", index_label="cluster", float_format="%.4f")

    flagged = sorted(res_by_cluster[res_by_cluster > 0.5].index.tolist())
    clusters_flagged_str = "; ".join(flagged) if flagged else "none"
    top_residual_cluster = res_by_cluster.index[0]
    top_residual_cluster_mean = float(res_by_cluster.iloc[0])

    results = {
        "corr_riders_evening_peak": corr_riders_evening_peak,
        "corr_items_distance": corr_items_distance,
        "full_model_r2": full_model_r2,
        "full_model_coef_evening_peak": full_model_coef_evening_peak,
        "full_model_coef_riders": full_model_coef_riders,
        "model_n": int(model_n),
        "model_r2": float(final_r2),
        "coef_intercept": coef_intercept,
        "p_intercept": p_intercept,
        "coef_items": coef_items,
        "p_items": p_items,
        "coef_distance_km": coef_distance_km,
        "p_distance_km": p_distance_km,
        "coef_evening_peak": coef_evening_peak,
        "p_evening_peak": p_evening_peak,
        "coef_fruits_veg": coef_fruits_veg,
        "p_fruits_veg": p_fruits_veg,
        "fix_rank_1": fixes_sorted[0][0],
        "fix_rank_1_minutes_saved": float(fixes_sorted[0][1]),
        "fix_rank_2": fixes_sorted[1][0],
        "fix_rank_2_minutes_saved": float(fixes_sorted[1][1]),
        "fix_rank_3": fixes_sorted[2][0],
        "fix_rank_3_minutes_saved": float(fixes_sorted[2][1]),
        "clusters_flagged_residual_gt_0_5": clusters_flagged_str,
        "top_residual_cluster": top_residual_cluster,
        "top_residual_cluster_mean": top_residual_cluster_mean,
    }
    return results


if __name__ == "__main__":
    res = run_part_c()
    with open("outputs/part_c_results.txt", "w") as f:
        for k, v in res.items():
            f.write(f"{k} = {fmt(v)}\n")
