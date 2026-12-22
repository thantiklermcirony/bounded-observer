[All studies](../../ORDER.md) · [Original source](../../collection/Selection-Clock/Delay.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A working memory has a deadline

[One-step optimum](../Locality/Peak.md) · [Clock assumptions](../Locality/Rates.md) · [Calculation](../../collection/Selection-Clock/delay.py) · [Bounds](../../collection/Selection-Clock/delay.txt)

How far ahead does the record have to work? In the 450-sign example the setting with the most information about the next update loses almost everything before 2,048 updates. A five per cent increase from the old manuscript's 1.05 setting still lets a suitably written external bit be read with better than 93.475% accuracy after that delay.

This comparison uses the same count dynamics throughout. It separates predicting the register's own future, retaining a fact written once, and learning a fresh fact beyond the register. Only the first two are possible with no further inputs.

## 1. What the delay changes

For $N$ signs let $x_i=2i/N-1$, $b_i=2^{-N}\binom Ni$ and

$$
P_{ij}=\frac{b_j e^{NAx_i x_j}}{\cosh(Ax_i)^N},\qquad
\pi_i=\frac{b_i\cosh(Ax_i)^N}{Z},\qquad Z=\sum_i b_i\cosh(Ax_i)^N .
$$

This is the stationary redraw model. The conditional probability of a plus is $(1+\tanh(Ax_i))/2$. Full records have exactly the same predictive information as counts at every positive integer lag because their labels given the counts are fresh uniform permutations. Use base-two entropy for the reported information. The [computed table](../../collection/Selection-Clock/delay.txt) uses $I_k=H(\pi)-\sum_i\pi_i H(P^k_{i,\cdot})$.

| Coupling | One redraw | Four | 64 | 256 | 2,048 |
|---:|---:|---:|---:|---:|---:|
| 1.043122863 | **2.42339** | 1.54783 | 0.39270 | 0.03684 | below 0.000001 |
| 1.05 | 2.41014 | **1.55540** | 0.50299 | 0.08892 | below 0.000001 |
| 1.08 | 2.13202 | 1.38850 | 0.89081 | 0.65222 | 0.07499 |
| 1.1025 | 1.90288 | 1.23802 | 0.98270 | 0.93229 | 0.65980 |
| 1.15 | 1.62613 | 1.09369 | **0.99994** | **0.99972** | **0.99804** |

Bold marks the largest among these rows only. Use two clocks. The first waits exactly $k$ redraws. The second waits physical time $t$ with redraws occurring at an independent Poisson rate $\nu$. With $u=\nu t$, the count kernel for the second clock is $e^{u(P-I)}$ by the Poisson series. Here only counts are scored since no redraw leaves all labels untouched. State-dependent waiting times or conditioning on a successful event change the experiment.

**Certified bounds for either $k=2048$ or $u=2048$**

| Coupling | Information in the delayed count about the starting count | Recovering a fair bit written at the start |
|---|---:|---:|
| $0\le A\le1.043122864$ | below $3\times10^{-8}$ bits | below 50.0004% for every allowed writing rule |
| 1.05 | below $3\times10^{-5}$ bits | below 50.011% for every allowed writing rule |
| 1.1025 | above 0.652 bits | above 93.475% for a constructed writing rule |

The first interval contains the entire [certified one-step peak](../Locality/Peak.md#2-the-finite-calculation-and-certification). Writing rules must leave the **unconditional** count distribution at $\pi$ and have no side channel to the reader. We chose the delay to exhibit the separation. No measured physical lifetime is being asserted.

## 2. What an equilibrium record knows about an external sign

Let $B=\pm1$ be fair. The most general one-time preparation preserving the stationary marginal is $\Pr(X_0=i\mid B)=\pi_i(1+Bv_i)$ with $E_\pi v=0$, $|v_i|\le1$. Denote either delay kernel by $K$. Reversibility follows from symmetry of $\pi_iP_{ij}$ and extends to $K$. Hence the posterior mean of $B$ at delayed count $j$ is $`(Kv)_j`$. Optimal accuracy is exactly

$$
p_{\rm read}=\tfrac12(1+E_\pi|Kv|).
$$

If $B$ is independent of preparation and all future evolution, $v=0$ and the answer stays 50% even for a perfect reader. If the joint law with a static fact is required to be stationary under the same source-independent redraw, positivity of every entry forces each conditional law to equal the unique invariant law. Thus $v=0$ again. A separately written correlation can decay even while the register alone remains exactly at equilibrium. For weak writing with $E_\pi v^2\le d^2$, Cauchy–Schwarz gives $p_{\rm read}\le(1+d\rho_K)/2$, where $\rho_K$ is the largest absolute nonconstant eigenvalue.

There is a related limitation for a truly changing environment. If $B$ independently flips between preparation and reading with probability $q$, the advantage over chance is multiplied by $|1-2q|$. A perfect storage medium cannot predict a new independent challenge. Evidence has to enter the system.

## 3. Certifying the separation without trusting small numerical eigenvalues

$P$ is self-adjoint in the $\pi$ inner product. Its eigenvalues are nonnegative since the quadratic form of its equilibrium flux is a sum of squares. Expand $e^{NAxy}$ in powers, obtaining nonnegative coefficients times products of identical monomials. For either delay kernel let its nonconstant eigenvalues be $\beta_2,\ldots,\beta_{N+1}$. Jensen's inequality on the log likelihood ratio and a squared matrix norm give

$$
I(X_0;X_{\rm delayed})
\le \log_2\sum_{ij}\frac{\pi_i K_{ij}^2}{\pi_j}
=\log_2\left(1+\sum_{j=2}^{N+1}\beta_j^2\right).
$$

Here the matrix with entries $\sqrt{\pi_i}K_{ij}/\sqrt{\pi_j}$ is symmetric and has the same eigenvalues as $K$.

Take an odd, strictly increasing test vector $w$ with endpoints $\pm1$. If $`(Pw)_i\le r w_i`$ for $x_i>0$, the same bound holds at every smaller nonnegative coupling. Indeed a binomial with larger plus probability stochastically dominates one with smaller probability, by using the same uniforms for all draws. $P$ preserves increasing functions. It also preserves the order between odd vectors compared on the positive half since $P_{ij}\ge P_{i,N-j}$ for $x_i,x_j>0$. Thus $0\le P^k w\le r^k w$ on the positive half.

For any nonconstant eigenvector $g$, take $C$ large enough that $Cw\pm g$ are increasing on this finite grid. Applying $P^k$ shows that the absolute difference of the propagated $g$ between any two sites is at most $2Cr^k$. Taking $k$-th roots gives $|\lambda_g|\le r$. Hence $\rho_K\le r^k$ or $e^{-(1-r)u}$ respectively.

Conversely if $`(Pw)_i\ge r w_i`$ on the positive half then $K w\ge r^k w$ there for exactly $k$ redraws. For $u=k$ the Poisson factor $e^{-(1-r)k}$ is at least $r^k$. Use $v=w$ to write the external sign. Optimal reading has accuracy at least $(1+r^k E_\pi w^2)/2$ since $|w|\ge w^2$. For information between the two counts, independently randomize each endpoint to a sign of conditional mean $w$ at that count. Both signs are fair and their correlation is $E_\pi[wKw]\ge r^k E_\pi w^2$. Processing the counts cannot increase information. With $p=(1+r^k E_\pi w^2)/2$, this gives $I\ge1-h_2(p)$, where $h_2$ is binary entropy in bits.

[The program](../../collection/Selection-Clock/delay.py) uses 112 ordinary matrix-vector products only to suggest rational witnesses. It verifies monotonicity, oddness and the inequalities afresh with 128-bit real ball arithmetic. For $t=e^{2Ax_i}$ it encloses $`(Pw)_i`$ by evaluating $\sum_j\binom Nj w_j t^j/(1+t)^N$ using Horner's rule. The upper ratios are 0.994186 and 0.995871. At 1.1025 the lower ratio is 0.9999338 and the mean square exceeds 0.99576. These constants imply the certified table independently of the rounded numerical estimates.

## 4. The exact exponential timescale for a single surviving bit

Now let the size grow at a fixed $A>1$. Use natural logarithms for exponential rates. Let $m>0$ solve $m=\tanh(Am)$ and $J(x)=[(1+x)\log(1+x)+(1-x)\log(1-x)]/2$. Define
$$
\Delta(A)=\log\cosh(Am)-J(m)=2\log\cosh(Am)-Am^2.
$$
For delay $k=\lceil e^{\tau N}\rceil$ or Poisson mean $u=\lceil e^{\tau N}\rceil$,

```math
\boxed{
\lim_{N\to\infty} I(X_0;X_{\rm delayed})=
\begin{cases}
1\ \text{bit},&0<\tau<\Delta(A),\\
0,&\tau>\Delta(A).
\end{cases}}
```

No claim is made at equality. The [earlier count estimate](../Locality/Rates.md#4-a-limit-connecting-the-two-manuscripts) gives $\log Z=N\Delta(A)+O(\log N)$ by binomial bounds and the nearest grid point to $m$.

**Lower bound.** Separate negative means from nonnegative ones. At stationarity the chance per redraw of crossing this cut is at most $1/Z$. Indeed for a crossing $xy\le0$, so the flux $\pi_iP_{ij}=b_i b_j e^{NAxy}/Z$ is bounded by $b_i b_j/Z$. A union bound, also after averaging the independent Poisson count, gives vanishing probability of any crossing when $\tau<\Delta$. The split becomes fair by reflection and vanishing mass at zero. Agreement on this bit gives at least one bit in the limit by the binary entropy bound on the error.

**Upper bound.** We show that at most one nonconstant eigenvalue can live this long. Write $F(x)=\log\cosh(Ax)-J(x)$ and $f(x)=\tanh(Ax)$. On each half of the grid make a tree rooted at the largest absolute grid value at most $m$ on that half. Take $N$ sufficiently large. For each nonroot site $x$ choose a parent $y$ strictly closer in index to that root and within $4/N$ of $f(x)$. Such a choice exists because $f$ pulls the magnitude toward $m$ and does not overshoot it. Round toward the root, advancing one grid step if needed, and clip at the root. The zero site if present goes toward the positive root.

For every such edge $P(x,y)\ge c_A/(N+1)$. Indeed $b(y)\ge e^{-NJ(y)}/(N+1)$ by the binomial mode estimate. The exponent $Axy-J(y)-\log\cosh(Ax)$ has value and derivative zero at $y=f(x)$ and bounded second derivative near it for fixed $A$, since $|f(x)|\le\tanh A<1$. Thus rounding costs at most $O_A(1/N)$ in the full exponent.

The descendants of $x$ are on its own side of the root and farther from it. Since $F$ increases with magnitude up to $m$ and decreases beyond it, their total mass including $x$ is at most $(N+1)^2\pi(x)$ by the same binomial bounds. The rounding of the root is harmless since the first larger grid magnitude already exceeds $m$.

For a function $g$ with zero conditional mean separately on each half, bound its squared norm by replacing each half's mean by its root value in the squared deviations. Telescope to the root and apply Cauchy–Schwarz to each path, at cost at most $N$ times the sum of squared edge differences. Each edge is used by at most its descendant mass. Dividing by the edge flux yields

```math
\|g\|_\pi^2\le C_A(N+1)^4\langle g,(I-P)g\rangle_\pi.
```

The form on the right sums squared differences with the equilibrium flux once per undirected edge. The two zero-mean constraints cost two dimensions. Thus $\lambda_3\le1-c_A/(N+1)^4$ by the variational principle. All nonconstant modes except possibly the second vanish in the squared-norm information bound on either exponential clock. Its upper limit is therefore one bit.

To bound the remaining mode, join the two trees by the edge straddling zero. Its flux is at least $c/[(N+1)^2 Z]$ from the central binomial bounds. Telescope the variance using paths between all pairs of sites. A tree edge with inner endpoint region $|x|\le m$ has $F(x)\ge0$, hence flux at least $c_A/[(N+1)^2 Z]$. For an outer edge the separated side away from the centre still contains only its descendants, so the earlier mass bound applies. The variance identity $\mathrm{Var}(g)=\frac12\sum_{ij}\pi_i\pi_j(g_i-g_j)^2$ and path lengths at most $N$ now give
$$
1-\lambda_2\ge c_A/[(N+1)^4 Z].
$$
For $\tau>\Delta$ this kills even the second mode on either clock. The same argument is uniform along the one-step maximizing sequence $`A_N=1+\lambda_*/\sqrt N+o(N^{-1/2})`$. Its roots satisfy $m\gg1/N$, the rounding constants remain bounded and $\log Z=o(N)$. Thus **the previous optimum retains zero limiting information at every positive exponential delay**.

At fixed finite $N$ every finite coupling loses all information as delay tends to infinity. But sending $A$ to infinity first leaves a fair aligned sign that preserves one bit at any fixed positive redraw lag. In fact the supremum over $A$ tends to one bit at long delays. On any bounded coupling interval positivity gives uniform mixing by a common lower bound on all transition entries. Along $A\to\infty$ the count entropy tends to one bit, an upper bound at every lag. Approaching this long-delay supremum therefore requires unbounded couplings in this unconstrained model. The conclusion changes once a physical cost or a maximum coupling is imposed.

The surviving sign can be a faithful register of an old event and simultaneously useless about a newly independent event. Any proposed mechanism selecting a coupling for survival needs to specify which fact matters, how long it persists, and how the reader gets fresh evidence.
