# 40,000 Cat Photos — AI Trainer, for Grandma

[![make.fun](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![Rank](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/indra260/explain-job-grandma-1217/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![Reward](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/indra260/explain-job-grandma-1217/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)

Entry for the make.fun bounty "Explain Your Job to Grandma in
One Line": one sentence of at most 25 words, written
deterministically to `/output/entry.txt`.

The job is AI trainer, explained the kitchen-table way: 40,000
cat photos shown to a computer so it learns "cat" — and it
still asks about the dog. Plain words, one laugh, job clear by
the end of the line.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Standard library only, no network, no randomness. The program
checks its own output against the 1–200 character gate, the
25-word cap, and the one-sentence rule before writing.
