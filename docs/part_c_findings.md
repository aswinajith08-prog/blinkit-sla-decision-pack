# Part C — Regression Drivers, Sizing of Fixes, and Operational Recommendation

## (a) Prioritized Recommendations vs. Pure Minutes-Saved Ranking
In pure 4-week minutes saved across all `model_n = 8734` clean orders, the OLS model ranks the three fixes as:
1. **`shorter_radius_0_5km`:** **9028.5037 minutes saved** (`2.0674 * 0.5 * 8734 = 9028.5037`), cutting `0.5` km off every order across all clusters and hours.
2. **`evening_peak_capacity`:** **7017.7456 minutes saved** (`2.5454 * 2757 = 7017.7456`), eliminating the evening peak penalty across `2757` evening orders.
3. **`fruits_veg_picking`:** **2960.5123 minutes saved** (`1.5656 * 1891 = 2960.5123`), eliminating the produce picking delay across `1891` `Fruits & Vegetables` orders.

**Recommended Execution Priority (Differs from Raw Minutes-Saved Rank):**
1. **Priority 1 — `evening_peak_capacity` (7017.7456 min saved):** Although second in network-wide minutes saved, Part B proves that the 10-minute SLA collapse is acutely concentrated in evening peak hours (`Evening` on-time rate is **54.2256%**, with `Andheri | Evening` at **8.2627%** and `Koramangala | Evening` at **30.5785%**). Adding peak rider capacity directly attacks the two worst bottlenecks (`956` combined orders in those two cells alone) and can be deployed immediately via shift incentives without real-estate changes.
2. **Priority 2 — `fruits_veg_picking` (2960.5123 min saved):** `Fruits & Vegetables` is the worst product category (**62.8239%** on-time vs. **>81.8%** for all other categories), adding **1.5656 minutes** per order (`p_fruits_veg = 0.0000`). Pre-packing standard produce SKUs and dedicating rapid-pick bins at high-volume stores is a low-cost dark-store process fix that immediately recovers margin on `1891` orders.
3. **Priority 3 — `shorter_radius_0_5km` (9028.5037 min saved):** While reducing delivery radius by `0.5` km yields the largest total minute reduction (`coef_distance_km = 2.0674` min/km, `p_distance_km = 0.0000`), shrinking trade areas across all 12 stores either sacrifices order volume/revenue or requires opening new dark stores—making it a slower, capital-intensive medium-term lever rather than an immediate operational fix.

## (b) Full Model vs. Final Model (Multicollinearity Diagnosis)
In the 5-predictor full model (`full_model_r2 = 0.6792`), `riders_per_open_order` enters with a **positive** coefficient (`full_model_coef_riders = 0.2662`), which wrongly implies that having *more* riders per open order makes deliveries slower. This sign reversal occurs because `riders_per_open_order` and `evening_peak` have a near-perfect negative correlation of **`corr_riders_evening_peak = -0.9607`** (exceeding the `0.70` multicollinearity threshold, whereas `corr_items_distance = -0.0158` shows no collinearity). Because rider supply drops mechanically whenever evening demand surges, including both variables causes severe variance inflation and distorts the rider coefficient; dropping `riders_per_open_order` leaves $R^2$ virtually unchanged (`model_r2 = 0.6790` vs. `0.6792`) while yielding stable, interpretable coefficients (`coef_evening_peak = 2.5454`, `p_evening_peak = 0.0000`).

## (c) Flagged Cluster Residual and Model Limits
Evaluating mean residuals (`delivery_min - prediction`) by cluster flags **`Andheri`** (`clusters_flagged_residual_gt_0_5 = Andheri`, `top_residual_cluster_mean = 0.9345` minutes above the `0.5`-minute threshold), while `Koramangala` (`0.3145`) and `Whitefield` (`0.1895`) remain below `+0.5` minutes and `Powai` (`-0.4657`), `HSR Layout` (`-0.4916`), and `Thane` (`-0.4986`) run faster than predicted. A positive mean residual of `+0.9345` minutes in Andheri demonstrates that order size, distance, evening peak status, and produce category do not capture Andheri's full slowness—pointing to an unmeasured **lurking variable** (such as severe evening traffic bottlenecks or store-level dispatch congestion specific to Andheri).

## (d) Randomised A/B Experiment for Priority 1 (`evening_peak_capacity`)
* **Unit of Randomisation:** Store-day evening shifts (`19:00–22:59`) across the 12 dark stores (stratified by cluster and day of week) over a 4-week test window.
* **Control vs. Test Groups:** **Control group** operates under baseline evening rider staffing schedules; **Test group** receives surge-incentivised dedicated evening riders targeting non-peak rider-to-order ratios.
* **Primary Metric:** Cluster-evening on-time delivery rate (`on_time_pct`, share of orders with `delivery_min <= 10`) and mean `delivery_min`.
* **Hypotheses & Alpha:** One-tailed test at `alpha = 0.05`:
  * $H_0$: $\mu_{\text{test}} \ge \mu_{\text{control}}$ (added evening rider capacity does not reduce mean delivery time).
  * $H_1$: $\mu_{\text{test}} < \mu_{\text{control}}$ (added evening rider capacity reduces mean delivery time).
* **Causation Caveat:** Because the `2.5454`-minute `evening_peak` coefficient in our OLS model is estimated from observational data (where evening hours coincide with peak traffic and kitchen/store congestion), adding riders alone may recover less than the full `2.5454` minutes per order if dark-store packing queues or road gridlock remain binding constraints.
