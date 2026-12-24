# Can a higher power of the spatial gradient save the clock wave?

[Overview](../README.md) · [Leading spatial stiffness](../Dilution/README.md) · [Tilt calculation](../Neighbour/README.md) · [Pure advection](../Advection/README.md) · [Replay](check.py) · [Results](results.txt)

**If every spatial Taylor coefficient goes to zero with the density, real wave speeds near alignment force every coefficient to vanish.** For a clock action analytic in the squared spatial gradient this leaves pure advection locally. Requiring only the value of the cost to vanish is weaker, as the example below shows.

## Two scales of the tilt

Use the smooth pressureless fluid class of [Neighbour](../Neighbour/README.md), with $W=n(yf'-f)>0$, $K=nf''>0$, $P$ the unscaled spatial phase gradient squared and the coefficient of $P$ identically zero. Suppose the lower powers vanish throughout an open set and write

$$
L=n f(y)-F(n,y,P),\qquad F=A(n,y)P^j+O(P^{j+1}),\qquad j\ge2 .
$$

The Taylor remainder is smooth after factoring out $P^{j+1}$. Freeze the coefficients at a fixed $n,y$ and tilt the spatial gradient to $p e$, with $e$ the propagation direction and $p\to0^+$. Use the longitudinal principal form $\mathcal Q$ in amplitudes $(u,\pi)$ from Neighbour §2. The free part contributes $c^2[Wu^2+K(pu-\pi)^2]$. At zero speed the spatial cost contributes exactly

$$
-n^2 F_{nn}u^2-4np F_{nP}u\pi-2(F_P+2P F_{PP})\pi^2 .
$$

Put $C=2j(2j-1)A$. For $c=p^{j-1}\lambda$ the scaled matrix $p^{2-2j}\mathcal Q$ tends to $\mathrm{diag}(W\lambda^2,K\lambda^2-C)$. If $A<0$, the nonzero pair is nonreal.

For $c=p^j\lambda$ the next limit is

```math
\begin{pmatrix}
p^{-2j}\mathcal Q_{uu}& p^{1-2j}\mathcal Q_{u\pi}\\
p^{1-2j}\mathcal Q_{u\pi}&p^{2-2j}\mathcal Q_{\pi\pi}
\end{pmatrix}
\longrightarrow
\begin{pmatrix}W\lambda^2-n^2 A_{nn}&-2jn A_n\\-2jn A_n&-C\end{pmatrix}.
```

Indeed $n'=nu$, $y'=c(pu-\pi)$ and $P'=2p(\pi+ycu)$ under the wave variation. In the slow limit the speed-dependent terms of the cost contribute at most $O(p^{3j-1}),O(p^{3j-2}),O(p^{3j-1})$ respectively to the $uu,u\pi,\pi\pi$ entries, using the second derivatives in Neighbour. Each is smaller than its retained scale. Both matrix limits are coefficientwise in $\lambda$, so simple nonreal determinant roots persist at small tilt.

For $A>0$ the slow pair satisfies to leading order

$$
\lambda^2=\frac{n^2}{W}\left(A_{nn}-\frac{2j}{2j-1}\frac{A_n^2}{A}\right).
$$

Strict negativity is fatal. Equality alone does not decide the higher-order splitting. At $n=y=1$, $f=y^2/2$, $A=n$, $j=2$, the fast squared coefficient is $12$ and the slow one is $-8/3$. The growth rate per unit wave number scales as $p^2\sqrt{8/3}$, easy to miss in a test confined to exact alignment.

## The density obstruction

Assume real frozen speeds for all sufficiently small tilts at every point of $(0,n_{\max})\times Y$, where $Y$ is an open rate interval. The tilt radius may depend on $n,y$. Fix $y$. The fast limit forces $A\ge0$. On every component where $A>0$, the slow limit requires

$$
\boxed{\displaystyle \partial_n^2\left(A^{-1/(2j-1)}\right)\le0.}
$$

A differentiable concave function is bounded above by any interior tangent line. It cannot diverge to positive infinity at a finite endpoint. If the lower endpoint of a positive component is interior, continuity forces $A\to0$ there, a contradiction. If it is zero, **assume $A\to0$ as $n\to0^+$** and the same contradiction follows.

Apply this argument successively from $j=2$ upward, assuming the dilution limit for each Taylor coefficient. At each step the previous coefficients vanish on the open set, so their rate and density derivatives vanish as well. All spatial Taylor coefficients are zero. Analyticity in $P$ at each positive density gives $F=0$ near alignment. Smoothness alone leaves open terms flat at $P=0$, such as $e^{-1/P}$ extended by zero. This calculation gives no stability verdict for such terms.

## Why the dilution hypothesis matters

In dimensionless units take, for $n>0$,

$$
F=\frac{n P^j}{(1+n)(n+P)} .
$$

Then $0\le F\le n P^{j-1}$, even uniformly on bounded nonnegative $P$ intervals. Yet $A=1/(1+n)$ approaches one. Its slow bracket is $(2-2j/(2j-1))/(1+n)^3>0$. The action is analytic at $P=0$ for each $n>0$, with shrinking radius.

This example really has **real subluminal frozen speeds** for sufficiently small tilt at each fixed admissible $n,y$. For an arbitrary wave direction let $t$ be its cosine with the tilt and $u$ the longitudinal label amplitude. At $c=0$ transverse amplitudes drop out. In the negative spatial form $-\mathcal Q(0)$ the scaled leading matrix from the slow limit becomes

```math
\begin{pmatrix}
n^2 A_{nn}&2jn A_n t\\
2jn A_n t&2j A[1+2(j-1)t^2]
\end{pmatrix}.
```

Its Schur complement is smallest at $|t|=1$ and is strictly positive there. Thus $\mathcal Q(0)\le0$ uniformly over directions for small tilt. The kinetic matrix and $\mathcal Q(\pm1)$ remain strictly positive by continuity from pure advection. Contracting with any complex polarization and its conjugate gives a real upward quadratic with nonpositive constant and positive values at both light speeds. Its roots are real and strictly inside the light cone. Repeated zero speeds can persist, so this test gives no strong hyperbolicity guarantee. It supplies no uniform tilt radius down to vacuum.

Run **python -B check.py** with the Python standard library. Exact rational Taylor expansions check both scales at $j=2,3,4,5$, including a rate-dependent cost and the dilution counterexample.
