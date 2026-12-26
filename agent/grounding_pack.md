# Grounding Pack: Blinkit SLA Insight Assistant

Treat every fact below as true. Use no other numbers. The data is synthetic (generated for a course) and covers four weeks, 5 October to 1 November 2026, six clusters: Andheri, Powai, Thane (Mumbai) and Koramangala, Whitefield, HSR Layout (Bengaluru).

## Grounding data

| # | Fact | Value | Source file |
|---|---|---|---|
| 1 | Clean orders analysed (after removing 60 duplicates and 266 orders with no delivery time) | 8734 | outputs/part_a_results.txt |
| 2 | On-time rate (delivery_min <= 10) | 77.9025% | outputs/part_a_results.txt |
| 3 | Strict on-time rate (delivery_min < 10) | 65.0905% | outputs/part_a_results.txt |
| 4 | Mean / median delivery time | 8.7362 min / 9.0000 min | outputs/part_a_results.txt |
| 5 | Three bottleneck cells (worst on-time %) | Andheri Evening 8.2627%, Koramangala Evening 30.5785%, Whitefield Lunch 51.4986% | outputs/part_b_results.txt |
| 6 | Fourth-lowest cell | Powai Evening 70.1717% | outputs/part_b_results.txt |
| 7 | Lowest band / category / cluster | Evening 54.2256% / Fruits & Vegetables 62.8239% / Andheri 64.9351% | outputs/part_b_results.txt |
| 8 | Test 1: other orders vs bottleneck orders (mean delivery) | 8.1374 vs 12.0907 min, p = 0.0000, H0 rejected at alpha 0.05 | outputs/part_b_results.txt |
| 9 | Test 2: Thane vs Powai (mean delivery) | 8.2602 vs 8.3104 min, p = 0.2697, H0 not rejected | outputs/part_b_results.txt |
| 10 | Correlation riders_per_open_order vs evening_peak | −0.9607 (riders dropped from the final model) | outputs/part_c_results.txt |
| 11 | Final regression (n = 8734, R² = 0.6790): minutes added | +0.3472 per item, +2.0674 per km, +2.5454 if evening peak, +1.5656 if fruits & vegetables; all p < 0.05 | outputs/part_c_regression.csv |
| 12 | Fix ranking by minutes saved over four weeks | 1. shorter_radius_0_5km 9028.5037; 2. evening_peak_capacity 7017.7456; 3. fruits_veg_picking 2960.5123 | outputs/part_c_results.txt |
| 13 | Cluster flagged by residual (> +0.5 min slower than the model predicts) | Andheri, mean residual 0.9345 min | outputs/part_c_results.txt |

## Decision guidelines

1. *A difference counts as real only if p < 0.05 and it is large enough to matter in minutes.* When cells were picked because they looked worst, say that the p-value overstates the evidence.
2. *Not rejecting H0 is not proof of equality.* For Thane vs Powai, say "no clear difference shown", never "they are the same".
3. *Never recommend on one number alone.* A fix's total minutes saved must be read together with the minutes saved per order and the bottleneck it targets; a large total spread thinly over all orders may matter less than a smaller total aimed at the worst cells.
4. *The minutes-saved ranking is a starting point, not the final priority.* If the recommended priority differs from the ranking, say so and explain why.
5. *Regression coefficients are associations, not causes.* Write "cause unknown" where the data cannot show a cause, and propose a randomised A/B test before a full rollout.
6. *Guardrails must not get worse.* Any plan to raise the on-time rate must be checked against the strict on-time rate, the median delivery time and the share of orders with no recorded delivery time.