# How close is a nearly passing network?

**R352 · A stability bound for the incidence test of R351**  
[Guide](README.md) · [Numerical replay](near.py) · [Recorded output](near.txt)

A weak loop phase can change exact rank immediately. The meaningful finite-resolution question is how close the observed matrix must be to an ordinary incidence description. For a fixed connected graph the answer is **at most a graph-dependent constant times the square root of the input errors**. Twisted cycles and a three-arm star show why a square root is necessary. The proof avoids taking a square root twice.

## 1. Inputs and distances

Take a specified connected simple graph with $n\ge2$ vertices and $m$ named edges. Write $B$ for its ordinary oriented incidence matrix with edges as rows. Let $A$ be a complex positive semidefinite row Gram with diagonal two. As in R351, divide an original Gram $G$ by $\sqrt{w_e w_f}$ entrywise, with $w_e=G_{ee}/2>0$. We compare $A$ to the candidate by

```math
d_F=\min_U\|UAU^\ast-BB^\top\|_F ,
```

where $U$ ranges over diagonal unitary matrices and the Frobenius norm counts both off-diagonal orders. Define $d_{\max}$ analogously using the largest absolute entry. No hidden column basis is identified.

Write $L_{ef}=|A_{ef}|$. At each vertex $v$ choose one incident reference edge $r$. Assume all proposed contacting pairs have nonzero magnitude. For two distinct incident edges define

$$
c_{ef}=\frac{\mathrm{Re}(A_{ef}A_{fr}A_{re})}
{L_{ef}L_{fr}L_{re}}
$$

when neither edge is the reference. Use $c_{ef}=1$ for a reference pair. The only triples required here have a common vertex. The graph is already supplied, so this step need not infer stars versus triangles. Construct two symmetric arrays with zero diagonal.

| Distinct edges | $J_{ef}$ | $R_{ef}$ |
|---|---|---|
| Meet at a vertex | $\sqrt{(L_{ef}-1)^2+2L_{ef}(1-c_{ef})}$ | $\lvert L_{ef}c_{ef}-1\rvert$ |
| Disjoint | $L_{ef}$ | $L_{ef}$ |

Set $`\eta=\|J\|_F`$, $`\epsilon=\|R\|_F`$. The difference matters. An angular error of size $h$ contributes order $h$ to $J$ and order $h^2$ to $R$ at unit magnitude.

Let $b=m-n+1$. For $b>0$ assume an upper bound $\rho$ on the **$`n`$th largest** eigenvalue of $A$. This controls the largest of the $b$ eigenvalues that should vanish. The corresponding eigenvalue of $G$ divided by $\min w_e$ is a valid upper bound by the singular-value inequality applied to the rescaled row factor. For a tree $b=0$ and the local tests alone give $d_F\le\eta$.

## 2. A computable certificate

For $b>0$, let $\gamma$ be the first positive eigenvalue of $B^\top B$, let $`\kappa=\sqrt{2\,\mathrm{maxdeg}}`$ and put $w=\sqrt{\rho+\eta}$. Use

$$
C=\sqrt n\left(1+\kappa\sqrt{2/\gamma}\right).
$$

If $`a=1/\sqrt n-\sqrt{\mathcal R}\,w>0`$, replace $C$ by $\min(C,1/a)$. Here $\mathcal R$ can be the maximum effective resistance with unit edge weights, or simply the graph diameter. Either choice gives $`|r_u-r_v|^2\le\mathcal R\|Br\|^2`$ for every real vector $r$, by the variational definition of resistance or Cauchy–Schwarz on a path.

Define

```math
K=\sqrt{2b}\,C+\sqrt{2/\gamma}\,(1+C),\qquad
s=\frac{K\eta+\sqrt{K^2\eta^2+4(b\rho+\sqrt b\,\epsilon)}}{2}.
```

Then

$$
\boxed{d_F\le\eta+2\kappa C\min(w,s).}
$$

One also has $d_{\max}\le\max J_{ef}+\sqrt2 C\min(w,s)$. For trees the second term vanishes. Multiplying the Frobenius bound by $\max w_e$ gives the corresponding upper bound for the original weighted Gram.

For a fixed graph suppose the absolute errors in all pair magnitudes, raw real star products and the cutoff eigenvalue from their ideal values are at most $\delta$, with $0<\delta<1/2$. Then $1-c_{ef}\le((1+\delta)^3-1+\delta)/(1-\delta)^3$, so $\eta=O(\sqrt\delta)$ and $\epsilon=O(\delta)$. The term $s$ is $O(\sqrt\delta)$. Using $w$ alone would yield only $O(\delta^{1/4})$. The constants can be large on poorly connected graphs.

## 3. Proof

**Fit the local phases.** At vertex $v$ put $Z_{rv}=1$ and $Z_{ev}=A_{er}/L_{er}$ for its other incident rows. Set all nonincident entries to zero. Then $E=A-ZZ^\ast$ has $|E_{ef}|=J_{ef}$. For incident pairs $u_{ef}=Z_{ev}\overline{Z_{fv}}$ has unit modulus and $|\mathrm{Re}(\overline{u_{ef}}E_{ef})|=R_{ef}$. These identities survive any common rephasing of the rows of the factors. The numerical budgets use only magnitudes and real products, even if the factors themselves are unknown.

Both $Z$ and $B$ have operator norm at most $\kappa$ by summing $|x_u|^2+|x_v|^2$ with a factor two over all edges. Write $`\sigma=\min_{\|x\|=1}\|Zx\|`$. For $b>0$ its square is the $`n`$th largest eigenvalue of $ZZ^\ast$, hence at most $\rho+\eta$ by eigenvalue perturbation. For a tree $\sigma=0$ by dimensions.

**Choose a common phase at each vertex.** Take a minimizing vector $x$, let $r_v=|x_v|$ and $x_v=r_v q_v$ with $|q_v|=1$, choosing any phase at zeros. The reverse triangle inequality gives $`\|Br\|\le\sigma`$. Since $`\|r\|=1`$, projecting onto the constant vectors gives

```math
\left\|r-\frac{\mathbf 1}{\sqrt n}\right\|^2
=2(1-\sqrt n\,\bar r)
\le 2(1-n\bar r^2)\le 2\sigma^2/\gamma
```

with $\bar r$ the mean. Thus $`\|Zq\|\le\sqrt n(1+\kappa\sqrt{2/\gamma})\sigma`$. If $a>0$, every $r_v\ge a$ by comparing with a largest component. For an edge $e=uv$,

```math
|(Zx)_e|^2=(r_u-r_v)^2+r_ur_v|(Zq)_e|^2.
```

Hence also $`\|Zq\|\le\sigma/a`$ in that case. Multiply columns by $q_v$ and rephase each row to agree with $B$ at one endpoint. The other endpoint's mismatch has modulus $`|(Zq)_e|`$ from before the change. In this gauge $`\|Z-B\|_F\le C\sigma`$. For a tree the fit is exact at this stage.

**Keep the first-order imaginary error out of the spectral estimate.** Continue in this gauge, including the same row change on $A$. Let $P$ project onto the bottom $b$ modes of $A$, and let $P_0$ project onto $\ker B^\top$. The latter is real. Put $`y=\|PZ\|_F`$. Since $ZZ^\ast$ has at least $b-1$ zero eigenvalues by its shape, the sum of its bottom $b$ eigenvalues is $\sigma^2$ even if additional zeros occur. The minimum-trace principle gives $\sigma\le y$.

The real part of $E$ now satisfies

```math
\|\mathrm{Re}\,E\|_F\le\epsilon+\sqrt2 C\sigma\eta .
```

Indeed the fitted phase $u_{ef}$ differs from the real incidence sign by at most the sum of the two endpoint mismatches, bounded by $\sqrt2 C\sigma$. Multiply this error by $J_{ef}$ and use the local real-part identity. For disjoint pairs the estimate is immediate. Also

```math
\|P-P_0\|_F^2
=2\mathrm{tr}(P(I-P_0))
\le 2\|PB\|_F^2/\gamma
\le 2(1+C)^2 y^2/\gamma .
```

Consequently

```math
\begin{aligned}
y^2
&=\mathrm{tr}(PA)-\mathrm{tr}(P_0E)-\mathrm{tr}((P-P_0)E)\\
&\le b\rho+\sqrt b\,\|\mathrm{Re}\,E\|_F+\|P-P_0\|_F\eta\\
&\le b\rho+\sqrt b\,\epsilon+K\eta y.
\end{aligned}
```

The real projector is crucial in the middle line. Solving the quadratic yields $\sigma\le y\le s$. Finally $`\|ZZ^\ast-BB^\top\|_F\le 2\kappa C\sigma`$. Adding the local residual proves the certificate. The entrywise bound follows from the two endpoint mismatches.

## 4. Converse and sharp examples

If $d_F\le d<1$, every pair magnitude is within $d$ of its target and $\lambda_n(A)\le d$ when $b>0$. For every tested star triple,

$$
1-c_{ef}\le\frac{3d^2}{4(1-d)}.
$$

In the optimal gauge let a contacting entry be $Lz$ with $|z|=1$ and target sign $s_0$. Then $|Lz-s_0|^2=(L-1)^2+L|z-s_0|^2$. The triple phase differs from one by at most the sum of its three sign errors. Square this, use Cauchy–Schwarz and count each unordered pair twice in the Frobenius norm. The identity $|e^{i\theta}-1|^2=2(1-\cos\theta)$ gives the bound. Thus a failed tolerance can also exclude a proposed accuracy.

**Twisted cycle.** Take a cycle of $n\ge4$ edges and put total phase $\phi$ on one incidence endpoint, as in R351. Write $\theta=|\phi|/n$ for $|\phi|\le\pi$. All local errors vanish. Spreading the phase uniformly around the cycle gives a circulant Gram with eigenvalues $2-2\cos((\phi+2\pi k)/n)$. Therefore

$$
\rho_{\rm true}=4\sin^2(\theta/2),\qquad
d_{\max}=\sqrt{\rho_{\rm true}},\qquad
d_F=\sqrt{2n\rho_{\rm true}}.
$$

Any row gauge leaves principal phase deviations summing to $\phi$ modulo $2\pi$ up to orientation, so at least one has absolute value at least $\theta$. For the Frobenius identity the squared error is twice the quadratic form of the twisted Gram on a vector of unit-modulus entries, one per row phase. It is at least $2n\rho_{\rm true}$. The uniform gauge attains both bounds.

**Correct rank, wrong magnitudes.** On the same cycle multiply every off-diagonal entry by $\sec\theta$. The spectrum becomes $2-2\sec\theta\cos((\phi+2\pi k)/n)$, still positive semidefinite with cutoff zero. For $|\phi|<\pi$ the rank is exactly $n-1$. Now $p=\sec\theta-1$ is the sole pair error. The same angle argument gives $d_{\max}=\tan\theta=\sqrt{2p+p^2}$. Thus a correct rank alone cannot improve the square-root exponent for magnitude errors.

**Correct magnitudes, imperfect star.** Orient a three-arm star outwards and change one off-diagonal pair from one to $e^{\pm i\phi}$. For sufficiently small $\phi$ the Gram stays positive definite since the original least eigenvalue is one. The sole star defect is $1-\cos\phi$. Distributing the phase over the three contacts gives the optimum $d_{\max}=2\sin(|\phi|/6)$ by the same angle argument. This is of square-root order in the star defect as well.

## 5. Replay and limits

Run **python -B near.py** with NumPy. The [output](near.txt) compares the bounds with the exact cycle formulas from 4 to 128 vertices. On a four-cycle with a leaf, one star contact has phase error $10^{-6}$ radians and a common contact rescaling restores the cutoff to zero. The constructed gauge has Frobenius error about $1.41\times10^{-6}$. The refined bound is about $1.30\times10^{-4}$, compared with $1.31\times10^{-2}$ using eigenvalue perturbation alone. The replay also tests 384 seeded complex Grams. It uses full simulated matrices to check the gauges and intermediate inequalities. For numerical cancellation near unit cosine it cross-checks squared residuals and evaluates the residual norm from the complex fit. These are floating-point examples. The proof above supplies the bounds.

The input is a true normalized Gram or certified simultaneous bounds on its invariants for the chosen graph. With interval data take upper bounds on the budgets, a lower bound on nonzero contact magnitudes and a valid spectral bound. A missing proposed contact invalidates the phase fit. An arbitrary noisy table need not describe any positive semidefinite Gram. Obtaining reliable high-order traces, translating them into an eigenvalue interval, checking the control model and selecting among competing graphs remain separate tasks. Small row weights, small graph gaps and nearly repeated eigenvalues can make these tasks or the stated bounds poorly conditioned. This test certifies proximity of a representation at a specified resolution. It cannot certify exact rank from finite precision or establish a unique physical mechanism.
