# One calibrated probability can certify the entire trajectory

[Guide](README.md) · [Calculations](normal.py) · [Checks](normal.txt) · [General cutoff](Cutoff.md)

**Paper proof, finite matrices.** Begin with a single exponential filter on $I/d$. Scalar multiples cancel in the normalized state. Remove the scalar part of its Hermitian generator. Write $B=e^{t(H+K)}$ with $H$ traceless Hermitian, $K$ skew Hermitian, $X=BB^\dagger$, $Z=\mathrm{Tr}X$, $\rho=X/Z$ and $Y=\frac12\log X$. Here $K$ denotes the skew generator and all norms below are ordinary Frobenius norms unless specified. A star subscript denotes the prediction for $K=0$. A negative scalar can always be restored to make the physical operation contractive.

## The result

Suppose $H$ is known. Take a rank-$`r`$ projection in its lowest eigenspace of eigenvalue $h$. Measure its probability $p$ at a single $T>0$. Put $`p_*=r e^{2Th}/Z_*(T)`$. Then $`p\ge p_*`$ and **equality is equivalent to $[K,H]=0$**. In that case the whole normalized state is $`e^{2tH}/Z_*(t)`$ at every time. Rotations within a degenerate subspace remain unseen.

A quantitative version uses $`D(t)=t^2\|H\|^2-\|Y(t)\|^2`$. For every positive $t$,

```math
\|Y-tH\|^2\le3D(t)\le \frac{t^4}{4}\|[K,H]\|^2,\qquad
D(t)\le\frac{r(1-p_*/p)}{2p_*}\max\{t/T,(t/T)^4\}.
```

An upper confidence bound on $p$ can replace it if the reference is exact. A very small $`p_*`$ weakens the calibration.

## Proof

Since $X'=2BHB^\dagger$, the map sending $H$ to $Y'$ at fixed $B$ is

```math
U\longmapsto\int_0^\infty (X+sI)^{-1}BUB^\dagger(X+sI)^{-1}\,ds .
```

This follows by differentiating the scalar resolvent formula for log in functional calculus. The map is positive, unital and trace preserving by integration on eigenvalues and $B^\dagger X^{-1}B=I$. In eigenbases of input and output it sends eigenvalues by doubly stochastic weights. Hence $`\|Y'\|\le\|H\|`$. The averaged map sending $H$ to $Y/t$ has the same properties. Also $\mathrm{Tr}(YY')=\mathrm{Tr}(YH)$ by computing the diagonal of $X'=(H+K)X+X(H-K)$ in an eigenbasis of $X$.

Let $q=Y/t-H$ and $E=D/t$. Differentiation gives $`E'=\|q\|^2`$ with $E(0)=0$ by continuity. Using $Y'-H=q+tq'$ and integration by parts gives

```math
\int_0^t s^2\|q'\|^2ds=\int_0^t\|Y'-H\|^2ds-t\|q(t)\|^2\le E(t).
```

For the inequality substitute $`\int\|Y'\|^2\le t\|H\|^2`$ and evaluate the cross term at $Y(t)$. Integrate the derivative of $`s\|q(s)\|^2`$ and apply Cauchy–Schwarz to get $tE'\le E+2\sqrt{E E}=3E$. Thus $E$ increases weakly and $E/t^3$ decreases weakly. The expansion $Y=tH+t^2[K,H]/2+O(t^3)$ gives $`E/t^3\to\|[K,H]\|^2/12`$ via $E'$. This proves the first bounds, with sharp small-time constants for noncommuting pairs, and propagates the deficit at one time to every other time.

The eigenvalues of $Y(T)$ are at least $Th$ by the averaged map. Apply convexity of $e^{2x}-2e^{2Th}x^2$ on that range to the same doubly stochastic weights. Then $`Z_*-Z\ge2e^{2Th}D(T)`$. Also $p\ge r e^{2Th}/Z$ from the eigenvalue lower bound. Combining gives $`D(T)\le r(1-p_*/p)/(2p_*)`$. Equality $`p=p_*`$ forces $D(T)=0$, hence the commutator vanishes by the expansion and monotonicity. Commutation gives the converse directly.

To bound trace distance $`v=\frac12\|\rho-\rho_*\|_{\mathrm{tr}}`$, the sum of the two relative entropies is $`2\mathrm{Tr}[(\rho-\rho_*)(Y-tH)]`$, at most $2v$ times the spectral width of $Y-tH$. [Data processing](https://arxiv.org/abs/1512.06117) on the positive part of the state difference bounds the sum below by the binary expression $v\log[(x+v)(1-x)/(x(1-x-v))]$. Its minimum over $x$ is $`4v\,\mathrm{atanh}(v)`$ at $x=(1-v)/2$. Width is at most $\sqrt2$ times the Frobenius norm. Thus $`v\le\tanh(\|Y-tH\|/\sqrt2)`$.

## How could the observer know the correct projection?

Because $\rho'(0)=2H/d$, state tomography supplies $H$. There is a special alternative for one candidate projection $P$ of rank $`0<r<d`$. Let $`a=d\,p_P'(0)/2=\mathrm{Tr}(PH)`$. Then

```math
\frac{d^2}{8}\left.\frac{d^2}{dt^2}\mathrm{Tr}(\rho^2)\right|_0=\mathrm{Tr}(H^2)\ge\frac{d a^2}{r(d-r)}.
```

The equality on the left follows from trace normalization and $\rho'(0)$. Equality in Cauchy–Schwarz against $P-(r/d)I$ on the right fixes $H=(a/r)P-(a/(d-r))(I-P)$. If $a<0$, $P$ is the required lowest eigenspace. For two unequal label ranks its probability follows from the clock since the difference of the two scores is nonzero. Equal ranks give a constant score. This shortcut needs purity curvature as a separate measurement.

The [script](normal.py) also tests a local diagnostic. The normal prediction for the third derivative of $\mathrm{Tr}(H\rho)$ minus the actual one is $`2\|[K,H]\|^2/d`$. Expand $X$ by repeatedly applying $`U\mapsto\{H,U\}+[K,U]`$ to $I$. Terms linear in $K$ vanish under the final trace against $H$ by cyclicity. The term with two commutators is $`2\mathrm{Tr}(H[K,[K,H]])=-2\|[K,H]\|^2`$. Normalization terms through this order cancel because the lower derivatives of the denominator agree and $\mathrm{Tr}H=0$. This diagnostic can be weak for fast rotations.
