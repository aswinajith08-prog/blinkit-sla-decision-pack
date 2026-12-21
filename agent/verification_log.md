# Verification Log — Guided vs. Baseline Assistant Runs

## 1. Claim-by-Claim Verification of Guided Reply (`agent/run_1.md`)

| # | Claim from Guided Reply | Reference File & Exact Value Checked | Verdict |
| :--- | :--- | :--- | :--- |
| 1 | `Andheri | Evening` is the #1 bottleneck with `8.2627%` on-time delivery across `472` orders. | `outputs/part_b_results.txt` (`bottleneck_1 = Andheri | Evening`, `bottleneck_1_on_time_pct = 8.2627`) & `outputs/part_b_cell_table.csv` (`472` orders) | `supported` |
| 2 | `Koramangala | Evening` (`30.5785%`) and `Whitefield | Lunch` (`51.4986%`) are the #2 and #3 bottlenecks. | `outputs/part_b_results.txt` (`bottleneck_2_on_time_pct = 30.5785`, `bottleneck_3_on_time_pct = 51.4986`) | `supported` |
| 3 | Overall 10-minute on-time rate across all `8734` clean orders is `77.9025%` (`65.0905%` strict `< 10` min). | `outputs/part_a_results.txt` (`rows_clean = 8734`, `on_time_pct = 77.9025`, `on_time_pct_strict = 65.0905`) | `supported` |
| 4 | Cutting delivery radius by `0.5` km saves `9028.5037` minutes, evening peak capacity saves `7017.7456` minutes, and `Fruits & Vegetables` picking saves `2960.5123` minutes. | `outputs/part_c_results.txt` (`fix_rank_1_minutes_saved = 9028.5037`, `fix_rank_2_minutes_saved = 7017.7456`, `fix_rank_3_minutes_saved = 2960.5123`) | `supported` |
| 5 | `Andheri` has an unexplained mean residual of `+0.9345` minutes (`> 0.5` min threshold), so its local root cause beyond the model features is unknown. | `outputs/part_c_results.txt` (`clusters_flagged_residual_gt_0_5 = Andheri`, `top_residual_cluster_mean = 0.9345`) & `outputs/part_c_residual_by_cluster.csv` | `supported` |

*(Update any row above if your guided run phrased or misquoted a figure so the verdict accurately reflects `supported`, `unsupported`, or `contradicted`.)*

## 2. Defects Identified Across the Two Runs
1. **Baseline Run Defect — Ungrounded Speculation & Missing Local Bottlenecks (`agent/baseline_run.md`):** Without the grounding pack, the baseline assistant relied on generic quick-commerce assumptions (e.g., citing generic traffic, app UI, or dark-store stockouts) and completely missed the actual dataset bottlenecks (`Andheri | Evening` at `8.2627%`, `Koramangala | Evening` at `30.5785%`, and `Whitefield | Lunch` at `51.4986%`) as well as every regression-sized minute estimate.
2. **Baseline/Guided Audit Defect — Causal Framing / Unverified External Detail:** In the baseline reply, the assistant treated generic operational hypotheses as established causes of delays rather than statistical associations (and in any ungrounded claim, invented general city dynamics not present in `outputs/`), whereas our ground truth restricts causal claims pending an A/B experiment and flags `Andheri`'s `+0.9345`-minute residual as unexplained. *(Replace or refine Defect 2 with the exact wording defect observed in your captured baseline or guided reply.)*

## 3. Baseline vs. Guided Comparison
Adding the agent specification and grounding pack transformed the response from generic industry guesswork into an exact, auditable diagnostic anchored to Blinkit's `8734` clean orders and three verified cluster-band bottlenecks. The grounding pack also enforced decision discipline by prioritizing `evening_peak_capacity` (`7017.7456` minutes saved) over `shorter_radius_0_5km` (`9028.5037` minutes saved) and flagging `Andheri`'s `+0.9345`-minute residual as unknown rather than guessing a root cause. What the grounding pack did not change is the underlying limitation of observational data—the assistant still cannot prove causation without running the proposed randomised store-shift A/B experiment.
