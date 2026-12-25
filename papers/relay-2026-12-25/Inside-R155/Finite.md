# Nineteen settings to check a continuum of energies

[Main theorem](README.md) · [Interactive tests](index.html) · [Lean identities](Triples.lean) · [Exact arithmetic](check.py) · [Results](check.txt)

**A finite observer can replace unbounded momentum by a completeness requirement.** This statement is about exact finite affine Hermitian generators on a continuum. It requires every signed band with its multiplicity. It does not need eigenvectors, consistent band labels between settings, or a measured decay rate.

## 1. Which readings?

Choose any basis $e_i$. For each system take spectra at

* $0$,
* $e_i,-e_i,2e_i,-2e_i$ for every axis,
* $e_i+e_j,e_i-e_j$ for $`i<j`$.

This is $1+4d+d(d-1)$ settings, hence 19 in three dimensions. Basis scales need only be internally consistent across systems. From each spectrum compute the mean $u$, second central moment $v$ and **variance of squared deviations** $w$,

$$
u=\tau H,\qquad K=H-uI,\qquad v=\tau K^2,\qquad
w=\tau K^4-v^2,\qquad \tau=\mathrm{tr}/N .
$$

The following comparisons define C of the [main theorem](README.md).

1. In each system, the mean of each opposite pair of $w$ readings on an axis equals $w(0)$, separately at scales 1 and 2. For each $`i<j`$ the mean of $w(e_i+e_j)$ and $w(e_i-e_j)$ also equals $w(0)$. The value at zero may vary by system.
2. The following numbers agree across systems. Here $a=e_i,b=e_j$.

$$
\ell(a)=u(a)-u(0),\qquad
G(a,a)=\frac{v(a)+v(-a)}{2}-v(0),
$$

$$
G(a,b)=\frac{v(a+b)-v(a-b)-v(b)+v(-b)}4 .
$$

A determinant or eigenvalue check of positivity of the recovered form is useful when the nonscalar-direction premise is in doubt. The comparisons take place within the fixed sign split of the main theorem.

## 2. Why these readings suffice

Use the real inner product $\langle X,Y\rangle=\tau(XY)$ on Hermitian matrices. This is an auxiliary trace calculation, with no assumed metric on momenta. Write $`[X]_0=X-\tau(X)I`$ and $`T(p)=[K(p)^2]_0`$. Thus $`w(p)=\|T(p)\|^2`$. On one axis,

```math
T(te_i)=R+tL_i+t^2Q_{ii},
\quad R=[K(0)^2]_0,\quad
L_i=[\{K(0),C_i\}]_0,\quad Q_{ii}=[C_i^2]_0
```

where here $`C_i=[A(e_i)]_0`$ indexes a direction in a single system. The even difference is

```math
E_i(t)=\frac{w(te_i)+w(-te_i)}2-w(0)
=t^2(\|L_i\|^2+2\langle R,Q_{ii}\rangle)+t^4\|Q_{ii}\|^2.
```

So $`E_i(2)-4E_i(1)=12\|Q_{ii}\|^2`$. Zero at both scales forces $Q_{ii}=0$ and then $L_i=0$. At the two mixed settings only $T(e_i\pm e_j)=R\pm Q_{ij}$ remains, with $`Q_{ij}=[\{C_i,C_j\}]_0`$. Their mean squared norm is $`\|R\|^2+\|Q_{ij}\|^2`$. Hence every mixed coefficient vanishes too.

[Triples.certify](Triples.lean) proves the constancy for an arbitrary finite sum of coordinates, in a real inner product space. We have $C(p)^2=G(p,p)I$ and $`\{K(0),C(p)\}`$ scalar. Expanding the trace gives the formulas in step 2 of the test. Subtract the momentum offset as in section 4 of the main theorem to obtain B. Tracelessness balances the two slopes. In at least one orientation the top slope is positive and the reverse has a negative bottom slope, so the sign split requires $N=2k$. Conversely B makes $`T(p)=[M^2]_0`$ constant, and directly gives both comparisons. This completes the equivalence.

The momentum offset can also be recovered. Solve $G(e_i,z)=(v(e_i)-v(-e_i))/4$. The spectrum of $K(0)^2-G(z,z)I$ gives the mass squares with multiplicity. The zero-point mean gives $\mu$.

## 3. What survives measurement error?

Let $\delta$ bound the absolute values of the true axis differences $E_i(1),E_i(2)$ and of the true mixed mean differences from the origin. For example take the maximum observed difference plus twice a uniform absolute error bound on each $w$. Let $b$ bound $`\|R\|=\sqrt{w(0)}`$. Then

```math
\|Q_{ii}\|\le q=\sqrt{5\delta/12},\qquad
\|L_i\|\le l=\sqrt{\delta+2bq}.
```

At the mixed settings write $T=R+S\pm(L_j+Q_{ij})$ where $S=Q_{ii}+Q_{jj}+L_i$. Since $`\|R+S\|^2\ge\|R\|^2-2b(2q+l)`$, one gets

```math
\|Q_{ij}\|\le m'=l+\sqrt{\delta+2b(2q+l)} .
```

For $p=\sum x_i e_i$ this bounds the normalized Hilbert–Schmidt norm from the inner product above,

```math
\|T(p)-R\|\le l\sum_i|x_i|+q\sum_i x_i^2 +m'\sum_{i<j}|x_i x_j| .
```

The operator norm is at most $\sqrt N$ times this bound. Thus it also bounds, with that factor, the ordered eigenvalue errors of $K(p)^2$ relative to $v(p)I+R$. The drift, second moments, momentum calibration and cross-system differences need their own uncertainty intervals. Noise is amplified by the fourth moments and by extrapolation. This is a finite-range error budget, not certification of exact equality from finite precision.

## 4. Why keep the nineteenth reading?

Two models each have two pairs of signed energies. The reference squared energies are $4+4s,7+4s$, where $s=x^2+y^2+z^2$ in the chosen coordinates. The alternative has

$$
4+4s+3xy,\qquad 7+4s-3xy.
$$

Both forms are positive definite. Each branch can be realized by a separate Clifford block with a linear change of coordinates and masses $2,\sqrt7$. Keep the same multiplicities.

On every sampled point with $xy=0$ they agree. At $(1,1,0)$ the two entries simply trade places, preserving **the entire spectrum**. At $(1,-1,0)$ the readings are $`\{12,15\}`$ and $`\{9,18\}`$. This proves the need for that reading in this design. It gives no global optimality claim for the number 19. Similarly in one dimension the pairs $4+4t^2,7+4t^2$ and $4+7t^2,7+t^2$ agree as multisets at $0,\pm1$ and disagree at $2$.

## 5. No fixed ceiling on a surplus search

For a single system in three dimensions take Pauli matrices $X,Y,Z$, $\sigma=(X,Y,Z)$ and

$$
H(p)=(p\cdot\sigma)\otimes Z+I\otimes X+\Delta I\otimes Z.
$$

The products of pairs of the three slope matrices generate the full first matrix factor. A commuting matrix must therefore have form $I\otimes T$. It must commute with $Z$ and then $X$ on the second factor, hence is scalar. There is no common invariant label splitting these modes.

At $r=|p|$ the signed energies are $\pm\sqrt{1+(r\pm\Delta)^2}$. For $\Delta>0$ the self-comparison gives

$$
D(r)=\sqrt{1+(3r+\Delta)^2}-\sqrt{1+(r+\Delta)^2}-2\sqrt{1+(r-\Delta)^2}.
$$

With zero shift the deficit is strictly negative for every finite $r$. On any compact interval it stays negative under sufficiently small shifts by continuity. Yet $D(r)\to2\Delta$ for every positive shift. At $\Delta=0.1$ a zero lies near $6.66813$ in these units. The moment test sees $w(r)=4r^2\Delta^2$ already at $r=1$ if resolution permits.

[Recompute the examples](check.py) · [Output](check.txt) · [Try the comparison](index.html)
