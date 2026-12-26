# Part C Findings: What drives delivery time, and the three fixes

All numbers come from outputs/part_c_results.txt, outputs/part_c_regression.csv, outputs/part_c_residual_by_cluster.csv, outputs/part_b_results.txt and outputs/part_a_results.txt.

## (a) The three fixes in priority order
The model shows how many minutes each thing adds to a delivery. Each extra km adds 2.0674 minutes, an evening order adds 2.5454 minutes, and a fruits and vegetables order adds 1.5656 minutes.

| Rank by minutes saved | Fix | Calculation | Minutes saved |
|---|---|---|---|
| 1 | shorter_radius_0_5km | 2.0674 × 0.5 × 8734 | 9028.5037 |
| 2 | evening_peak_capacity | 2.5454 × 2757 | 7017.7456 |
| 3 | fruits_veg_picking | 1.5656 × 1891 | 2960.5123 |

The totals use the full unrounded coefficients, so multiplying the rounded numbers gives a slightly different answer.

My recommended order is:

1. *More evening riders (7017.7456 minutes saved).* I would do this first because it helps the two worst cells, Andheri Evening (8.2627% on time) and Koramangala Evening (30.5785% on time). It saves about 2.5454 minutes on each evening order.
2. *Shorter distance by 0.5 km (9028.5037 minutes saved).* This saves the most minutes in total, but only 9028.5037 ÷ 8734 = 1.0337 minutes per order. Customers who live farther away may not be able to order, so Blinkit could lose sales.
3. *Faster fruits and vegetables picking (2960.5123 minutes saved).* This helps the lowest category, Fruits & Vegetables (62.8239% on time), but it saves the fewest minutes in total.

My order is different from the minutes-saved ranking. The shorter distance is first in that ranking, but I put evening riders first because they help the worst cells and do not lose customers.

These fixes do not directly solve Whitefield Lunch (51.4986% on time). It needs a separate check, because the cause is unknown.

## (b) Full model and final model
The full model gives riders_per_open_order a coefficient of +0.2662. This says that more riders make delivery slower, which does not make sense in real life.

This happens because riders and evening move together. Their correlation is −0.9607, so in the evening the number of riders per order goes down. Both give the model almost the same information, and it cannot separate them. This is called multicollinearity.

It is reasonable to remove riders because evening_peak already gives almost the same information. Riders per order also changes with demand, so it is not something Blinkit sets directly. The model score (R²) only changes from 0.6792 to 0.6790, a drop of 0.6792 − 0.6790 = 0.0002, so we lose almost nothing.

## (c) The flagged cluster and the limits of the model
Andheri is the only flagged cluster. Its orders take 0.9345 minutes longer than the model predicts, on average, which is above the 0.5-minute limit.

This means something in Andheri is slowing orders down, and the model does not know about it. It could be traffic or the way the store works, but our data does not show this. The cause is unknown.

The model explains 0.6790, or about 68%, of the variation in delivery time. The other 1 − 0.6790 = 0.3210, or about 32%, is not explained. So the minutes saved are estimates, not promises.

## (d) Testing the first fix with an A/B test
Before spending money everywhere, I would test the extra evening riders for four weeks.

- *What is randomised:* each store on each evening is randomly put in one of two groups.
- *Control group:* stores with the normal number of riders that evening.
- *Test group:* stores with extra riders that evening.
- *Metric:* the on-time rate of evening orders (delivery_min <= 10).
- *H0:* the on-time rate with extra riders is the same or lower.
- *H1:* the on-time rate with extra riders is higher.
- *alpha:* 0.05. If the p-value is below 0.05, we reject H0.

*Caveat:* the model shows that evening orders are slower, but it does not prove that too few riders are the cause. Traffic could also be a reason. If so, extra riders would save less time than we estimated. That is why we should test first.