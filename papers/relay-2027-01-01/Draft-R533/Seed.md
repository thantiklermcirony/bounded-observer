# When can selecting the records imitate a better memory?

**R533 · A sharp threshold for a four-question table and an exploratory application**  
[Plan](Seed-plan.md) · [Counts](seed.txt) · [Second parser](seed_verify.txt) · [Lean](Seed.lean) · [Exact constructions](frontier.py) · [Earlier memory test](Memory.md)

A writer wants a reader to retrieve either of two signs from one message bit. They can share arbitrary random information in advance. The writer may reject a trial **before** the reader's question arrives. How often must records survive before this arrangement can no longer reproduce a specified table?

For this table the exact answer is **more than nine times out of eleven** at equal acceptance by row. At nine the simulation still works. At ten it fails. We can also quantify the best approximation.

## 1. What goes into the comparison

Use labels 3, 7, 8 and 13 in that order. Normalize $(1,-1,0),(-1,1,1),(1,-1,1),(0,0,1)$. All are orthogonal to ray 6, $(1,1,0)$. In the ideal projective model a bright preparation followed by dark 6 leaves the direction intact. Asking any of the four questions gives the following probabilities of bright, by squaring inner products.

```math
P=\frac19\begin{pmatrix}9&6&6&0\\6&9&1&3\\6&1&9&3\\0&3&3&9\end{pmatrix}.
```

This geometry describes supplied quantum states. It gives no inference about spatial geometry. Choose between questions 7 and 8 equally. Desired answer pairs in row order are 11, 10, 01 and 00, bright coded 1. Ideal mean accuracy is $(2/3+17/18+17/18+2/3)/4=29/36$. This is a two-bit random access code with one question asked per run.

In the classical comparison the input row **before selection** is independent of the shared seed. Include stochastic choices in that seed. The writer sees the row and seed and may decline or send one bit. The probe is fresh and independent. The reader sees only seed, bit and probe, with no extra information from timing or other records. Acceptance and accuracy must refer to the same population. Post-probe curation can defeat these conditions.

## 2. Exact bound

Let $r_i$ be acceptance for input $i$ and $s_i$ the mean of its two conditional accuracies, equally weighted. Give zero contribution to an absent row. Then

$$
\sum_i r_i(s_i-1/2)\le1.
$$

**Proof.** For a fixed seed, two messages give at most two answer pairs. At most two of the four targets can be exact. Other rows earn at most half on a uniform probe. With arbitrary filtering each exact match contributes at most half above baseline. Average over the same seed distribution for every attempted input. Lean checks the two-word enumeration, per-row inequality and numerical threshold. The expectation argument is on paper.

At common rate $r>0$, reproducing $P$ requires $4r(29/36-1/2)\le1$, or $r\le9/11$. A maximum absolute error $d$ over the 16 probabilities lowers the score by at most $d$. If the target mixes ideal responses with a fair coin, $P_v=1/2+v(P-1/2)$ entrywise, the excess over half scales by $v$. Both resulting bounds are attainable, with potentially different strategies.

$$
d_{\min}(r)=\max(0,11/36-1/(4r)),\qquad v_{\max}(r)=\min(1,9/(11r)).
$$

| Retention | Least possible maximum error | Greatest ideal fraction with fair noise |
|---:|---:|---:|
| 9/11 | 0 | 1 |
| 5/6 | 1/180 | 54/55 |
| 9/10 | 1/36 | 10/11 |
| 1 | 1/18 | 9/11 |

## 3. Constructions for all 16 probabilities

A three-digit code answers 3, 7 and 8. Answer 13 with the opposite of the first digit. Each strategy offers at most two codes, so the writer can send the choice in one bit. A dash declines. The reader knows the strategy. Divide these weights by 11.

| Weight | Input 3 | Input 7 | Input 8 | Input 13 |
|---:|:---:|:---:|:---:|:---:|
| 2 | – | 010 | 101 | 010 |
| 1 | 101 | 010 | 101 | 010 |
| 2 | 101 | 110 | 101 | – |
| 2 | 110 | 110 | – | 000 |
| 1 | 110 | 110 | 001 | 001 |
| 2 | 111 | – | 001 | 001 |
| 1 | 111 | 111 | 111 | 000 |

Every input survives with weight nine. Bright counts reproduce the numerators of $P$. Extra independent rejection attains smaller rates, including unequal rates all at most $9/11$.

For full retention divide the first column below by 36 or the second by 22.

| Error weights | Noise weights | 3 | 7 | 8 | 13 |
|---:|---:|:---:|:---:|:---:|:---:|
| 1 | 1 | 001 | 110 | 001 | 001 |
| 1 | 1 | 010 | 010 | 101 | 010 |
| 13 | 7 | 101 | 010 | 101 | 010 |
| 13 | 7 | 110 | 110 | 001 | 001 |
| 2 | 2 | 111 | 100 | 100 | 100 |
| 6 | 4 | 111 | 111 | 111 | 000 |

The first moves every entry exactly $1/18$ toward half. The second gives $P_{9/11}$. For $9/11\le r\le1$ choose the full strategy with probability $w=(11r-9)/2$, otherwise the exact selective strategy. Among retained records the full fraction is $w/r$. Hence the maximum error is $w/(18r)$ or visibility is $1-2w/(11r)$ respectively. These attain both bounds. [Exact transcript](frontier.txt)

## 4. What the records say

[ETH data](https://tiqi.ethz.ch/publications-and-awards/public-datasets.html) · [Original experiment](https://doi.org/10.1103/PhysRevLett.120.180401) · [Curation](Ion.md) · [Local stamp](pre-seed.txt)

The plan followed two other analyses of this archive. Its specific cells had not been tabulated. Use the same retained rows and windows. An opportunity has the stated first label and 6 second. Accept bright followed by dark. Score third labels 7 and 8 only. Ignore the fourth answer.

| Input | Correct on 7 | Correct on 8 | Accepted before probe filtering |
|---:|---:|---:|---:|
| 3 | 1,370/2,027 | 1,314/1,996 | 26,052/78,727 |
| 7 | 1,981/1,997 | 1,737/1,993 | 26,294/78,518 |
| 8 | 1,823/2,078 | 2,021/2,035 | 25,915/78,143 |
| 13 | 1,395/2,104 | 1,258/1,911 | 26,329/79,029 |

Eight cells average **79.8682%**. Pooling gives **12,899/16,141 = 79.9145%**. But the weighted statistic is **0.3977382**, well below 1. [Independent code](seed_verify.py)

For the stronger null of conditional success at most 3/4 on retained opportunities the log likelihood ratio with alternative 4/5 is 109.051, exceeding $\log100$. Applying the three-quarter ceiling to these retained cases requires a uniform independent input and probe **after selection**. The archive does not establish this.

For alternative $a=4/5$ and null $h\le a$, multiply by $a/h$ on success and $(1-a)/(1-h)$ on failure. This gives a nonnegative supermartingale under the conditional bound $h$. The highest null cleared by a factor of 100 on a 0.0001 grid is 0.7894. These nested checks use the same fixed alternative. The result is exploratory.

**Exact countermodel.** Each observed acceptance rate is below half. Use a shared fair digit. Keep only when it equals the first target digit, and then with probability $2r_i$. Send the second digit. The reader now knows the row and can sample the observed bright frequency for each probe. This reproduces the four rates and all eight conditional answer frequencies exactly. [seed.py](seed.py) checks every cell. It makes no claim about the full time series. Nearly identical acceptance rates alone do not protect a comparison.

## 5. A prospective experiment

Finish any filtering before choosing an independent input. Implement a controlled preparation in the plane, isolate the permitted channel, draw the question later and log every attempt. Alternatively allow pre-probe rejection. Under uniform independent attempts credit 1 for a hit, 0 for a miss and 1/2 for a decline. The inequality gives conditional mean at most 3/4 even when strategies vary with the past. Use the factor $x(a/h)+(1-x)(1-a)/(1-h)$ for fractional credit $x$. Score missing post-probe answers as misses. Isolation and independent choices still require physical checks.

For context see [random access codes](https://arxiv.org/abs/0810.2937), [dimension witnesses with loss](https://arxiv.org/abs/1207.2574) and [detection loopholes](https://arxiv.org/abs/1210.1272). These ideas predate this note. The calculation here concerns this table, the writer's pre-probe selection and a tight interpolation. No priority claim is made.
