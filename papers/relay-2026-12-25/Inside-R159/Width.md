# The test that needs no absolute energy

**R159 · Opposite directions, spectral widths and the cost of extra settings**

[Paper](README.md) · [Assumptions](Scale.md) · [Two tags](Dual.md) · [Calculation](width.py) · [Numbers](width.txt)

An internal clock that compares levels can lose the energy origin independently at every setting. That makes the individual surpluses in the other papers inaccessible. We can get most of the inference back, and even improve its resolution.

## 1. Only two gaps per setting

Use the central spectrum, hypotheses, directions and comparison graph of [Dual.md](Dual.md). Use fixed energy and momentum units throughout. Write

$$
W(p)=\lambda_N(p)-\lambda_1(p),\qquad
g(p)=\lambda_{k+1}(p)-\lambda_k(p),\qquad
\bar f(p)=f(p)+f(-p).
$$

The paired sum in both orientations is exactly

$$
E_{ij}(p)=F_{ij}(p)+F_{ij}(-p)
=\bar W_i(3p)-\bar W_i(p)-2\bar g_j(p).
$$

Every input is a gap measured at **one** setting. Arbitrary scalar changes in the separate Hamiltonians disappear. We still need comparable units for the gaps. Arbitrary rate changes would spoil this test.

At common scale $r\to\infty$, set $h=a+\Gamma^{-1}$ and require $rh\to0$ at every vertex. Assume $\limsup E_{ij}(rn)/r\le0$ on every edge for each basis vector and pair sum. Let $w_i$ denote the spread of the limiting slope $A_i(n)$ and $\delta_{j,l}$ the gap after index $l$ of $A_j(n)$. By the estimate of [Scale.md](Scale.md) divided by $r$,

$$
2w_i\le \delta_{j,k_j}+\delta_{j,N_j-k_j}\le 2w_j .
$$

Strong connectivity makes the widths equal. Each gap on the right must exhaust the full positive width. Two distinct gaps cannot do so. Thus $N=2k$ at each vertex with two slopes of equal multiplicity. After subtracting **each system's own trace drift**, polarization gives the common positive form $G$ exactly as before.

If $r^3h^2\to0$ and each axis also has cycle sums of $E$ with nonpositive limsup in absolute energy units (meaning $\limsup\sum E\le0$), the [paired bound](Dual.md) applies. Indeed the cycle sum is the sum of the nonnegative defects $d$ for *both* orientations plus $o(1)$, so they all vanish. This gives the shifted mass law in Section 2. A common drift is lost. For instance adding $\sin(ap)c_i I/a$ along an axis with different fixed $c_i$ leaves the entire gap table unchanged. The limiting drifts can differ even for small additions preserving the sampled sign split with a strict slope margin.

## 2. A stronger use of the same gaps

Consider a second inference, **replacing** the absolute cycle comparison. Keep the leading comparison in Section 1. At both orientations of every basis vector measure

$$
W(p)-g(p)=(\lambda_N-\lambda_{k+1})(p)+(\lambda_k-\lambda_1)(p).
$$

This is the total width inside the two groups. Require this nonnegative number to tend to zero in absolute energy at each of $m$ radii $p=t_jrn$, with distinct fixed $t_j>0$. One can use $1,3$ for two radii. There are no additional settings in that case if Section 1 already read both gaps everywhere.

**Width theorem.** For fixed $m\ge1$, if $r^{2m}h^{2m-1}\to0$, then, in every such limit,

```math
B_i+A_i(p)=(\mu_i+\ell_i(p))I+C_i(p+z_i)+M_i,\qquad
C_i(p)^2=G(p,p)I,\qquad \{C_i(p),M_i\}=0.
```

The drift $\ell_i$ may vary across systems. In particular the two-radius condition is $r^4h^3\to0$. This asks more of the data than a sign inequality. Both cubic examples that defeated the paired surplus in [Dual.md](Dual.md) have nonvanishing internal widths, so they fail the width test. A good limiting pencil can also be accompanied by poorly converging finite widths. The implication goes one way.

### Proof by following a whole group of levels

Fix one vertex and an axis $n$. For a complex number $q$, write $H(q)=H_a(qn)$. Extend $B_a$ by zero outside the rest subspace and set $T(q)=H(q)-B_a$. The subtraction is used only to construct the proof. No observer must perform it. For $q\ne0$ consider $T(q)/q$ and a fixed small circle around the upper eigenvalue of the limiting slope, excluding the lower one.

For some fixed $\delta>0$, the projection $\Pi(q)$ onto that cluster is holomorphic with uniformly bounded norm on $|q|\le\delta/h$. At zero it selects the upper $k$ eigenvectors of the **current** slope in the rest subspace. Here is a justification uniform even when the heavy dimension changes.

* The low block of $T(q)/q$ is $A_a(n)+O(a|q|)$. The two off-diagonal blocks are bounded. These estimates follow from the hopping bound using the exponential series with $a|q|\le\delta$. For complex arguments the two blocks need not be adjoints.
* On the contour at spectral parameter $\zeta$, the shifted heavy block is $D_0/q+O(1)$ for the rest heavy matrix $D_0$. Its inverse is holomorphic through zero and $O(|q|/\Gamma)$ by the geometric series, since $|q|/\Gamma\le\delta$.
* Block elimination gives a low Schur matrix $A_a(n)-\zeta I+O(h|q|)$. For small fixed $\delta$ the inverse is uniformly bounded on the circle by separation of the two limiting slopes. The full inverse extends through zero by the block formula. Contour integration of $(\zeta I-T(q)/q)^{-1}$, with and without the factor $\zeta$, gives bounded holomorphic $\Pi(q)$ and $(T(q)/q)\Pi(q)$. The projection has rank $k$ by continuity. In the absence of heavy states use just the low block.

Use the analytic matrix

$$
L(q)=\Pi(q)H(q)\Pi(q)
-\frac{\mathrm{Tr}(\Pi(q)H(q)\Pi(q))}{k}\Pi(q).
$$

Since $\Pi$ commutes with $T$, the bounds above give $`\|L(q)\|\le C(1+|q|)`$, using the fixed rank for the trace. At zero this is exactly the traceless compression of $B_a$ to the upper slope group.

At a real sample $q=\pm t_j r$, the projection is orthogonal. The selected group of $T(q)$ sits at distance at least $c|q|$ from the remaining levels for some $c>0$ independent of the sample, since $h|q|\to0$. For positive $q$ this is the upper central group, for negative $q$ the lower. Adding $B_a$ of bounded norm changes the ordered eigenvalues of the group from those of the compression $\Pi H\Pi$ on its range by $O(1/|q|)$. Indeed, eliminate the complementary block in the shifted matrix as in Section 1 of [Scale.md](Scale.md). Throughout the group interval the inverse is $O(1/|q|)$, and the off-diagonal norm is at most $B_0$. Counting eigenvalues by inertia handles levels on either side. Thus

```math
\|L(q)\|\le W(qn)-g(qn)+O(1/|q|).
```

No eigenvector matching or phase-sensitive comparison across settings is required.

### Extrapolation without noise growing with the number of levels

Put $L_e(q)=(L(q)+L(-q))/2$. It is even. In the squared variable use the interpolation weights at zero

$$
w_j=\prod_{\ell\ne j}\frac{t_\ell^2}{t_\ell^2-t_j^2}.
$$

The weighted sum of $L_e(t_j r)$ reproduces every term through degree $2m-1$ at zero. With $R=\delta/h$ and $`q_{\max}=\max t_j r<R`$, Cauchy's estimate on the circle of radius $R$ gives

```math
\|L(0)\|\le \sum_j |w_j|\left(
\max_j\|L_e(t_j r)\|+
 C(1+R)\frac{(q_{\max}/R)^{2m}}{1-(q_{\max}/R)^2}
\right).
```

The constants can be taken uniform along the sequence. For $1,3$ the weights are $9/8,-1/8$. For fixed nodes the right side vanishes by the stated hypotheses. Repeat on the other slope cluster. Convergence of slope projections gives scalar compression of the limiting $B$ on each group. The final anticommutator argument of [Scale.md](Scale.md) proves the result.

### A growing menu of settings

One can get closer to the inverse spacing with a bounded error multiplier. Take $m=\lceil\log(1/h)\rceil\ge2$ in fixed nondimensional units, with a common upper bound $h$ if systems differ. Choose $t_j^2$ as the $m$ extrema of the degree $m-1$ Chebyshev polynomial mapped to $[1,m^2]$. The sum of absolute weights equals

$$
\cosh\left((m-1)\log\frac{m+1}{m-1}\right)\le\cosh(2)<3.77 .
$$

Indeed the weights alternate signs in increasing node order and the polynomial alternates unit signs on the same nodes. Evaluate the interpolant at zero, whose transformed coordinate is $-(m^2+1)/(m^2-1)$. Use $\log(1+x)\le x$ for the bound.

Set $r=\delta/(2hm)$ so the last radius is $R/2$. The Taylor term is $O(h^{-1}4^{-m})=o(1)$. The sample estimate above required only uniform spectral separation in slope units. That holds on this smaller disk by choosing $\delta$ sufficiently small for both clusters, even though the largest $h|q|$ no longer tends to zero. The **leading** comparisons in Section 1 still use $r$ with $hr\to0$. Thus uniformly vanishing width errors on this growing menu suffice. The apparatus needs access to these settings and a valid scale bound. Neither is free.

## 3. Why finitely many radii still have a limit

Fix $m$ and use one system on one axis, with no heavy states. Take $a\to0$, $r=a^{-(2m-1)/(2m)}$, and ordinary Pauli matrices. With $y=1/2,-1/4,-1/4$ use three blocks

$$
H_y(p)=\frac{\sin(ap)}{a}\sigma_z+\sigma_x+y
\prod_{j=1}^m\left(1-\frac{1-\cos(ap)}{1-\cos(a t_jr)}\right)I.
$$

Each denominator is of order $a^{1/m}$, so every Fourier coefficient is $O(1/a)$ and the range is at most $m$. This satisfies the uniform transport premise for fixed $m$. The low limit is $p\sigma_z+\sigma_x+yI$ with a forbidden intercept spread $3/4$. The signed levels straddle zero at rest and at all required samples for small $a$. At each named radius the product vanishes identically. Every measured internal width is zero. The leading comparison still passes since $ar\to0$. This proves the boundary exponent for the fixed-node width criterion in this class. It does not give a lower bound for all possible tests.

The [replay](width.py) checks polynomial identities, numerical weights and the hiding example. The matrix and asymptotic arguments here are written proofs. Physical questions include access to all central levels, independent calibration of the phases, and comparable clock rates. The result permits a family of motion laws on this information. It does not determine which carriers are present in nature.
