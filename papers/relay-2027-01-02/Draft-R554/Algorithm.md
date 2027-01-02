# How much overlap can several records retain?

[Python calculation](join.py) · [Recorded output](join.txt)

Each sensor has two conditional distributions. For each possible reading write the pair $(p_i,q_i)$ of probabilities under the two inputs. We know all the individual sensors and may choose any dependence between their readings under each input. The objective is the largest possible affinity $\sum_z\sqrt{P_z Q_z}$ of the joint readings.

## Compute the maximum

1. For each sensor remove $(0,0)$ and sort the rest by decreasing $p/(p+q)$. This is likelihood-ratio order and places positive mass with $q=0$ first.
2. Starting at $(0,0)$, accumulate steps $(q,p)$. Pool the vertices of all the resulting ROC curves. Sort by horizontal coordinate, breaking ties by increasing height.
3. Scan from left to right. Whenever three successive points turn counterclockwise or are collinear, remove the middle one and retest. The remaining upper boundary includes any initial vertical and final horizontal segment.
4. For each edge with displacement $(\Delta x,\Delta y)$ use $(P,Q)=(\Delta y,\Delta x)$. Add $\sqrt{PQ}$ over the edges.

The boundary is the least concave upper envelope of the sensors' ROC curves. By the binary-input Blackwell join theorem this gives the least informative common refinement. Every joint reading can simulate each sensor by projection. Conversely, the join can simulate all the sensors by drawing their outputs conditionally on the same join outcome. Affinity increases weakly under such processing by Cauchy–Schwarz, so the two bounds coincide.

For $m$ input outcomes in total, the calculation uses $O(m\log m)$ comparisons and $O(m)$ space, excluding the bit cost of rational arithmetic. Give **join** a list of sensors, each a list of pairs of integers, rational strings or Python Fraction objects. **maximum** returns a list of exact rational radicands and a Decimal approximation to the sum of their square roots. The hull uses rational arithmetic throughout. Decimal comparisons in the checks use a tolerance of $10^{-38}$.

## Two records with positive entries

In sixteenths take $A=[(9,1),(7,15)]$ and $B=[(15,7),(1,9)]$. Each has affinity $(3+\sqrt{105})/16\approx0.827934$. The join has three edges. Here is an attaining coupling, with entries still in sixteenths.

| | First B reading | Second B reading |
|---|---:|---:|
| First A reading | (9, 1) | (0, 0) |
| Second A reading | (6, 6) | (1, 9) |

The row and column sums recover both sensors. The joint affinity is $(3+6+3)/16=3/4$.

## Why the grid matters

In thirds take $C=[(2,1),(1,2)]$ and $D=[(1,1),(2,2)]$. The second sensor carries no information about the input. Drawing it independently preserves the first sensor's affinity $2\sqrt2/3$. The product coupling uses ninths. Searching only tables in thirds gives $(1+\sqrt2)/3$, strictly smaller.

Run **python -B join.py** with Python 3.11 or later. The check enumerates both conditional two-by-two tables independently by varying each top-left cell over its full feasible integer range. Across denominators 1 through 5 there are 2,274 ordered pairs of binary sensors, counting repetitions at different scales. The original grid matched 1,542 times. For the other 732 pairs the script repeats the enumeration on a finer grid. All 2,274 searches then agree with the hull value. These finite checks illustrate attainment. The general result uses the join theorem.
