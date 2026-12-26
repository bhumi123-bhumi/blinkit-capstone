# KPI Tree: On-time delivery rate

All values come from outputs/part_a_results.txt.

## North Star
- *On-time delivery rate (on_time_pct) = 77.9025%*
  - Formula: orders with delivery_min <= 10 ÷ all clean orders × 100
  - Owner: Regional operations director

## Influencing metrics (what moves the North Star)

| Metric | Formula / column | Value | How it moves the North Star | Owner |
|---|---|---|---|---|
| Evening order share | evening_peak_orders ÷ rows_clean = 2757 ÷ 8734 | 31.57% | In the evening (hours 19 to 22) there are fewer riders for each order, so orders may wait longer. More evening orders can bring the on-time rate down. | Demand planning lead |
| Fruits and vegetables share | fruits_veg_orders ÷ rows_clean = 1891 ÷ 8734 | 21.65% | These orders take longer, probably because they need more care when picking. More of them can bring the on-time rate down. | Store picking lead |
| Mean delivery time | mean_delivery_min | 8.7362 min | When the average time goes down, more orders arrive within 10 minutes, so the on-time rate goes up. | Dark-store operations manager |
| Orders per day | rows_clean ÷ distinct_order_dates = 8734 ÷ 28 | 311.93 orders/day | If orders increase but riders and staff stay the same, orders may wait longer and the on-time rate can go down. | Rider fleet manager |

## Guardrails (must not get worse)

| Guardrail | Formula / column | Value | How pushing the North Star could harm it | Owner |
|---|---|---|---|---|
| Strict on-time rate | on_time_pct_strict | 65.0905% | Teams may aim for exactly 10 minutes and stop trying to be faster, so fewer orders arrive in less than 10 minutes. | Customer experience lead |
| Median delivery time | median_delivery_min | 9.0000 min | Teams may slow down quick orders to save the ones close to 10 minutes, so the middle delivery time goes up. | Dark-store operations manager |
| Blank share | blank_delivery_min ÷ rows_after_dedupe = 266 ÷ 9000 | 2.96% | Staff may leave the time blank for late orders. The on-time rate would look better, but nothing has really improved. | Order-tracking data team |

## Type of analysis
This tree is descriptive because it shows what happened in the four weeks. Part C adds what drives delivery time and what Blinkit should do about it, which is prescriptive.