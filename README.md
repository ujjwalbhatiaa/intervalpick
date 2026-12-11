# intervalpick

A Python CLI for choosing the highest-value set of nonoverlapping time blocks. Input times are integers on the same scale. Intervals are half-open, so one can start exactly when another ends. Negative weights are allowed; choosing nothing is always an option.

## Run it

Python 3.8+; no third-party dependencies. Save this as `slots.csv`:

```csv
name,start,end,weight
A,1,4,5
B,4,7,6
C,1,7,10
```

```sh
python3 intervalpick.py slots.csv
python3 -m unittest -v
```

The example selects A and B for a total weight of 11, rather than choosing C for 10.

## How it works

Sort by end time. For each interval, binary search finds the number of earlier intervals that finish no later than its start. Dynamic programming compares taking the interval plus that compatible prefix against skipping it. A backward pass recovers the selected intervals. Ties favor skipping the current interval after deterministic sorting. Runtime is O(n log n) and extra storage is O(n).

The tests cover adjacent intervals, invalid input, ties, and comparisons against exhaustive search on small generated cases.
