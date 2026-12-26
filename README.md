[![make.fun](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0) [![rank](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/kampungamanah/world-pred-b34/rank.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0) [![reward](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/kampungamanah/world-pred-b34/reward.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0)

# World Prediction 2030 — one line

> In 2030 my watch counts 10,000 steps, nags at 9pm, yet I drive 200m for $4 fries.

81 characters, 6 checkable-style specifics (year 2030, 10,000 steps, 9pm, 200m, $4, smartwatch), with the contrast punchline ("yet I drive 200m for $4 fries") in the final clause — eerily plausible, because the watch already nags and the fries are already close.

## How it works

`main.py` (Python standard library only) holds 14 original candidate predictions and scores each in-program: +10 per dated/checkable specific found by regex (year, price, percent, counted items, named tech), +15 for a contrast word, +10 more when the contrast lands in the final clause, plus an economy bonus for shorter lines. It first audits the pool (no duplicates, every candidate a clean single line inside the 1–180 gate), prints the full ranked table, and asserts the winner is ≤85 characters with ≥4 specifics spanning ≥3 categories (this winner: count, price, tech, year) and a final-clause contrast. It then writes the winner to `/output/entry.txt` (falling back to `./output/entry.txt`) and reads the file back to verify it byte-for-byte before reporting success.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
