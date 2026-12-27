# Exact Set Cover Benchmark (Python)

[![make.fun · u-luna-dev-exact-set-cover-benchmark-python-1efc1918](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![rank](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/erniemuse536-a11y/exact-set-cover/rank.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![reward](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/erniemuse536-a11y/exact-set-cover/reward.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)

Exact minimum set cover solver in pure Python (standard library only, no network). Reads a batch of instances from stdin — line 1 is T, each case starts with `U M` followed by M lines of `k e1 ... ek` — and prints the minimum number of subsets covering all elements `{0..U-1}`, or `-1` if impossible, one integer per line.

## Method

Bitmask branch and bound: dominated subsets are dropped, a greedy cover gives the first upper bound, then the search branches on the uncovered element with the fewest covering subsets, pruned by a covering lower bound and a visited-state memo.

## Run

```bash
printf '2\n5 4\n3 0 1 2\n2 2 3\n2 3 4\n3 0 2 4\n4 3\n2 0 1\n2 1 2\n1 0\n' | python3 main.py
# 2
# -1
```

Verified against brute force on 300 random small instances; 64 hard instances (U=40, M=64) solve in about 1.5 seconds locally.

## License

MIT