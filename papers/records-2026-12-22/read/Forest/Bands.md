[All studies](../../ORDER.md) · [Original source](../../collection/Forest/Bands.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Does averaging rescue a global measurement?

[Guide](README.md) · [Causal theorem](Domain.md) · [Construction](../../collection/Forest/wide.py) · [Nine targets](../../collection/Forest/wide.txt) · [Smoothness](Resolution.md)

**In this unrestricted class, even nine global summaries can be misleading together.** We keep the Early evolution, change its initial power and aim to recover nine summaries of Cos4's later matter spectrum. Equality of accessible laws with Early is exact in the infinite construction. The nine matches to Cos4 are numerical. This is a third state designed from both calculations. It does not turn the actual Cos4 state into Early.

## 1. What is being matched?

Use the three nearby closed-space centres $K_0$ in [Domain](Domain.md). At redshift 2.34, on the discrete shell grid, compute the target power multiplier
$$
 t_j=(T_{\rm Cos4}(b_j)/T_{\rm Early}(b_j))^2
$$
from the cubic interpolation of [direct signed matter transfers](../../collection/Forest/transfer.txt). The powers evolve with the same supplied primordial normalization. For each centre use its single value and the weighted geometric mean of $t_j$ for $|\log(b_j/b_{K_0})|\le a$, for $a=0.05,0.10$. Weights are proportional to $1/j$ in each window. This is the closed-grid counterpart of [chapter 36](../Flow/Shape.md), with three differences made explicit. The epoch is updated, frequencies are rounded to nearby discrete modes and we use logarithmic weights on individual global shells. No effective bandpower of a survey is identified with this statistic.

## 2. A whole family of invisible changes

Take every integer $K$ in the union of the widest windows, 46,882 indices. Split each window into three disjoint groups. The first comprises the 25 closest integers to its centre, the next the remaining inner window, and the last the outer remainder. Assign one coefficient $v_K$ per group. With $p$, $h$, $A$ and $B$ defined in [the proof](Domain.md), put

```math
 A'_j=A_j+\frac17\sum_K (-1)^{K+1}v_K A_K B_{jK}.
```

This **finite sum of infinite sequences** is invisible on the same angular interval for every choice of coefficients. The sign makes the perturbations add at even degrees of $j=n+1$ and reverse at odd ones. In particular the modulation is invisible before any fitting to the targets. The fit uses only the two simulated transfer curves.

### All-degree positivity

Put $V=\max_K|v_K|$. Each selected $K>50000$. Use the bound on the algebraic factors in [Domain §4](Domain.md). For $u=|j-K|\le20$ we need a majorant for both sinc powers. In particular at $u=20$ the other coefficient need **not** vanish when $K$ varies. For every $0\le u\le20$, put $x_u=3.14u/20$. On the first lobe monotonicity and the Taylor inequality bound the sinc by $1-x_u^2/6+x_u^4/120$. The other sinc has magnitude at most $20/(\pi K)$, below this polynomial's minimum on that interval. There are at most two indices for each positive $u$. For $u>20$ the polynomial growth contributes at most another $(u/20)^{11}$ times the value at 20. The tail after both sides are summed is bounded by $10/3^{16}$ times that common value, using $\sum_{u>20}(20/u)^5\le5$.

Hence

```math
 \left|\frac{A'_j}{A_j}-1\right|\le\frac{V}{7}
 \left(1+\frac{20}{49998}\right)^{11}
 \left[1+2\sum_{u=1}^{20}(1-x_u^2/6+x_u^4/120)^{16}
 +10/3^{16}\right]<0.983 V
```

for $V>0$. The last comparison is checked with rational arithmetic. The fitted $V<0.884$ guarantees a power multiplier **above 0.131** on every included and omitted degree. The spectra are positive. The loss of uniqueness does not rely on making a power negative.

## 3. Results of the fit

| Centre | Centre coefficient | Inner remainder | Outer remainder |
|---:|---:|---:|---:|
| 56920 | 0.1099983823 | 0.4659699879 | 0.4881388034 |
| 75900 | 0.5091307724 | 0.8836234092 | 0.8747713144 |
| 101200 | 0.2326427761 | 0.6420267764 | 0.5862811986 |

The [nine comparisons](../../collection/Forest/wide.txt) use bounded least squares, analytic derivatives and rounded coefficients. The largest numerical log discrepancy is $5.3\cdot10^{-11}$ or less. This accuracy concerns matching tabulated functions, not the underlying physics. The calculation of the multipliers retains $|j-K|\le64$ and drops $h_{j+K}$. For target degrees $`50000<j,K<120000`$, the algebraic ratio is below $3^{11}$. The omitted magnitude is at most
$$
 \frac{3^{11}}{7}\left(\frac{2(20/3)^{16}}{15\cdot64^{15}}
 +46882(20/300000)^{16}\right)<4.2\cdot10^{-11}.
$$
Divide by 0.131 for the corresponding conservative log bound. The check against complete sums at selected points is also in the table. No rigorous floating point bound is claimed.

| Multiplier relative to Early | Low | Middle | High |
|---|---:|---:|---:|
| Single centre | 0.892440 | 0.502157 | 0.772515 |
| Geometric mean, log half-width 0.05 | 0.890551 | 0.504516 | 0.778859 |
| Geometric mean, log half-width 0.10 | 0.884684 | 0.511268 | 0.798878 |
| Arithmetic mean of multipliers, log half-width 0.10 | 0.999979 | 0.999972 | 0.999999 |

Here lies the effect. At the middle centre power falls by nearly half. Just one degree away it rises by nearly half. Farther inside the same band the alternation can be stronger. Arithmetic sums nearly cancel, whereas logarithms give the small values substantial weight. The three geometric ratios are multiplied by 0.604779, 0.605782 and 0.608155. The arithmetic row averages multipliers with the same weights. It is neither a ratio of ordinary bandpowers nor a DESI measurement.

## 4. How finite can the construction be?

If a hard cutoff $J_c$ is imposed on both spectra, the exact open-interval equality fails. However the absolute difference of the two truncated covariances in the gap is at most the absolute omitted tail of the change. Normalize by the sum of baseline variances **in the selected bands**. Use $d=5$ for the potential or $d=9$ for its Laplacian, normalizing the latter by $\sum_K b_K^4 A_K$. Since $|Z_j|\le1$, an upper bound is
$$
 \frac{V}{7}\max_K
  \left(1+\frac{J_c-K}{K-2}\right)^d
  \frac{(20/\pi)^{16}}{(15-d)(J_c-K)^{15}} .
$$
Indeed for $u\ge U=J_c-K$ the growth is at most $(u/U)^d$ times its value at $U$. Sum the tail by an integral. The maximum is at an endpoint since the logarithm of the displayed expression is convex in $K$. At $J_c=150000$ even replacing $V$ by one gives bounds below $9\cdot10^{-58}$ and $5\cdot10^{-57}$ respectively. See [calculation](../../collection/Forest/smooth.txt). These are bounds on normalized covariance entries. They are **not** limits on distinguishability by every possible noiseless instrument in a finite model. Exact analytic continuation with infinite precision would be a different experiment.

## 5. What could exclude this example?

The initial state encodes coordinated structure at alternating angular degrees, nearly the finest possible variation of global shell power. A causal mechanism preparing the initial law, a physical bound on this variation, or a restriction to analytic correlations could exclude it. A stipulation of smooth initial power would select against it by assumption. The challenge is to derive such a restriction from the actual preparation process. [Resolution](Resolution.md) provides a quantitative sufficient test on a continuous band.

For clarity, equality in this paper concerns the accessible **probability law** for the new state and Early. It never follows from the small residuals of the nine-value fit. That equality follows from the common covariance gap for each kernel separately.
