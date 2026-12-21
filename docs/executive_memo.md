# Executive Memo: Restoring Blinkit's 10-Minute Delivery SLA

**To:** Regional Operations Director (Mumbai & Bengaluru)  
**From:** Operations Analytics Team  
**Subject:** Where the 10-Minute Promise Breaks and the Three Fixes to Fund First  

**The Problem**  
Across 8,734 clean orders over four weeks, our 10-minute on-time delivery rate sits at **77.9025%** (and **65.0905%** under a strict under-10-minute standard). City-wide averages hide acute localized failures: nearly all SLA misses concentrate in three cluster-time windows—**Andheri Evening (8.2627% on-time)**, **Koramangala Evening (30.5785%)**, and **Whitefield Lunch (51.4986%)**—compared with **70.1717%** in the fourth-lowest cell (Powai Evening).

**The Challenge**  
Raw order extracts contained 60 duplicate rows, 266 blank delivery times, and 65 impossible time or distance entries requiring rules-based cleaning before diagnosis. Statistically, high evening demand coincides mechanically with low rider-to-order ratios (correlation **-0.9607**), and selecting our worst cells after viewing the data overstates nominal test significance; moreover, observational data shows where delays happen, not why—where the data cannot isolate a mechanism, the **cause unknown** must be tested rather than assumed.

**The Resolution**  
We recommend funding three fixes in operational priority order:
1. **Add evening peak rider capacity (`7,017.7456` minutes saved over four weeks):** Directly targets our two worst bottlenecks (Andheri and Koramangala evenings) via shift incentives costing roughly **INR 400** per rider-shift.
2. **Streamline Fruits & Vegetables picking (`2,960.5123` minutes saved):** Pre-pack high-velocity produce SKUs to remove the **1.5656-minute** category penalty (**62.8239%** on-time).
3. **Trim dark-store delivery radius by 0.5 km (`9,028.5037` minutes saved):** Highest total minute reduction, but staged third due to coverage trade-offs.

**Caveat & Next Step:** Andheri retains an unexplained **+0.9345-minute** model residual (local **cause unknown**), meaning rider incentives alone may not eliminate its gridlock. The **Fleet & Rider Capacity Lead** will launch a 4-week randomised evening-shift A/B pilot across Mumbai and Bengaluru dark stores starting **November 9, 2026**.
