# Replaying IDA Wear

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Reports](Wear-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the numerical checks and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, Playwright, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## Scope

[Wear.lean](Wear.lean) and the eight dependency reports check population bounds and attainability, limits on changes in agreement outcomes, missing reports and exclusion given a joint error bound. The sampling argument in [the paper](README.md) supplies one possible bound under its assumptions. The supplied reports do not establish those assumptions.

The [Python program](check.py) uses the standard library. Run it alone to replay the invented examples and 2,470 small tables. It accepts integer aggregate counts, with no identifiers. For example, the following reproduces the first invented scenario.

~~~text
python -B check.py --control 320 80 0 --wear 180 100 100 20 0 --k 0 --target 5
~~~

The first triple is yes, no and unknown without equipment. The five wearable counts are agreement yes, agreement no, disagreement yes, disagreement no and unknown. Count consented assignments once in their assigned group. Use the unknown cell if either outcome or agreement cannot be verified. The last two options use integer percentage points, from zero to one hundred. The displayed numbers are rounded. The decision uses the underlying result with a small numerical guard against declaring exclusion on equality. Do not put private data in shared files or commands.

The optional browser test checks 21 comparisons per width including agreement sensitivity and an entirely unknown control group. It rejects negative, fractional, oversized and empty counts and an empty group. The [page](index.html) uses no remote dependencies or browser storage. It has no sensor or stimulation interface. Synthetic examples demonstrate the logic only.
