# Blinkit 10-Minute Delivery SLA — KPI Tree

## North Star Metric
* **On-Time Delivery Rate (`on_time_pct`):** **77.9025%** (`mean(delivery_min <= 10) * 100` across `rows_clean = 8734` clean orders)
  * **Owner:** Regional Operations Director

## Influencing Metrics (Operational Levers)
1. **Evening Peak Order Share (`evening_peak_orders / rows_clean`):** **31.5663%** (`2757 / 8734 = 0.315663`)
   * *Mechanism:* A higher concentration of orders in the 19:00–22:59 window strains rider supply and dark-store dispatch queues, directly depressing `on_time_pct`.
   * *Owner:* Fleet & Rider Capacity Lead
2. **Fruits & Vegetables Order Share (`fruits_veg_orders / rows_clean`):** **21.6510%** (`1891 / 8734 = 0.216510`)
   * *Mechanism:* Produce orders require manual quality checks and weighing that add picking time, pushing total order duration past the 10-minute threshold.
   * *Owner:* Dark Store Fulfillment Manager
3. **Mean Delivery Time (`mean_delivery_min`):** **8.7362 minutes** (`mean(delivery_min)` across `8734` clean orders)
   * *Mechanism:* Lowering average end-to-end fulfillment and travel duration shifts the overall delivery distribution leftward below the 10-minute SLA cutoff.
   * *Owner:* Last-Mile Dispatch & Routing Lead
4. **Daily Order Volume (`rows_clean / distinct_order_dates`):** **311.9286 orders/day** (`8734 / 28 = 311.9286`)
   * *Mechanism:* Surges in daily order volume relative to fixed dark-store picking stations and active rider pools create congestion that degrades on-time compliance.
   * *Owner:* City Demand & Supply Planning Manager

## Guardrail Metrics
1. **Strict On-Time Delivery Rate (`on_time_pct_strict`):** **65.0905%** (`mean(delivery_min < 10) * 100`)
   * *Risk if pushed:* Aggressive dispatch batching or borderline SLA gaming can convert sub-9-minute deliveries into exact 10-minute deliveries, eroding true customer buffer (`77.9025% - 65.0905% = 12.8120` percentage points sitting right at the 10-minute boundary).
   * *Owner:** Customer Experience & SLA Quality Lead
2. **Median Delivery Time (`median_delivery_min`):** **9.0000 minutes** (`median(delivery_min)`)
   * *Risk if pushed:* Focusing exclusively on borderline 10–11 minute orders while ignoring long-tail congestion can leave typical customer wait times unchanged or worse.
   * *Owner:* Last-Mile Dispatch & Routing Lead
3. **Missing Delivery Timestamp Share (`blank_delivery_min / rows_after_dedupe`):** **2.9556%** (`266 / 9000 = 0.029556`)
   * *Risk if pushed:* Pressuring dark stores and riders to hit 10-minute targets without telemetry audits can incentivize manual app bypasses or unlogged drop-offs that inflate missing timestamps.
   * *Owner:* Data Engineering & Rider App Product Manager

## Analytical Scope Note
This KPI tree is **descriptive**: it decomposes historical 4-week SLA performance into current structural components and ownership, whereas **Part C** adds **predictive and prescriptive** capability by estimating marginal minute penalties via OLS regression and sizing the minutes saved by three operational interventions.
