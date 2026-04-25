# process-mining-bpic

revisiting process mining a bit, mostly because my bachelor thesis was on predictive process monitoring and I miss it.

uses pm4py on a small synthetic event log (purchase-to-pay style). also a placeholder for plugging in a real BPI Challenge XES log if you have one - see `data/README.md`.

**live eda report:** https://hodazein.github.io/process-mining-bpic/ (pandas-only quick look at the log, no pm4py needed to view it)

## what's in the notebook
- read event log, format for pm4py
- variants - distinct paths, top 5
- DFG (directly-follows graph)
- inductive miner -> petri net
- token-based replay fitness on the discovered model
- mean duration per activity (simple performance view)

## stack
python 3.10+, pm4py, pandas, jupyter

## run
```
pip install -r requirements.txt
jupyter lab notebooks/p2p_mining.ipynb
```

synthetic log in `data/sample_p2p.csv` is enough to run the whole notebook end to end.

## things I still want to try
- conformance via alignments, not just token replay
- simple predictive monitoring on the same log (next-activity prediction)
- swap to a real BPI log and watch the variants explode
