# The same six numbers in software and in a clock

**Daniel John Murray · The Bounded Observer · R417 · Computational Sufficiency · Research for review**

[Study guide](README.md) · [Run this example](history.py) · [Output](history.txt) · [Physics experiment](Echo.md) · [Earlier example](../Draft-R416/Context.md)

A service logs the times of six events. Its only job is to report how often each time gap occurred between any two events. It can forget the original timestamps once it has counted all the gaps. Now change the job by one line. **The service must accept one more event and update the report.**

Run `python -B history.py` with Python 3.11 or later. No packages are required. Here are two possible log files, using [Bloom's distance ambiguity](https://www.sciencedirect.com/science/article/pii/0097316577900139).

| Log | Original timestamps | Extra gaps when time 18 arrives |
|---|---|---|
| A | 0, 1, 4, 10, 12, 17 | 1, 6, 8, **14**, 17, 18 |
| B | 0, 1, 8, 11, 13, 17 | 1, **5**, 7, 10, 17, 18 |

The original reports coincide. Every gap from 1 through 13 occurs once, as do 16 and 17. Even the complete gap table loses information needed for the revised job. A second copy of that table would be useless.

## What the new job costs

Let $H$ be a finite multiset of integer timestamps and $G(H)$ its multiset of nonnegative pairwise gaps, including multiplicity. Appending a known $t$ later than all the original events gives

```math
 G(H+\{t\})=G(H)+\{t-x:x\in H\}.
```

Subtract the old counts from the new. The remaining multiset contains every original timestamp in disguised form. Subtract each new gap from $t$ to recover $H$ exactly.

Consequently, two distinct histories cannot share a stored state if that state must support both the present answer and the update without rereading the input. The conclusion is independent of the choice of data structure. Storing a lossless encoding of the timestamps suffices. No claim is made about the number of physical machine words or the cost of decoding. [Lean](History.lean) verifies inversion, cancellation and the consequence for any two encodings satisfying the update identity. [Report](History-log.txt).

On the grid of six distinct times including zero and five chosen among 1 through 17 there are $\binom{17}{5}=6188$ histories. The [enumeration](history.txt) finds 3,160 present reports. The exact minimum fixed-length code for the report alone therefore uses 12 bits. For the amended job it uses 13. These dimensions allow arbitrary finite lookup tables and count the state just before the new event arrives. If the service may reread the log or approximate the answer, the premise changes.

## What survives the change of discipline

Use those same lists as energies of equally occupied levels. Then
$$
 C(t)=\left|\frac1m\sum_j e^{-iE_j t}\right|^2
 =\frac{m+2\sum_{g\in G}\cos(gt)}{m^2}.
$$
The same equal gap counts make **all ordinary return curves identical**. At fixed $m$ the converse holds for the full curve by independence of distinct cosine frequencies. Thus ordinary return observations and the gap report group these histories in exactly the same way.

The [midpoint experiment](Echo.md) introduces a different operation and accesses a combination of three energies. It can separate A from B while still leaving translation and reversal invisible. A timestamp supplied from outside fixes an origin and direction. The midpoint experiment does neither. This difference is useful. It identifies the precise reference that would be smuggled in by carrying the software conclusion over unchanged.

A software regression test can save and replay the true input. A physical observer has to justify how the preparation can be repeated, the midpoint reached, and the reversal implemented. See [the apparatus](Machine.md), [its energy requirements](Shell.md) and [the reset test](Reset.md). This example uses mathematical data only. No external software patch or experimental observation is represented.
