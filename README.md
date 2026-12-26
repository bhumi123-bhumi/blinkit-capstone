# Blinkit Delivery SLA Diagnostic

This project finds where Blinkit's 10-minute promise breaks and which three fixes to make first. The data is synthetic, not real Blinkit data.

## How to run
Run these commands from the main folder, in this order:

```
python3 -m pip install -r requirements.txt
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

On Windows, use python in place of python3.

## Data fingerprint
```
orders_raw.csv rows = 9060
sum of items = 37016
sum of store_id = 59229
```

## Why each cleaning rule is reasonable
1. *Remove duplicates:* the same order should not be counted twice.
2. *Count the mistakes first:* after fixing them, we could no longer see how messy the data was.
3. *Fix the spellings:* Koramangala and Kormangala are the same area, so they must be in one group.
4. *Replace impossible values with the median:* the median is the middle value, so a few very large mistakes do not change it much.
5. *Remove blank delivery times:* delivery time is what we are measuring, so we should not guess it.
6. *Create new columns with fixed rules:* everyone must use the same time bands and the same 10-minute rule to get the same answer.

The medians (9.0000 minutes and 1.8000 km) were calculated from the valid values before any impossible value was replaced.

## Folders
- code/: the scripts for Parts A, B and C
- outputs/: the results created by the scripts
- docs/: KPI tree, data dictionary, findings, chart specification and memo
- agent/: agent specification, grounding pack, two AI runs and verification log

## AI help
Claude wrote the first version of code/part_a.py, code/part_b.py and code/part_c.py. I ran the scripts and compared the results. Claude also drafted the text in docs/, agent/agent_spec.md, agent/grounding_pack.md, agent/verification_log.md and this README. Some answers in docs/part_b_findings.md and docs/part_c_findings.md are based on my own explanations. ChatGPT wrote the replies in agent/baseline_run.md and agent/run_1.md.