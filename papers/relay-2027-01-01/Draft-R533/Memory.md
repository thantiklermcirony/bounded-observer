# What survives the same dark answer?

**R533 · An exploratory memory test**   
[Plan](Memory-plan.md) · [Local time and digest](pre-memory.txt) · [Lean](Memory.lean) · [Scores](memory.txt) · [Recount and exact checks](exact.txt) · [Shared information](Seed.md)

After the [two primary tests](Ion.md) we fixed a second analysis before tabulating these specific cells. It reuses the [same ETH data](https://tiqi.ethz.ch/publications-and-awards/public-datasets.html). This is exploratory evidence. The later filtering and selection assumptions matter for all statistical interpretations.

## 1. An incomplete record

Take the same disjoint quartets. Use a bright first measurement on 11, 12, 6 or 3 followed by **the same dark result on label 13**. Ask one of the four first questions again as the third measurement. Group 11,12 as Z and 6,3 as X, with signs + and − within each pair. Let $R$ be the final label's sign times +1 for bright or −1 for dark. Of 32,248 retained triples, here are bright counts over trial counts. The final columns are averages of the two signed means for each axis, weighting the two settings equally.

| Input | Probe 11 | 12 | 6 | 3 | Z | X |
|---:|---:|---:|---:|---:|---:|---:|
| 11 | 2020/2029 | 7/1949 | 1037/2025 | 1013/2011 | 0.99197 | 0.00837 |
| 12 | 8/2031 | 1973/1977 | 1050/2068 | 939/1967 | −0.99404 | 0.03036 |
| 6 | 1069/2088 | 1058/2086 | 1950/1969 | 14/2011 | 0.00478 | 0.98339 |
| 3 | 1057/2014 | 959/1988 | 25/2048 | 1970/1987 | 0.04243 | −0.97924 |

All four squared radii lie below one by [rational arithmetic](exact.py). A qubit state $(I+xZ+yX)/2$ with Pauli probes Z and X therefore realizes these eight summaries exactly for $(x,y)$ given by the unrounded row means. This does not fit all 16 separate conditional frequencies. In the supplied ideal apparatus a dark answer to 13 projects onto a plane and preserves the four different directions in it. The history is recoverable statistically through future choices. A single answer cannot identify which preparation occurred.

## 2. Why three fixed classical response states cannot fit those summaries

Each allowed classical state has a point $(x,y)$ in the square $[-1,1]^2$ giving its expected signed Z and X responses. Each input may use an arbitrary mixture of those same points. Include every item the reader uses to change its response, such as a clock, a preparation log or shared randomness, in the state count. Otherwise the comparison changes.

For each row let $a$ be its target coordinate in order $x,-x,y,-y$, and let $b$ be the other coordinate without the target sign. All four empirical mixtures pass both affine tests

$$
3(1-a)+b<1/2,\qquad 3(1-a)-b<1/2 .
$$

Each strict test on a mixture requires at least one state passing it. Passing either requires $a>1/2$. Passing both forces $|b|<1/2$, ruling out both perpendicular directions. A point passing only one for an axis can pass at most one for the other axis, since two there would force $|a|<1/2$. Thus one point covers at most two tests. Eight tests need four points. Four suffice by storing the row and sampling the corresponding responses. [Memory.atLeastFour](Memory.lean) checks the lower bound for arbitrary finite mixtures. It does not assume the ray model.

## 3. From a frequency table to conditional means

For a statistical version assume each qualifying row is identified before its probe, the retained probe is uniform over the four labels independently of the state given the past, and the **retained** responses follow fixed kernels for those states. Weights may vary adaptively. Flagging and conditioning on later events could break either assumption even when the overall label counts look uniform.

With preparation sign $u$ set $`D=2\,1_{\rm same\ axis}(1-uR)`$ and $`C=2\,1_{\rm other\ axis}R`$. For each row and sign form $Y=2+3D\pm C$ taking values 0, 2, 4 or 14. Its pre-probe conditional mean is $\mu=2+3(1-a)\pm b$. Here the coordinates are those of the conditional state mixture. Averages over opportunities for one row remain mixtures of the same points. If all eight conditional averages fall below 2.5 the bound applies.

For one row and sign, over its opportunities, the product

$$
M_n=\prod_{t=1}^n\frac{1-Y_t/28}{1-\mu_t/28}
$$

is a nonnegative mean-one martingale. At other steps use factor one. If the realized average of the predictable means is at least $h$, AM–GM bounds the product of denominators by $(1-h/28)^n$. Hence $\sum_t\log(1-Y_t/28)-n\log(1-h/28)$ is then a **lower bound** on $\log M_n$. This displayed score is not itself the martingale. Ville's inequality and a union bound give nominal simultaneous error at most $`8/800=1\%`$ for a fixed design. Invert to obtain the upper endpoint

$$
28\left(1-\exp\left[\frac{\sum_t\log(1-Y_t/28)-\log800}{n}\right]\right).
$$

| Preparation | Count | Score + | Score − | Larger upper endpoint |
|---:|---:|---:|---:|---:|
| 11 | 8,014 | 131.115 | 136.356 | 2.100982 |
| 12 | 8,043 | 127.452 | 146.104 | 2.114224 |
| 6 | 8,154 | 123.979 | 127.062 | 2.130533 |
| 3 | 8,037 | 105.085 | 131.291 | 2.185873 |

Scores use $h=2.5$. Compare with $\log800=6.685$ rounded. The [second parser](exact.py) checks all eight bounds below 2.186 by integer products. If, per row on average, the conditional **joint probe and outcome law** is within total variation 0.0224 of one generated by the fixed-state model with independent probes, each expected score variable moves by at most $14(0.0224)$. Then $2.186+14(0.0224)<2.5$. This is a sensitivity calculation. Nothing here certifies that the archive meets that tolerance. The statistical derivation is on paper. Data reuse prevents interpreting this as independent confirmation.

## 4. The price of leaving something out

Make a shared random sign $s$ free. With target sign $u$, send a single bit $m=u$ for Z and $m=su$ for X. Return $m$ on Z and $sm$ on X. This reproduces the ideal cross of four points exactly. Counting the sign with the bit restores four possible states. This example concerns the ideal cross, without claiming to fit every empirical deviation. [The next test](Seed.md) uses different directions and quantifies the additional effect of selection.

Related work includes [contextuality and memory](https://arxiv.org/abs/1709.07372), [shared randomness](https://arxiv.org/abs/1611.01105) and [classical simulation by factorization](https://arxiv.org/abs/2003.05264). This experiment does not establish the number of states inside the ion in isolation, the origin of memory or a unique underlying physical law.
