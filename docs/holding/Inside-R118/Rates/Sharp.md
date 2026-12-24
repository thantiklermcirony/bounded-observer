[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R118/Rates/Sharp.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# The sharp coefficient at large clock width

[Setup and energy identity](README.md) · [Exact second coefficient and optimal shape](Two.md) · [Many signals](Copies.md) · [Calculated examples](../../../../papers/records-2026-12-25/Inside-R118/Rates/check.py) · [Output](../../../../papers/records-2026-12-25/Inside-R118/Rates/check.txt)

Use the finite signal pair, initially independent pure apparatus and exact second return of the main argument. Fix the signal, its first surviving moment $a$ of order $k\ge1$ and the label overlap $0\le\lambda<1$. The infimum is over finite resources of occupied energy width at most $W$. The number and spacing of their energies need not stay fixed. The lower bound allows every operation with the stated dilation. The upper bound is realized as a limit of finite controlled unitaries.

## 1. A one-dimensional constant

For real smooth functions defined on a neighborhood of the unit interval put
$$
 C_k=\sup_f\ \min_{0\le x\le1}\big[2 f^{(k)}(x)-f(x)^2\big].
$$
It is positive, using a small positive multiple of $x^k$, and finite. In fact

```math
 \boxed{C_k=\inf_\rho\int_0^1\frac{(\rho^{(k)})^2}{\rho}\,dx.}
 \tag{2}
```

Here it suffices to use smooth probability densities positive on the open interval, equal near the endpoints to a positive multiple of $x^b(1-x)^b$ with integer $b\ge 2k+2$. Values at the two endpoints need not enter the integrand.

To show this, for a probability measure $\mu$ on the interval let $J(\mu)=\sup_f\int(2 f^{(k)}-f^2)d\mu$. For the displayed densities, integration by parts $k$ times eliminates all boundary terms. Completing the square shows $J$ equals the integral in (2). The maximizing score $(-1)^k\rho^{(k)}/\rho$ can be approximated in squared norm with weight $\rho$ by smooth cutoffs inside the interval. Its squared norm is finite by the endpoint powers. Thus $C_k\le J(\rho)$ and any such density gives a finite upper bound.

There exists a probability measure $\mu$ with $J(\mu)\le C_k$. For any finite list of tests consider the vectors of their integrals against all probability measures. They form the compact convex hull of the vectors of point evaluations of $2 f_i^{(k)}-f_i^2$. If the hull missed the region with every coordinate at most $C_k$, strict separation from this closed lower orthant would give nonnegative weights summing to one with weighted value strictly greater than $C_k$ at every point. The weighted average of the functions has test value at least that average by concavity. This contradicts the definition of $C_k$. Hence every finite list can be handled at once. Weak compactness of probabilities on the interval and closedness of each test constraint give a common measure.

Compress it to $[\delta,1-\delta]$ by an affine transformation. This increases $J$ by at most the factor $(1-2\delta)^{-2k}$, by changing variable in the test and multiplying its amplitude by $(1-2\delta)^k$. Smooth by averaging translations against a smooth probability kernel supported within $[-\delta/2,\delta/2]$. The same bound holds because each translated test may be pulled back to the original interval. Mix a small positive amount of the endpoint polynomial density into this smooth density. Convexity of $J$ bounds the extra cost by the mixing weight times the finite cost of that polynomial. Let both parameters tend to zero to obtain (2).

For $k=1$ use $f=2c\tan(c(x-1/2))$ with $`0<c<\pi`$. Then $2f'-f^2=4c^2$. The density $2\sin^2(\pi x)$, though outside the chosen endpoint subclass, also admits integration by parts and gives $J=4\pi^2$. Thus **$C_1=4\pi^2$**. The higher constants are specified variationally. No closed form is assumed for them.

## 2. Lower bound for arbitrary spectra

Consider a sequence $W\to\infty$ approaching the lower limit of $W^{2k}\epsilon(W)$, using devices within $o(W^{-2k})$ of each infimum. There is nothing to prove if that lower limit is infinite. Otherwise write $\epsilon$ for the actual error on this sequence, so $\epsilon\to0$.

Fix a smooth test $f$ with $m=\min(2 f^{(k)}-f^2)>0$. Thus $g=f^{(k)}>0$ on the interval. Apply [identity (1)](README.md) to $f(n/W)$. Taylor expansion with bounded remainders and cancellation through degree $k-1$ show

```math
 \sum_i c_i f((u+e_i)/W)=W^{-k} a\,g(u/W)+O_f(W^{-k-1})
```

uniformly for $u$ in the clock support. Put $U=\sum r_u f(u/W)^2$. Then $\sum w_n f(n/W)^2=U+O_f(W^{-1})$.

The energy weights $d$ of the projected near waste may differ from the initial clock. They obey
$$
              \sum_u (d_u-r_u)g(u/W)=O_f(\sqrt\epsilon+W^{-1}).
$$
Indeed convolving either with $P$ changes the average by $O_f(W^{-1})$ since its shifts are bounded by $D$. The convolved difference is bounded by the second part of (1). The projected waste energies lie in $[-D,W+D]$ by energy support, so the smooth test and positivity apply for sufficiently large $W$. Using $`2\mathrm{Re}\,h_u\le r_u+d_u`$, we get

```math
 \mathrm{Re}\,\sum_u(r_u-\lambda h_u)g(u/W)
 \ge (1-\lambda)(m+U)/2-o(1).
```

Combining and taking a subsequence along which $U\to U_0$ gives

```math
 \liminf W^k\sqrt{\epsilon}\,\sqrt{U_0}
 \ge |a|(1-\lambda)(m+U_0)/2 .
```

In particular $U_0>0$. Since $(m+U_0)/2\ge\sqrt{mU_0}$, squaring and taking the supremum of $m$ gives the claimed lower coefficient $(1-\lambda)^2 |a|^2 C_k$. This step permits a changed or spent clock and arbitrary correlations on the imperfect output.

## 3. A finite clock meeting the bound

First take a lattice with a fixed spacing and sample a density $\rho$ as in (2) on the clock energies $u\in[0,W]$, normalizing weights proportional to $\rho(u/W)$. The signal gaps must be multiples of the same spacing. For each total energy $n$ use the sector construction in the [main note](README.md). Before clock normalization write $x=n/W$,
$$
 w(x)=\sum_i p_i\rho(x-e_i/W),\qquad
 z(x)=\sum_i c_i\rho(x-e_i/W),
$$
with $\rho$ extended by zero. Omit terms of zero $w$. On compact interior subintervals $w\to\rho$ and $W^k z\to(-1)^k a\rho^{(k)}$ uniformly. Thus by the expression for $L$,

```math
 2W^{2k}w(x)[1-L(|z|/w)]\ \longrightarrow\
               (1-\lambda)^2 |a|^2\,(\rho^{(k)}(x))^2/\rho(x).
```

Here are details controlling the endpoints in the normalized sums. Within $2D/W$ of either endpoint, including the small overhang beyond 1, the raw weights are $O(W^{-b})$. There are only boundedly many grid points there and the normalization grows proportionally to $W$. Elsewhere near an endpoint put $l=\min(x,1-x)$. We have $`w\ge c\,l^b`$ from the positive weight at zero energy and $|z|\le C W^{-k}l^{b-k}$ by Taylor cancellation. Therefore the displayed left side is bounded by $C' l^{b-2k}$ using $1-L(y)\le (1-\lambda)y^2$. These bounds control the tails uniformly, including grids with arbitrary offset. Riemann sums for numerator and normalization now give the integral. Since $1-A^2\le2(1-A)$, this proves the required upper bound for each such density.

**No common frequency unit is necessary.** The subgroup of the reals generated by the finitely many gaps is a free abelian group of finite rank $r$. Choose an integer basis $b_1,\ldots,b_r$ with $b_1>0$. Each signal energy has a fixed integer coordinate vector in this basis. Form the finite set of energies

```math
 u=b_1 n_1+\cdots+b_r n_r,\qquad
 0\le u\le W,\quad n_i\in\mathbb Z,\quad
 0\le n_j<B\quad(2\le j\le r),
```

where $B=\lceil W^{2k+1}\rceil$. Give these energies weights proportional to the same $\rho(u/W)$. Uniqueness of integer coordinates precludes unintended identifications. For fixed $n_2,\ldots,n_r$ the grid has spacing $b_1$ and an arbitrary offset. At total energies whose transverse coordinates are more than a fixed signal-dependent distance from the box boundary, all predecessor grids are present, so exactly the same $w,z$ calculation applies. The remaining total energies have combined probability $O(B^{-1})$ by counting the initial grid rows within a fixed distance of the boundary, including any that can scatter beyond it. Their scaled contribution tends to zero. This is a construction with possibly very many closely spaced levels. It does not imply a low dimension or finite spectral resolution independent of $W$.

Taking the infimum over densities using (2) proves the matching limit. The sharp coefficient relies on arbitrary calibrated operations inside total energy sectors. A strictly local interaction, fixed clock spacing, fixed dimension or finite precision can prevent its attainment. The variational and convergence arguments here are written proofs. The [Lean file](../../../../papers/records-2026-12-25/Inside-R118/Bridge.lean) addresses algebraic steps only.
