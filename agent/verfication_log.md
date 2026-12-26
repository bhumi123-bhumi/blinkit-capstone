# Verification Log

I checked ChatGPT's guided reply (agent/run_1.md) against my own files in outputs/. I am responsible for the final numbers, not the AI.

## Claims I checked

| # | What ChatGPT said | My file and value | Verdict |
|---|---|---|---|
| 1 | Andheri Evening is 8.2627% on time, Koramangala Evening is 30.5785% and Whitefield Lunch is 51.4986% | outputs/part_b_results.txt: bottleneck_1_on_time_pct = 8.2627, bottleneck_2_on_time_pct = 30.5785, bottleneck_3_on_time_pct = 51.4986 | Supported |
| 2 | Evening is the weakest time band, with 54.2256% on time | outputs/part_b_results.txt: lowest_band = Evening, lowest_band_on_time_pct = 54.2256 | Supported |
| 3 | Bottleneck orders take 12.0907 minutes and other orders take 8.1374 minutes | outputs/part_b_results.txt: test1_mean_b = 12.0907, test1_mean_a = 8.1374 | Supported |
| 4 | Evening peak capacity saves 7,017.7456 minutes | outputs/part_c_results.txt: evening_peak_capacity, fix_rank_2_minutes_saved = 7017.7456 | Supported |
| 5 | Andheri has a residual of +0.9345 minutes | outputs/part_c_results.txt: top_residual_cluster = Andheri, top_residual_cluster_mean = 0.9345 | Supported |
| 6 | "Minutes saved per order are not provided" | outputs/part_c_results.txt: coef_evening_peak = 2.5454, which is the minutes saved on each evening order. This number was also in the grounding pack. | Contradicted |
| 7 | The shorter radius targets distance-related delays "across clusters" | outputs/part_c_results.txt: coef_distance_km = 2.0674 is one number for all orders. I have no file that shows the distance effect for each cluster. | Unsupported |

## Defects I found

1. *Guided reply, wrong statement:* ChatGPT said the minutes saved per order were not provided. The grounding pack had this information, for example 2.5454 minutes for an evening order.
2. *Guided reply, weak recommendation:* ChatGPT put the shorter radius first because it has the largest total. It did not explain that this is only 9028.5037 ÷ 8734 = 1.0337 minutes per order. My guidelines say to look at the savings per order and the worst cells too.
3. *Guided reply, missing information:* ChatGPT listed Whitefield Lunch as a problem, but it did not say that none of the three fixes directly solves it.
4. *Baseline reply, facts not in my data:* ChatGPT talked about BKC and Nerul, and said more than 70% of deliveries are completed within 15 minutes. These are not in my data or my outputs.
5. *Baseline reply, causes without proof:* ChatGPT gave traffic, order batching and missing stock as causes of the delays. My data does not have these columns, so I cannot support this.

## Baseline and guided reply compared

The grounding pack made ChatGPT use my real numbers and name the correct three cells, while the baseline reply used news reports and places that are not in my data. It also made ChatGPT more careful, because it wrote "cause unknown" and suggested A/B tests. But it did not remove all mistakes, because ChatGPT still followed the ranking by total minutes and missed the savings per order, so a person must check the answer.