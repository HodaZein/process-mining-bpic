# data

notebook works on two log sources.

1. `sample_p2p.csv` - small synthetic purchase-to-pay log committed in this repo. Few hundred cases, enough for the techniques to actually show patterns.

2. real BPI Challenge logs - download separately from 4tu.nl. files end in `.xes` or `.xes.gz` and live here. they're gitignored.

example: BPI Challenge 2017 - https://data.4tu.nl/articles/dataset/BPI_Challenge_2017/12696884

put the downloaded file at `data/BPI_Challenge_2017.xes.gz` and uncomment the relevant cell in the notebook.
