# Chart Specification

All values are copied from the files in outputs/. The colours are orange, blue and grey, which colour-blind readers can tell apart. I do not use rainbow colours.

## Chart 1: Where are orders late?
- *Question:* Which area and time of day has the lowest on-time rate?
- *Chart type and rule:* Horizontal bar chart, worst cell at the top. The rule is *comparison*, because I am comparing 24 cells.
- *Axes:* The vertical axis shows the cell (cluster and time band). The horizontal axis shows the on-time rate in %, from 0 to 100.
- *Baseline:* It starts at zero, because people compare the length of the bars. If it started at 50%, the bars for Andheri Evening and Koramangala Evening would disappear, and the other gaps would look bigger than they are (a lie factor above 1).
- *Colour:* The three worst cells are orange and all other cells are grey, so the reader sees the problem first.
- *Table of values* (outputs/part_b_cell_table.csv):

| cell | orders | on_time_pct | mean_delivery_min |
|---|---|---|---|
| Andheri \| Evening | 472 | 8.2627 | 13.6377 |
| Koramangala \| Evening | 484 | 30.5785 | 11.8079 |
| Whitefield \| Lunch | 367 | 51.4986 | 10.4741 |
| Powai \| Evening | 466 | 70.1717 | 9.4871 |
| HSR Layout \| Evening | 458 | 72.0524 | 9.3166 |
| Thane \| Evening | 452 | 73.0088 | 9.2854 |
| Whitefield \| Evening | 425 | 75.5294 | 9.1506 |
| HSR Layout \| Morning | 306 | 89.5425 | 7.7614 |
| Thane \| Morning | 338 | 89.9408 | 7.7751 |
| Thane \| Lunch | 379 | 90.2375 | 7.8971 |
| Powai \| Afternoon | 278 | 90.2878 | 7.7266 |
| Powai \| Lunch | 378 | 90.4762 | 7.7169 |
| Koramangala \| Lunch | 397 | 90.9320 | 7.8942 |
| Whitefield \| Afternoon | 314 | 91.0828 | 7.7006 |
| HSR Layout \| Lunch | 374 | 91.4439 | 7.8824 |
| Whitefield \| Morning | 341 | 91.4956 | 7.7801 |
| Thane \| Afternoon | 280 | 91.7857 | 7.6821 |
| Andheri \| Afternoon | 317 | 91.7981 | 7.6877 |
| HSR Layout \| Afternoon | 318 | 91.8239 | 7.7327 |
| Andheri \| Morning | 297 | 91.9192 | 7.7576 |
| Andheri \| Lunch | 377 | 92.0424 | 7.7772 |
| Powai \| Morning | 315 | 92.0635 | 7.7968 |
| Koramangala \| Morning | 317 | 92.4290 | 7.6120 |
| Koramangala \| Afternoon | 284 | 92.6056 | 7.6268 |

## Chart 2: How many minutes does each fix save?
- *Question:* Which of the three fixes saves the most minutes in four weeks?
- *Chart type and rule:* Vertical bar chart, largest bar first. The rule is *comparison*, because I am comparing three fixes.
- *Axes:* The horizontal axis shows the fix. The vertical axis shows the minutes saved in four weeks, starting from 0.
- *Baseline:* It starts at zero. If it started at a higher number, the gap between the first and second fix would look much bigger than it is (a lie factor above 1).
- *Colour:* One colour, blue. A darker blue means more minutes saved.
- *Label:* The evening riders bar has the note "Recommended first", because this fix helps the two worst cells.
- *Table of values* (outputs/part_c_results.txt):

| fix | minutes_saved |
|---|---|
| shorter_radius_0_5km | 9028.5037 |
| evening_peak_capacity | 7017.7456 |
| fruits_veg_picking | 2960.5123 |

## Chart 3: Which areas are slower than the model predicts?
- *Question:* In which cluster do orders take longer than the model expects?
- *Chart type and rule:* Horizontal bar chart with zero in the middle. The rule is *comparison*, because I am comparing six clusters.
- *Axes:* The vertical axis shows the cluster. The horizontal axis shows the mean residual in minutes (actual time minus predicted time), from −1 to +1.
- *Baseline:* Zero is in the middle and means "as predicted". Bars to the right are slower and bars to the left are faster. A dashed line at +0.5 shows the limit for flagging a cluster.
- *Colour:* Orange means slower than predicted and blue means faster than predicted.
- *Table of values* (outputs/part_c_residual_by_cluster.csv):

| cluster | residual |
|---|---|
| Andheri | 0.9345 |
| Koramangala | 0.3145 |
| Whitefield | 0.1895 |
| Powai | −0.4657 |
| HSR Layout | −0.4916 |
| Thane | −0.4986 |

## The dashboard
I would use a tiled layout, where each chart has its own fixed place and nothing overlaps. Chart 1 goes at the top because it shows the main problem. Charts 2 and 3 go below it, side by side. Chart 3 works as a filter: when the reader clicks a cluster, Chart 1 shows only the four time bands of that cluster. The reader also gets a city filter for Mumbai and Bengaluru, which changes Charts 1 and 3. Chart 2 does not change, because its minutes are calculated from all orders.