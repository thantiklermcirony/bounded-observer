# What could an exact expansion history tell us?

[Map](../README.md) · [Forward equations](../Transport/README.md) · [Pairing example](../Witness/README.md) · [Lean](History.lean) · [Log](Lean-log.txt) · [Code](check.py) · [Precision test](results.txt)

For a single cohort emitted at rest, the full homogeneous expansion contribution can in principle tell us the complete distribution of **total photon energy per event**. Even this ideal knowledge need not determine the energy sharing. Finite precision imposes a further limit.

## The exact inverse

Take known masses $M>m>0$, a known emission scale factor $`a_*`$ and a known number of identical parents. Use a transparent, free-streaming, homogeneous and isotropic ensemble with one decay per parent. Suppose other contributions to the Friedmann equation and the curvature are independently known, so we can isolate the products' energy per original event at matched scale factor. This is a deliberately generous thought experiment.

Let $S$ be the photon sum at emission, $z=(M-S)^2-m^2$ the squared daughter momentum, $`r=a_*/a`$, $t=r^2$. The [single-event transport equations](../Transport/README.md) give

```math
\mathcal E(r,S)=rS+\sqrt{m^2+r^2 z},\qquad
3\mathcal P=r\,\partial_r\mathcal E .
```

The individual spectrum supplies $\langle S\rangle$ assuming unbiased counts. Subtract $r\langle S\rangle$ to leave

```math
D(t)=\int \sqrt{m^2+t z}\,d\nu(z)
```

for a probability measure $\nu$ on the compact interval $0\le z\le [(M^2-m^2)/(2M)]^2$. Equality of the total distributions gives equal histories immediately. Conversely $D$ is real analytic on an open interval containing the nonnegative real axis, since its radicand stays uniformly positive locally. Exact equality on any open measurement interval extends to zero. For each $k\ge0$,

```math
D^{(k)}(0)=k!\binom{1/2}{k}m^{1-2k}\int z^k\,d\nu(z).
```

Every coefficient is nonzero. Equal moments imply equal integrals of polynomials and by uniform polynomial approximation of every continuous function on the compact interval. Finite Borel measures there are determined by these integrals. Since $S=M-\sqrt{m^2+z}$, the sum distribution is fixed. The pressure is determined by the derivative. This inverse is related to a [generalized Stieltjes transform](https://arxiv.org/abs/math-ph/0405050) after differentiation. The argument above uses only compact support and analyticity.

## Exactly how many expansion samples on a grid?

For $L$ distinct *known* possible totals, let $u_j=z_j/m^2$. Consider the functions $(1+t u_j)^p$ with $p$ a noninteger. A nonzero combination of $L$ such functions has at most $L-1$ distinct zeros for $t\ge0$.

To see this, divide by $(1+t u_1)^p$ and differentiate. Up to a nowhere-zero factor $p/(1+t u_1)^{p+1}$ the result is a combination of the remaining powers $(1+t u_j)^{p-1}$ with coefficients multiplied by $u_j-u_1$. By induction it has at most $L-2$ zeros if any remaining coefficient is nonzero. Rolle's theorem finishes the argument. A lone term never vanishes. This proof applies with $p=1/2$.

Thus any $L$ distinct values determine the weights. Two rows are already known for $L\ge2$. At $t=0$ the daughter energy is $m$, and at $t=1$ it is $M-\langle S\rangle$. Neither requires observing infinite time. On the $n$-level equally spaced grid, $L=2n-1$, so **$2n-3$ interior measurements suffice** given the individual histogram. They are necessary for universal linear recovery there. The [grid calculation](../Grid/README.md) gives combined rank $3n-3$ and the histogram alone has rank $n$ from its diagonal columns. The rank increase is exactly $2n-3$. A pressure measurement could supply a different functional. This count concerns the stated background energy samples.

## Why exact and useful can diverge

The [high precision test](results.txt) uses masses $1,1/4$, levels from 0.24 to 0.36 and equally spaced evaluation times in $t$, including both supplied rows. The full matrix has spectral condition number about $1.47\times10^9$ for four levels and $2.62\times10^{15}$ for six. These are diagnostics of this matrix before enforcing positivity or projecting out the supplied rows. The inversion is highly sensitive in some directions. The numbers are not observational error bars.

A separate bound needs no choice of sample locations. At fixed $r$ put $y=M-S$, $D=\sqrt{m^2(1-r^2)+r^2 y^2}$. We have $ry\le D\le y$. Thus

$$
0\le\partial_S\mathcal E=r-r^2y/D\le r-r^2\le1/4 .
$$

Perturb the [four levels](../Witness/README.md) to $E_i=(6+i)/25+\delta i^2$ for $i=0,1,2,3$ and $0<\delta\le0.001$. The allowed region still contains every pair. Distinct index sums stay separated and the sum of squared indices resolves every tie. A and B retain the same individual counts but now have total differences $(2,-4,2)\delta$ in the displayed order. Their exact energy histories must differ. At every scale factor their difference per event is at most $2\delta/3$, while their supports in pair space are disjoint. No fixed absolute precision distinguishes all such examples.

Lean checks the per-event algebra, derivative and bound. The measure reconstruction and zero-count argument are written proofs. Mixtures of unknown emission times, unknown masses, free backgrounds, anisotropic selection or an unknown number of events change the inverse problem.
