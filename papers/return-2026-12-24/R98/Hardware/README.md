# A qubit test that checks its own dimension assumption

[R98](../README.md) · [Raw count table](PD192v1_QILGST_Q3_ZeroDrive_200515-final.txt) · [Offline calculation](check.py) · [All 39 delays](results.txt)

**Measured data.** In a superconducting transmon experiment, a short wait after reading the qubit leaves a detectable trace in subsequent operations. At 500 ns, a fixed four-coordinate, trace-preserving description must miss at least one tested final probability by **more than four percentage points**. At 2,020 ns the same test finds no contradiction. Under the fixed qubit model there, the unread intermediate measurement and delay retain **less than 3.2%** of the initial Bloch volume. The two control rotations remain statistically compatible with unit determinant.

These are simultaneous bounds under the independent-shot assumptions below. We reanalyze an existing experiment. The original researchers already reported failure of a Markovian model at short delays and studied the residual cavity field as its cause. Our question is how much one can conclude from raw counts, determinants and rank alone. [Rudinger et al., experiment and Fig. 3](https://arxiv.org/pdf/2103.03008#page=4)

## 1. Source and attribution

Kenneth Rudinger, Guilhem Ribeill, Luke C. Govia, Matthew Ware, Erik Nielsen, Kevin Young, Thomas A. Ohki, Robin Blume-Kohout and Timothy Proctor, [Data and code for “Characterizing mid-circuit measurements on a superconducting qubit using gate set tomography”, v1.0.2](https://doi.org/10.5281/zenodo.5146074), Zenodo, 2021. The [record metadata](https://zenodo.org/api/records/5146074) specify [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Attribution and this license apply to the bundled table. No endorsement is implied.

The file here is the unmodified **experimental** member under 2103.03008/data/ with the same basename from the [source ZIP](https://zenodo.org/records/5146074/files/2103.03008.zip?download=1). The archive readme identifies the data directory, and its experiment notebook loads this table separately from simulations. No notebook code was executed. The calculations and contrasts below are our own.

| Object | SHA-256 |
|---|---|
| ZIP | e3735bfc0d279f4bb9c477297610e686f098f64dc20c6c80b6c0b86d3414e794 |
| Table | 2ce200cc68ab65f508429c5ae61ded7233ecf51b4cb2e87ce9a8b7ee110be972 |

The [protocol](https://arxiv.org/pdf/2103.03008#page=3) used one transmon in a five-qubit device. The table covers 128 circuits at each of 39 delays from 500 to 2,020 ns, with 1,024 shots per circuit and delay, or 5,111,808 shots. Analyze each delay separately. In a circuit containing Iz, sum p0:0 and p1:0 for the final-zero count. This discards the intermediate result without selecting shots. Otherwise use count 0. Parentheses denote the inserted operation. Identical circuit strings share counts and must not be treated as new trials.

## 2. Eliminating the unknown preparation and readout

In execution order take prefix and suffix words from

$$
F=(\varnothing,\ Gx,\ Gy,\ GxGx,\ GxGxGx,\ GyGyGy).
$$

Let $H_g(i,j)$ be the final-zero probability after prefix $F_j$, insertion $g$, suffix $F_i$. Use $H=H_\varnothing$ without insertion. The four insertions are idle Gi, two intended quarter turns Gx and Gy, and Iz including the delay. No fidelity of the prefixes or suffixes is assumed.

Write $L=(I_3,-I_3)$ and $T_g=L H_g L^\top/2$, with $T$ from $H$. Pairing nominal opposite fiducials improves contrast. The algebra also works for imperfect pairs. Suppose all prefixes give fixed normalized qubit states, all suffixes give fixed effects independent of history, and $g$ is a common trace-preserving channel. Differences of normalized input states are traceless. On the three-dimensional traceless space the factors are

$$
T=AB,\quad T_g=A R_g B,\qquad
T^{-1}T_g=B^{-1}R_g B,\quad
\det R_g=\det T_g/\det T .
$$

Here $B$ has the half-differences of the three state pairs as columns, $A$ contains differences of suffix effects and $R_g$ is the linear part of the Bloch action. Invertibility follows from the baseline determinant bound. Equivalently append the trace row and a normalized mean input to make a four-coordinate matrix with top row $(1,0,0,0)$. Translation drops out of its determinant.

For a completely positive trace-preserving qubit channel, $|\det R_g|$ is the volume ratio of the image of the Bloch ball to the original ball. Unitary evolution gives ratio one. This is neither a fidelity nor a fraction of shots lost. A small ratio for an unread measurement is expected. It concerns a reduced output, with no conclusion about reversible dynamics of the entire device and environment.

| Insertion at 2,020 ns | Estimated determinant ratio | Simultaneous enclosure, rounded outwards |
|---|---:|---:|
| Gi | 0.98858 | [0.508, 1.965] |
| Gx | 0.99932 | [0.485, 2.072] |
| Gy | 0.99873 | [0.504, 1.998] |
| Iz | 0.00001944 | [−0.03071, 0.03103] |

The intervals are unconstrained by complete positivity. Broad control intervals do not establish low gate error or unitarity. We cannot even resolve the sign of the small Iz determinant.

## 3. Check the assumed state space first

Let $e_j$ be a coordinate vector indexed from zero, $b=\mathbf1/6$, $r_i=e_i+e_{i+3}$, and $v=H_g e_j-H b$. Define

```math
S=r_i^\top H L^\top/2,\qquad d=L v,\quad w=r_i^\top v,\qquad
K=\begin{pmatrix}T&d\\S&w\end{pmatrix}.
```

All four columns represent differences of normalized states as seen by the same four linear tests. Any normalized four-coordinate description with fixed tests puts these differences in a space of dimension at most three. Thus $\det K=0$. A nonzero determinant requires at least five coordinates **including normalization** in a shared linear description. This does not count physical levels. Drifting controls, context-dependent suffixes or an unmodeled environment can each invalidate the four-coordinate account.

For the empty prefix, Iz and suffix pair $(\varnothing,GxGx)$, the 500 ns reading has $\hat w=0.73324$. The determinant lower bound is positive at **500, 540, 580, 620, 660 and 700 ns**. Even enlarging every underlying circuit probability interval at 500 ns by an additional 0.04 in either direction leaves $\det K>0.0409$. Therefore no shared normalized four-coordinate model can approximate all those population probabilities to within 0.04. This argument allows arbitrary affine effects and requires no positivity fit.

The script also scans all four insertions, three suffix pairs and six prefixes by a cheaper bound. If $\gamma=\min_i(|T_{ii}|-\sum_{j\ne i}|T_{ij}|)>0$, the largest-coordinate equation gives $`\|T^{-1}d\|_\infty\le\|d\|_\infty/\gamma`$. The rank condition implies $w=ST^{-1}d$. A positive lower bound on $`|w|-\|S\|_1\|d\|_\infty/\gamma`$ rejects it. This weaker test detects only the first four delays. A negative margin or nonpositive determinant lower bound is inconclusive. A determinant ratio at a rejected delay remains a table statistic, without a valid fixed-channel interpretation.

## 4. Uncertainty and replay

Each linear quantity is $Q=\sum_c a_c p_c$ over distinct circuits within one delay. Combine repeated occurrences before computing uncertainty. For independent bounded shots within and across those circuits, [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) gives

$$
\Pr\left(|\widehat Q-Q|>\sqrt{15\sum_c a_c^2/(2N)}\right)\le 2e^{-15},\qquad N=1024.
$$

Use 45 entries of $T_g$ including the baseline, nine of $S$, 72 of $d$ and 72 of $w$ per delay. A union bound over all 7,722 forms gives failure probability below 0.00473. No independence between forms or delays is required. A systematic discrepancy of at most $\epsilon$ per circuit enlarges each radius by $\epsilon\sum_c|a_c|$.

The script scales all entries by $6N$ and rounds confidence radii up to integers. A determinant is affine separately in every entry, so its extrema on a box occur at corners. It checks 512 corners for each three-dimensional determinant and 65,536 for the selected four-dimensional determinant at each delay. The smallest baseline lower bound exceeds 0.54. All inequality tests use integer arithmetic. Displayed decimals are rounded.

**Weaker independence check.** Even if different circuits are dependent, provided each circuit's own shots are independent, simultaneous ±0.09 boxes on all 4,992 circuit probabilities fail with probability at most $2(4992)e^{-2N(0.09)^2}<0.00063$. These alone still give a positive 500 ns determinant lower bound and a conditional 2,020 ns absolute Iz ratio below 0.25. With the stronger independence assumptions both sets of statements have joint coverage above 99%. The released counts cannot establish shot independence or exclude slow correlations. The analysis is retrospective and applies to this stated family of contrasts.

Run **python -B check.py** offline with the standard library. The [replay](results.txt) includes every delay, checks the source hash and shot totals, and reports both the successes and inconclusive tests. This is an application of finite-dimensional tomography to published data. It provides no exclusive evidence for the Bounded Observer programme.
