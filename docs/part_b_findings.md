# Part B Findings: Where the 10-minute promise breaks

All numbers come from outputs/part_b_results.txt, outputs/part_b_cell_table.csv, outputs/part_b_cluster_table.csv and outputs/part_a_results.txt.

## (a) The three bottleneck patterns
The promise breaks in three cluster-and-time cells:

| Rank | Cell | On-time % |
|---|---|---|
| 1 | Andheri, Evening | 8.2627% |
| 2 | Koramangala, Evening | 30.5785% |
| 3 | Whitefield, Lunch | 51.4986% |

The worst cell is Andheri Evening, and its on-time rate is 8.2627%. 
This means that out of 100 orders, only about 8 are on time. 
The fourth cell is Powai Evening, with 70.1717% on time. It is 70.1717 − 51.4986 = 18.6731 points higher than the third cell. 
This tells me that the problem is mostly in three cells: Andheri Evening, Koramangala Evening and Whitefield Lunch.

## (b) Lowest band, category and cluster, and why a cluster average hides the pattern
- Lowest band: Evening, 54.2256% on time
- Lowest category: Fruits & Vegetables, 62.8239% on time
- Lowest cluster: Andheri, 64.9351% on time

If the boss sees only the whole-day number for Whitefield, 76.5722%, she will not see the lunch problem. She will think the whole day is about the same. But at lunch only 51.4986% of orders are on time, while in the morning it is 91.4956% and in the afternoon it is 91.0828%. The better hours hide the bad lunch hours. That is why we should look at area and time together.


## (c) Boundary note: "within 10 minutes" must be written down exactly
In the first rule, an order is on time if it takes 10 minutes or less (<= 10), and the on-time rate is 77.9025%. In the second rule, an order is on time only if it takes less than 10 minutes (< 10), and the rate is 65.0905%. The difference is 77.9025 − 65.0905 = 12.8120 percentage points. These are the orders that took exactly 10 minutes. If one manager uses the first rule and another uses the second, they will get different answers from the same data. So the rule must be written down clearly. In this project we use <= 10.

## (d) Test 1: are the bottleneck cells really slower?
- a = delivery_min of orders not in the three bottleneck cells
- b = delivery_min of orders in the three bottleneck cells
- H0: mean(a) >= mean(b) (the other orders are not faster)
- H1: mean(a) < mean(b) (the other orders are faster on average)
- alpha = 0.05

The other orders took 8.1374 minutes on average, and the orders in the three worst cells took 12.0907 minutes. The gap is 12.0907 − 8.1374 = 3.9533 minutes. The p-value is 0.0000 (almost zero), which is below 0.05, so we reject H0. The orders in the worst cells are really slower.

A Type I error is a false alarm: we say the cells are slower, but really they are not. Then Blinkit would waste money on extra riders in places that do not need them.

This test is not fully fair. We first picked the three cells that looked worst, and then tested if they were slow. So the p-value makes the evidence look stronger than it really is.

## (e) Test 2: control comparison, Thane versus Powai
- a = delivery_min of Thane orders, b = delivery_min of Powai orders
- H0: mean(a) >= mean(b) (Thane is not faster)
- H1: mean(a) < mean(b) (Thane is faster on average)
- alpha = 0.05

Thane took 8.2602 minutes on average and Powai took 8.3104 minutes. The p-value is 0.2697, which is above 0.05, so we do not reject H0. The small difference could be luck.

This does not prove that Thane and Powai are equal. It only means we did not find a clear difference in these four weeks of data. A small difference could still exist.

A Type II error would be a missed problem: Thane really is faster, but our test did not show it. Then Blinkit would miss the chance to learn what Thane does well and use it in Powai.

## (f) Where, not why: correlation is not causation
The table shows where and when orders are late, but it does not show why. Late orders and the evening happen together in Andheri, but this does not prove that the evening causes the delay. This is correlation, not causation. A hidden reason (a lurking variable) could be the number of riders, because there are fewer riders per order in the evening. We cannot be sure from this table alone.