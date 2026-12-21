# Grounding Pack — Blinkit Delivery SLA Diagnostic (Mumbai & Bengaluru)

## 1. Verified Grounding Data
1. **Clean Order Volume & City Split (`outputs/part_a_results.txt`):** `rows_clean = 8734` clean orders across `distinct_order_dates = 28` days (`4349` in Mumbai, `4385` in Bengaluru), after removing `duplicate_rows = 60` exact duplicates and `blank_delivery_min = 266` rows with missing delivery times.
2. **Overall 10-Minute SLA Rate (`outputs/part_a_results.txt`):** `on_time_pct = 77.9025%` (`delivery_min <= 10`), while strict SLA (`delivery_min < 10`) is `on_time_pct_strict = 65.0905%`, `mean_delivery_min = 8.7362` minutes, and `median_delivery_min = 9.0000` minutes.
3. **Top Three Cluster-by-Band Bottlenecks (`outputs/part_b_results.txt` & `outputs/part_b_cell_table.csv`):**
   * `bottleneck_1`: `Andheri | Evening` — `8.2627%` on-time (`472` orders, mean `13.6377` min).
   * `bottleneck_2`: `Koramangala | Evening` — `30.5785%` on-time (`484` orders, mean `11.8079` min).
   * `bottleneck_3`: `Whitefield | Lunch` — `51.4986%` on-time (`367` orders, mean `10.4741` min).
   * Combined bottleneck volume: `bottleneck_orders = 1323` orders.
4. **Fourth-Lowest Cell Separation (`outputs/part_b_results.txt`):** `fourth_lowest_cell = Powai | Evening` at `70.1717%` on-time (`18.6731` percentage points higher than `Whitefield | Lunch`).
5. **Worst Single Dimensions (`outputs/part_b_results.txt`):** `lowest_band = Evening` (`54.2256%` on-time across `2757` orders), `lowest_category = Fruits & Vegetables` (`62.8239%` on-time across `1891` orders), and `lowest_cluster = Andheri` (`64.9351%` on-time across `1463` orders).
6. **Hypothesis Test Outcomes (`outputs/part_b_results.txt`):**
   * **Test 1 (Non-bottleneck vs. bottleneck orders):** `test1_mean_a = 8.1374` min vs. `test1_mean_b = 12.0907` min, `test1_t = -52.8482`, `test1_p_one_tail = 0.0000` (`test1_reject_h0 = yes` at `alpha = 0.05`).
   * **Test 2 (Control comparison Thane vs. Powai):** `test2_mean_a = 8.2602` min vs. `test2_mean_b = 8.3104` min, `test2_t = -0.6139`, `test2_p_one_tail = 0.2697` (`test2_reject_h0 = no` at `alpha = 0.05`).
7. **Final OLS Regression Drivers (`outputs/part_c_results.txt` & `outputs/part_c_regression.csv`):** Fitted on `model_n = 8734` orders (`model_r2 = 0.6790`) after dropping `riders_per_open_order` due to multicollinearity with `evening_peak` (`corr_riders_evening_peak = -0.9607`):
   * `coef_intercept = 2.4396` min (`p = 0.0000`)
   * `coef_items = 0.3472` min/item (`p = 0.0000`)
   * `coef_distance_km = 2.0674` min/km (`p = 0.0000`)
   * `coef_evening_peak = 2.5454` min (`p = 0.0000`)
   * `coef_fruits_veg = 1.5656` min (`p = 0.0000`)
8. **Sized Candidate Fixes (`outputs/part_c_results.txt`):**
   * `fix_rank_1 = shorter_radius_0_5km`: `9028.5037` minutes saved (`2.0674 * 0.5 * 8734`).
   * `fix_rank_2 = evening_peak_capacity`: `7017.7456` minutes saved (`2.5454 * 2757`).
   * `fix_rank_3 = fruits_veg_picking`: `2960.5123` minutes saved (`1.5656 * 1891`).
9. **Unexplained Cluster Residuals (`outputs/part_c_results.txt` & `outputs/part_c_residual_by_cluster.csv`):** `clusters_flagged_residual_gt_0_5 = Andheri` (`top_residual_cluster_mean = 0.9345` min); other clusters are `Koramangala` (`0.3145`), `Whitefield` (`0.1895`), `Powai` (`-0.4657`), `HSR Layout` (`-0.4916`), and `Thane` (`-0.4986`).

## 2. Decision Guidelines
1. **Never Judge a Cluster by Its City or Overall Average Alone:** Always inspect `cluster | band` cells, because healthy overall cluster averages (such as Whitefield at `76.5722%`) conceal acute single-band breakdowns (`Whitefield | Lunch` at `51.4986%`).
2. **Require Both Statistical Significance and Operational Practicality:** Only treat differences passing Welch's test at `alpha = 0.05` as statistically real, and note post-hoc selection bias when interpreting Test 1 (`p = 0.0000`). Do not interpret `p >= 0.05` (Test 2, `p = 0.2697`) as proof of equality.
3. **Balance Raw Minutes Saved Against Bottleneck Concentration and Execution Speed:** Do not rank fixes solely by total network minutes saved (`shorter_radius_0_5km` = `9028.5037` min) when an immediate operational lever (`evening_peak_capacity` = `7017.7456` min) directly resolves the two worst SLA failures (`Andheri | Evening` and `Koramangala | Evening`) without sacrificing coverage or requiring new dark stores.
4. **Acknowledge Model Residuals and Causal Limits:** Regression coefficients measure observational association, not guaranteed experimental lift; when a cluster shows an unexplained residual above `+0.5` minutes (`Andheri` at `+0.9345` min), flag that local root causes remain unknown and require field investigation or an A/B test.
