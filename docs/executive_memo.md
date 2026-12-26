# Executive Memo

*To:* Regional Operations Director
*From:* Operations Analytics Team
*Date:* 26 December 2026
*Subject:* Where deliveries are late and what to fix first

## Problem
Blinkit promises delivery in 10 minutes. In four weeks, 77.9025% of 8734 orders were on time. This one number shows that many orders are late, but it does not show where. We need to know this before we spend money on three fixes.

## Challenge
The data had mistakes. We removed 60 duplicate rows and 266 orders with no delivery time, and we corrected impossible values. Then we found three problem cells: Andheri Evening (8.2627% on time), Koramangala Evening (30.5785%) and Whitefield Lunch (51.4986%). We chose these cells because they looked worst, so the test makes the evidence look stronger than it is.

## Resolution
I recommend this order:

1. *More evening riders:* saves 7017.7456 minutes and helps the two worst cells.
2. *Delivery distance shorter by 0.5 km:* saves 9028.5037 minutes, but we may lose customers who live farther away.
3. *Faster fruits and vegetables picking:* saves 2960.5123 minutes.

These are four-week estimates. Andheri orders also take 0.9345 minutes longer than the model predicts, and Whitefield Lunch needs a separate check. For both, cause unknown.

*Caveat:* evening orders are slower, but we cannot prove that too few riders are the reason. If traffic is the reason, extra riders will save less time.

*Next step:* the Rider Fleet Manager will test extra evening riders at randomly chosen stores each evening from 5 January to 1 February 2027, and report the on-time rate and the cost in INR by 5 February 2027.