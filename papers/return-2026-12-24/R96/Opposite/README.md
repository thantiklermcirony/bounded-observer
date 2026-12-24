# Two fair bits can distinguish two sources

[Research map](../README.md) · [Run the experiment](../Demo/index.html) · [Arithmetic enclosures](check.py) · [Results](results.txt) · [Angular inverse](../Spectrum/README.md)

Each station records a fair coin on every window. Any number of these independent local bits has the same law under A and B. Their **agreement** reveals the source. Here is a design giving less than one percent conditional error under either law with 12,000 paired windows, even if at least 128 independent decays overlap in each window with equal amplitudes. This is a classical model experiment. The [radiation calculation](../Field/README.md) addresses the very different question of whether such readings can be acquired.

## 1 · Place stations on opposite sides of the source

Use common parallel transverse axes in the known rest frame. Read the same signed plus component at both stations. In the leading model let $P$ be the ensemble and angular mean of $H(\mathbf n):H(\mathbf n)$ and $Q$ that of $H(\mathbf n):H(-\mathbf n)$. Isotropic rotations imply zero signed means, variances $P/4$ and covariance $Q/4$ by averaging around the viewing axis. In particular $\rho=Q/P$.

We compute $Q$ by pairing the event with its spatial mirror. Evaluate both fields at $\mathbf n$. The mirror has the same TT plane and projection as the original at $-\mathbf n$. In [the conserved angular kernel](../../R95/Power/README.md) use the bilinear contraction with one leg in each event. Replace the Minkowski product $g_{ij}$ by $2E_iE_j-g_{ij}$. The cancellation of collinear logarithms still holds by conservation of each complete event separately, including the incoming parent. Assume the photons are neither parallel nor opposite. A regulator on the photon masses permits the same angular integration as before. The transverse matrices remain uniformly bounded.

For one event write $x,y$ for photon energies, $m=1/4$ for daughter mass, $z=1-x-y$, $u=(1-m^2)/2$, $t=x+y-u$ and $q=\sqrt{z^2-m^2}$. Put

```math
\begin{aligned}
L(b)&=b\log(2b),\quad
J(g)=(g^2-m^4/2)\mathrm{arcosh}(g/m^2)/\sqrt{g^2-m^4},\\
D(a,b)&=L(a)+L(b)-(a+b)\log m,\\
C&=1/2-2(z^2-m^2/2)\mathrm{arcosh}(z/m)/q-2[L(x)+L(y)] .
\end{aligned}
```

The event contributions to the two averages are

```math
\begin{aligned}
P_e&=C+m^2/2+2[L(t)+D(u-y,u-x)],\\
Q_e&=C+J(2z^2-m^2)+L(2x^2)+L(2y^2)\\
&\quad+2[L(2xy-t)+D(2xz-u+y,2yz-u+x)].
\end{aligned}
```

An independent computation uses $Q_e=\sum_{\ell\ge2}(-1)^\ell\mathcal P_\ell$, since the electric degree $\ell$ tensor acquires parity $(-1)^\ell$. The replay compares this truncated sum with the direct formulas, for which it uses ball arithmetic.

## 2 · Design choices

Each drawing chooses one pair uniformly. Both laws in each row have identical lists of individual energies and totals, hence identical $P$. The photon energies in the second row are in hundredths. They were selected by a numerical linear search on that grid, then checked directly. The search maximized a correlation difference subject to equal histograms and totals and unit mean power. We make no claim of global optimality or that nature chooses the redesigned spectrum.

| Units | Law A | Law B | $\rho_A$ | $\rho_B$ |
|---|---|---|---:|---:|
| 1/25 | (6,8), (7,8), (7,9) | (7,7), (6,9), (8,8) | .386495 | .386188 |
| 1/100 | (7,40), (23,44), (24,27) | (7,44), (23,24), (27,40) | .909157 | .865460 |

The absolute gap in $\rho$ grows by a factor of 142.56. This factor refers only to that gap. It does not measure detector sensitivity or a gain in bits.

## 3 · Overlap and one retained bit per station

Let $X_i,Y_i$ be the signed plus readings for event $i$ divided by $\sqrt{P/4}$ for the chosen table. Independent isotropic rotations make each pair invariant under joint sign reversal. From [R95's angular cap](../../R95/Quantum/README.md), $`|X_i|,|Y_i|\le H_*=(1-m^2)/\sqrt P`$. Form

$$
X=\sum_i u_i X_i,\qquad Y=\sum_i u_i Y_i,\qquad \sum_i u_i^2=1 .
$$

Use the same weights on both sides after calibration. The weights and counts may vary independently of the event draws. They are normalized by the expected RMS conditional on those weights, **not** by the measured size of a given window. Then $\mathbb E XY=\rho$ exactly. By comparison the departure of $\mathbb E X^4$ from 3 equals $(\mathbb E X_i^4-3)\sum u_i^4$ by independence and zero means. Equal weights suppress each fourth-moment difference by $1/n$ while preserving the two-station correlation.

For the second row take $t_0=2.8$. Generate independent local random signs with conditional expectations $\sin(t_0 X)$ and $\sin(t_0 Y)$. Each marginal sign is exactly fair by symmetry. The product has mean

$$
M=\tfrac12\left(\prod_i \mathbb E\cos[t_0 u_i(X_i-Y_i)]-
                 \prod_i \mathbb E\cos[t_0 u_i(X_i+Y_i)]\right).
$$

Use the elementary bounds $1-r^2/2\le\cos r\le1-r^2/2+r^4/24$ obtained by successive integration. For $d=t_0^2(1\mp\rho)$ respectively, each factor is between $1-du_i^2$ and $`1-du_i^2(1-t_0^2H_*^2u_i^2/3)`$. If $\max_i u_i^2\le1/N$ with $N=128$, the lower factors are positive. Using $-x/(1-x)\le\log(1-x)\le-x$ gives product bounds

```math
\exp[-d/(1-d/N)]\ \le\ \text{product}\ \le\
\exp[-d(1-t_0^2 H_*^2/(3N))].
```

This holds for any number of terms satisfying the weight bound. No Gaussian limit is used. The [enclosures](results.txt) give $M_A>0.24430330$ and $M_B<0.18660807$. Select A for mean sign product above **0.215**. Rounding each local probability to the nearest multiple of $2^{-14}$ with complementary tie handling changes the product expectation by at most $2/2^{14}$. Both margins remain above 0.028. For 12,000 independent windows, the one-sided Hoeffding bound on either error is

$$
\exp[-12000(0.028)^2/2]<0.00906 .
$$

For completeness, a sign centered by its mean has log moment generating function with value and slope zero at zero. Its second derivative is a variance under tilted probabilities, bounded by one for a sign. Integration gives the quadratic bound $t^2/2$. Apply exponential Markov to the independent sum and optimize. Fairness is exact with the unrounded rule or any complementary rule, using a symmetric tie coin if needed.

**Cost and failure conditions.** The one bit is the output retained from a locally resolved signed amplitude. A known RMS or calibration run, agreed axes, a shared event window, stable independent randomizers and adequate local precision are resources. Unpaired windows give mean product zero under both laws. Correlated noise, unequal geometric response, independent unknown phases or source selection can imitate a difference. A signal scaled below an additive noise floor cannot be made measurable by normalizing it mathematically. The [demo](../Demo/index.html) shows the ideal experiment. The [Lean file](../Rank/Rank.lean) checks the bit-product and normalization algebra. The probability proof above and the numerical bounds are separate.
