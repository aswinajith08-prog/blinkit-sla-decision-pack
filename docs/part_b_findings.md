# Part B — Bottleneck Diagnosis and Hypothesis Test Findings

## (a) Three Bottleneck Patterns vs. Fourth-Lowest Cell
Across all `24` cluster-by-band cells (`cells_with_150_or_more = 24`), the three worst-performing SLA bottlenecks are:
1. **`Andheri | Evening`:** **8.2627%** on-time (`472` orders, mean `13.6377` min).
2. **`Koramangala | Evening`:** **30.5785%** on-time (`484` orders, mean `11.8079` min).
3. **`Whitefield | Lunch`:** **51.4986%** on-time (`367` orders, mean `10.4741` min).

Together, these three cells account for `bottleneck_orders = 1323` orders (`1323 / 8734 = 15.1477%` of clean volume). There is a sharp structural break between the third bottleneck and the fourth-lowest cell, **`Powai | Evening`** (**70.1717%** on-time): `Whitefield | Lunch` trails `Powai | Evening` by **18.6731** percentage points (`70.1717 - 51.4986 = 18.6731`), while `Andheri | Evening` trails `Powai | Evening` by **61.9090** percentage points (`70.1717 - 8.2627 = 61.9090`).

## (b) Lowest Band, Category, and Cluster — Why Cluster Averages Hide Patterns
* **Lowest Band:** `Evening` at **54.2256%** on-time (`2757` orders, mean `10.4918` min).
* **Lowest Category:** `Fruits & Vegetables` at **62.8239%** on-time (`1891` orders, mean `9.9476` min).
* **Lowest Cluster:** `Andheri` at **64.9351%** on-time (`1463` orders, mean `9.6446` min).

Relying on cluster-level averages alone hides severe time-of-day failures: `Whitefield` looks healthy overall at **76.5722%** on-time (third-lowest cluster, right behind `Koramangala` at **71.8623%**), which completely conceals that `Whitefield | Lunch` collapses to **51.4986%** while Whitefield's Morning (**91.4956%**) and Afternoon (**91.0828%**) bands perform above 91%.

## (c) Boundary Definition Note (`on_time_pct` vs. `on_time_pct_strict`)
Across clean orders, `on_time_pct` (`delivery_min <= 10`) is **77.9025%**, whereas `on_time_pct_strict` (`delivery_min < 10`) is **65.0905%**. Because integer minute timestamps place **12.8120%** of all orders (`77.9025 - 65.0905 = 12.8120`) at exactly `10` minutes, stating "within 10 minutes" without explicitly specifying `<= 10` versus `< 10` shifts reported SLA performance by nearly 13 percentage points.

## (d) Test 1: Bottleneck Cells vs. All Other Orders
* **Hypotheses & Threshold:** One-tailed Welch two-sample t-test at `alpha = 0.05`, where group `a` is non-bottleneck orders (`n = 8734 - 1323 = 7411`) and group `b` is bottleneck orders (`n = 1323`):
  * $H_0$: $\mu_{\text{other}} \ge \mu_{\text{bottleneck}}$ (non-bottleneck orders are no faster on average than bottleneck orders).
  * $H_1$: $\mu_{\text{other}} < \mu_{\text{bottleneck}}$ (non-bottleneck orders are faster on average).
* **Result & Decision:** `test1_mean_a = 8.1374` min vs. `test1_mean_b = 12.0907` min (`test1_t = -52.8482`, `test1_df = 1676.2445`, `test1_p_one_tail = 0.0000`). Since `0.0000 < 0.05`, we **reject $H_0$** (`test1_reject_h0 = yes`).
* **Type I Error Meaning:** A Type I error here would mean concluding that the three bottleneck cells are genuinely slower than the rest of the network when their observed slowness was merely random 4-week noise, causing operations to misallocate emergency rider subsidies and dark-store staffing to clusters that do not actually have a structural deficit.
* **Post-Hoc Selection Caveat:** Because the three bottleneck cells were selected *after* inspecting the data specifically because they had the lowest on-time rates, the nominal p-value (`0.0000`) overstates the statistical evidence (selection bias / data snooping inflates the t-statistic compared to a pre-specified hypothesis test).

## (e) Test 2: Control Comparison (Thane vs. Powai)
* **Hypotheses & Decision:** One-tailed Welch test at `alpha = 0.05` comparing `Thane` (`test2_mean_a = 8.2602` min) against `Powai` (`test2_mean_b = 8.3104` min) under $H_0: \mu_{\text{Thane}} \ge \mu_{\text{Powai}}$ vs. $H_1: \mu_{\text{Thane}} < \mu_{\text{Powai}}$. With `test2_t = -0.6139`, `test2_df = 2882.7790`, and `test2_p_one_tail = 0.2697 >= 0.05`, we **fail to reject $H_0$** (`test2_reject_h0 = no`).
* **Why Failing to Reject $H_0$ Does Not Prove Equality:** Failing to reject $H_0$ means the observed `0.0502`-minute difference (`8.3104 - 8.2602 = 0.0502`) is consistent with random sampling variation at `alpha = 0.05`, not proof that the two clusters have identical true population mean delivery times.
* **Type II Error Meaning:** A Type II error here would mean failing to detect a real speed advantage in Thane over Powai when one actually exists, missing an opportunity to replicate Thane's dispatch practices in Powai.

## (f) Correlation vs. Causation and Lurking Variables
A cell-level breakdown identifies *where* SLA failures cluster in space and time (`Andheri | Evening`, `Koramangala | Evening`, `Whitefield | Lunch`), but it cannot establish *why* those cells are slow because observational group averages reflect correlation rather than causation. A plausible **lurking variable** driving both the time-band pattern and slower deliveries is localized road traffic congestion or dark-store order-batching queue depth during rush hours, which increases delivery time independently of store identity alone.
