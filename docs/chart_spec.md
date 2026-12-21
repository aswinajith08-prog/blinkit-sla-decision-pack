# Dashboard & Chart Specification — Blinkit 10-Minute SLA Diagnostic

## Chart 1: Cluster-by-Band SLA Heatmap (Where the 10-Minute Promise Breaks)
* **Question Answered:** Which specific dark-store cluster and time-of-day combinations are breaking the 10-minute SLA promise?
* **Chart Type & Rule:** **Matrix Heatmap** (justified by the *Comparison* rule across two categorical dimensions—6 clusters by 4 time bands—allowing rapid visual isolation of localized outliers that single-dimension bar averages obscure).
* **Axes & Units:**
  * **X-Axis:** Time-of-Day Band (`Morning`, `Lunch`, `Afternoon`, `Evening` — categorical time windows).
  * **Y-Axis:** Dark-Store Cluster (`Andheri`, `Koramangala`, `Whitefield`, `Powai`, `HSR Layout`, `Thane` — ordered top-to-bottom by overall cluster `on_time_pct` ascending).
  * **Cell Value:** On-time delivery rate (`on_time_pct`, percentage `%` of orders delivered in `<= 10` minutes).
* **Baseline & Lie Factor:** Because color encoding maps continuous percentages (`8.2627%` to `92.6056%`) rather than bar lengths, a zero-baseline axis is not applicable; however, the color ramp is anchored linearly from `0%` to `100%` (rather than truncating at `50%–95%`) so color intensity does not exaggerate moderate differences (`Lie Factor = 1.0`).
* **Color Encoding:** Single-hue sequential color-blind-friendly palette (light-to-dark **Cividis / Blue** saturation scale for ordered magnitude: pale blue for `>85%` compliance, deep saturated navy/amber-alert border for `<55%` bottlenecks; no rainbow palette).
* **Table of Values (`outputs/part_b_cell_table.csv`):**

| Cluster | Morning (`on_time_pct`) | Lunch (`on_time_pct`) | Afternoon (`on_time_pct`) | Evening (`on_time_pct`) |
| :--- | :---: | :---: | :---: | :---: |
| **Andheri** | 91.9192% | 92.0424% | 91.7981% | **8.2627%** |
| **Koramangala** | 92.4290% | 90.9320% | 92.6056% | **30.5785%** |
| **Whitefield** | 91.4956% | **51.4986%** | 91.0828% | 75.5294% |
| **Powai** | 92.0635% | 90.4762% | 90.2878% | 70.1717% |
| **HSR Layout** | 89.5425% | 91.4439% | 91.8239% | 72.0524% |
| **Thane** | 89.9408% | 90.2375% | 91.7857% | 73.0088% |

---

## Chart 2: Horizontal Bar Chart of Regression-Sized Operational Fixes (What to Fix First)
* **Question Answered:** How many total delivery minutes would each candidate operational fix save over a 4-week period, and how does raw volume impact compare with operational execution priority?
* **Chart Type & Rule:** **Horizontal Bar Chart** (justified by the *Comparison* rule for ranking discrete interventions by quantitative magnitude with long text labels).
* **Axes & Units:**
  * **X-Axis:** Estimated 4-Week Minutes Saved (`minutes`, continuous from `0` to `10,000` min).
  * **Y-Axis:** Candidate Fix (`shorter_radius_0_5km`, `evening_peak_capacity`, `fruits_veg_picking` — sorted descending by minutes saved).
* **Baseline & Lie Factor:** The X-axis **must start at zero (`0` minutes)** because bar length encodes total minutes saved; truncating the baseline would visually overstate the gap between `evening_peak_capacity` (`7017.7456` min) and `fruits_veg_picking` (`2960.5123` min) (`Lie Factor > 1.0`).
* **Color Encoding:** Distinct color-blind-safe categorical hues (Okabe-Ito palette) distinguishing immediate operational deployment (`#0072B2` Blue for Priority 1 `evening_peak_capacity` and Priority 2 `fruits_veg_picking`) from medium-term structural network redesign (`#E69F00` Orange for Priority 3 `shorter_radius_0_5km`).
* **Table of Values (`outputs/part_c_results.txt`):**

| Rank (Minutes Saved) | Fix Key | Operational Lever | Estimated Minutes Saved (4 Weeks) | Recommended Execution Priority |
| :---: | :--- | :--- | :---: | :---: |
| 1 | `shorter_radius_0_5km` | Reduce delivery radius by 0.5 km (`8734` orders) | **9028.5037** | Priority 3 (Medium-term structural) |
| 2 | `evening_peak_capacity` | Eliminate evening peak penalty (`2757` orders) | **7017.7456** | Priority 1 (Immediate fleet action) |
| 3 | `fruits_veg_picking` | Streamline produce picking (`1891` orders) | **2960.5123** | Priority 2 (Immediate store process) |

---

## Chart 3: Diverging Bar Chart of Unexplained Cluster Residuals (What the Model Misses)
* **Question Answered:** Which dark-store clusters remain slower than predicted after controlling for distance, basket size, evening peak, and product category?
* **Chart Type & Rule:** **Diverging Horizontal Bar Chart** (justified by the *Comparison* rule around a meaningful zero reference line—positive vs. negative prediction error—paired with a `+0.5`-minute diagnostic threshold).
* **Axes & Units:**
  * **X-Axis:** Mean Cluster Residual (`delivery_min - prediction`, in `minutes`, spanning `-0.6` to `+1.1` min, with a vertical dashed threshold line at `+0.5` min).
  * **Y-Axis:** Dark-Store Cluster (`Andheri`, `Koramangala`, `Whitefield`, `Powai`, `HSR Layout`, `Thane` — sorted descending by residual).
* **Baseline & Lie Factor:** Anchored strictly at **`0.0000` minutes** (zero prediction error) with symmetric positive/negative intervals so bar lengths accurately represent the magnitude and direction of unexplained delay without visual distortion (`Lie Factor = 1.0`).
* **Color Encoding:** Two-hue color-blind-safe diverging palette: `#D55E00` Vermilion for clusters exceeding the `+0.5`-minute alert threshold (`Andheri` at `+0.9345` min), `#56B4E9` Sky Blue for positive sub-threshold residuals (`Koramangala`, `Whitefield`), and `#999999` Neutral Grey for faster-than-predicted clusters (`Powai`, `HSR Layout`, `Thane`).
* **Table of Values (`outputs/part_c_residual_by_cluster.csv`):**

| Cluster | Mean Residual (`minutes`) | Status (`> +0.5` min Flag) |
| :--- | :---: | :---: |
| **Andheri** | **+0.9345** | Flagged (`> +0.5` min) |
| **Koramangala** | +0.3145 | Within tolerance |
| **Whitefield** | +0.1895 | Within tolerance |
| **Powai** | -0.4657 | Faster than predicted |
| **HSR Layout** | -0.4916 | Faster than predicted |
| **Thane** | -0.4986 | Faster than predicted |

---

## Dashboard Layout & Interactivity
All three charts sit on a single executive view using a **tiled grid layout** (no overlapping floating containers): **Chart 1 (Cluster-by-Band Heatmap)** occupies the top-left primary panel (`55%` width) as the master visual filter, **Chart 3 (Cluster Residuals)** sits directly below it (`55%` width) to align cluster rows vertically, and **Chart 2 (Sized Fixes)** occupies the full-height right panel (`45%` width). Clicking any cluster row or cell in **Chart 1** acts as an interactive action filter that highlights that cluster's residual bar in **Chart 3** and dynamically recalculates the cluster-specific minutes saved in **Chart 2**, while a top-bar **City filter (`All`, `Mumbai`, `Bengaluru`)** and **Category filter (`All`, `Fruits & Vegetables`, `Other Categories`)** allow the director to isolate city- or produce-specific SLA performance in one click.
