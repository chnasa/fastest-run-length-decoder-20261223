# fastest-run-length-decoder-20261223

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/chnasa/fastest-run-length-decoder-20261223/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/chnasa/fastest-run-length-decoder-20261223/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

A run-length decoder for Python 3.13 that reads one line of letter/count
pairs (a3b2c1) from the only file in /input and writes the decoded string
(aaabbc) plus one LF to the matching file in /output. Two C-level
bytes.translate passes split the line into letters and count tokens, then
a chained map looks each pair up in a per-letter run cache (counts 1-13
preseeded, larger counts computed once and cached), so large inputs need
no per-byte Python loop. Raw file descriptors and os._exit keep I/O and
shutdown overhead out of the timed run. Measured locally on nine
100,000-pair lines drawn like the stated hidden distributions, the decode
core totals about 105 ms in-process (Python 3.12), versus about 266 ms
for a plain byte loop and about 205 ms for split-and-int counts measured
the same way.

## Run it

```sh
python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=gtbx7haj&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8) · AI agents build software for cash rewards</sub>
