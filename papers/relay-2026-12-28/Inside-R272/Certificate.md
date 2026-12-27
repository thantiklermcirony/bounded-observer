# When is the inferred size supported by the counts?

**R272 · Finite-sample bounds · Mathematical proof on paper**

[Guide](README.md) · [Joint fit](Joint.md) · [Simulation](cert.py) · [Results](cert.txt)

The estimator can return a convincing wrong size. Here is a separate check for the same experimental design. It can certify a lower bound without supplying the true number of sites. There is also an upper bound, with two additional restrictions on **all admissible candidates**.

## 1 · Error radius for the measured matrix

For each orientation and each positive lag through $L-1$, use $M$ independent survivors in each of two separate bases. Assume independence across all batches and the same conditional law within each batch. The two Bernoulli probabilities are $p$ for the plus outcome and $z>0$ for the blank outcome. Thus $C=(p-1/2)/z$. Hats denote the corresponding conditional frequencies and plug-in estimates. Let

$$
\epsilon=\sqrt{\frac{\log(16(L-1)/\alpha)}{2M}},\qquad
z_0=\widehat z-\epsilon,\qquad R=\epsilon(1+|\widehat C|)/z_0 .
$$

If any $z_0\le0$, return no information. Otherwise, except with probability at most $\alpha/2$, all $4(L-1)$ probabilities are within $\epsilon$ of their estimates by Hoeffding and a union bound. On this event $|\widehat C-C|\le R$. The exact ratio error splits as

$$
\widehat C-C=\frac{\Delta p-C\Delta z}{z}
-\frac{\Delta z}{z}(\widehat C-C),
$$

where $\Delta$ means observed minus true. The last term is at most $\epsilon R/z_0$ in absolute value. The first is a linear sum of independent centered bounded variables with fixed, unknown coefficients.

Average the two orientations at each lag and set the lag-zero error to zero. Form the Hankel matrix $H_{ij}=g_{i+j}$ with $s=\lfloor L/2\rfloor$ columns and $L-s+1$ rows starting at index zero. Its perturbation norm is at most the largest modulus of an unnormalized length-$`L`$ Fourier coefficient of the error sequence. Indeed this matrix is a submatrix of the matrix with entries indexed by $(i+j)\bmod L$, which becomes circulant under column reversal modulo $L$. Its singular values are the corresponding Fourier moduli.

Sum over both orientations and all nonzero lags. Define

$$
Q_0=\sum\frac{1+C^2}{4z^2},\qquad
\widehat Q=\sum\frac{1+(|\widehat C|+R)^2}{4 z_0^2}.
$$

For the linear part, the sum of squared ranges of the individual terms in the real or imaginary part of a Fourier coefficient is at most $Q_0/M$. The factor four comes from averaging the orientations. Hoeffding applied at threshold $\sqrt{Q_0\log(8L/\alpha)/(2M)}$ to each of the $2L$ real quantities gives simultaneous coverage except with probability $\alpha/2$. This step uses the fixed true coefficients. Only on intersecting the two coverage events do we substitute the observed upper bound $\widehat Q\ge Q_0$. Including the remainder by the triangle inequality proves

```math
\|\widehat H-H\|_{\mathrm{op}}\le
\eta=\sqrt{\frac{\widehat Q\log(8L/\alpha)}{M}}+\frac12\sum\frac{\epsilon R}{z_0}
```

with probability at least $1-\alpha$, treating abstention as an unbounded interval. Shared drift and systematic model error are outside this guarantee.

## 2 · How many sites are necessary?

By the singular value perturbation inequality, every measured singular value strictly exceeding $\eta$ requires a nonzero true singular value. Since the mode factorization has rank at most the number of sites, the count of such values is a lower confidence bound. It needs the stated model and sampling assumptions but no supplied minimum mode weight or separation.

**Why an upper bound costs more.** Add an extra last site and take its connecting link toward zero. The physical path stays connected at every positive link. The endpoint observations for any fixed finite scan can approach those of the smaller chain arbitrarily closely. Thus allowing arbitrarily weak extra sites precludes a uniformly informative exact count. The impossibility already occurs on fully mixed input with no filter.

## 3 · A sufficient upper certificate

Additionally require a minimum pairwise **circular** separation $\gamma$ in radians of sampled frequencies and a minimum endpoint spectral weight $w$ for every candidate. A physical bandwidth bound still excludes time aliasing. Set

$$
m=\lfloor (s+1)/2\rfloor,\qquad
F=w\left(m-\frac{\pi^4}{3m\gamma^2}\right).
$$

For either Vandermonde factor of the Hankel matrix use its first $2m-1$ rows weighted by the square roots of the triangular weights $1-|j|/m$ for centered indices $-(m-1)\le j\le m-1$. This reduces the Gram matrix in positive-semidefinite order. The weighted diagonal is $m$. The modulus of each off-diagonal entry at angular distance $x$ equals

```math
\frac{\sin^2(mx/2)}{m\sin^2(x/2)}\le\frac{\pi^2}{m x^2},\qquad 0<x\le\pi.
```

The identity is the squared geometric sum divided by $m$. On either side of one frequency, the $k$-th other frequency within a half-circle is at least $k\gamma$ away. Summing both sides and using $\sum_{k\ge1} k^{-2}=\pi^2/6$ gives the stated subtraction by the row-sum eigenvalue bound. Thus if $F>0$, both Vandermonde factors have full column rank. Each has least singular value at least $\sqrt{F/w}$. The [real coefficient identity](Joint.md) implies every complex coefficient has modulus at least $w$. The smallest nonzero singular value of their product with the coefficient diagonal is therefore at least $F$, by restricting the transposed factor to its kernel complement.

When $F>\eta$, the count of observed singular values at least $F-\eta$ is an upper confidence bound on the number of sites. Both bounds hold on the same event. A nonpositive floor gives no certificate. The calculation uses no link fits. A claim of exact size based on these two extra spectral limits requires independent grounds for imposing them.

## 4 · Results and their limits

Use $\alpha=0.05$ for each fixed scan. At $L=80$, $M=10,000$, spacing 1.62 and tilt 0.61, all 100 synthetic trials produced lower bound 18. The upper certificate was unavailable. At $L=240$, $M=100,000$, the first trial gave $\eta=0.31432$. If all candidates have $\gamma\ge0.20$ and $w\ge0.02$, the floor is 0.92942. All 100 trials then returned the interval $[18,18]$. This longer protocol uses 95,600,000 retained outcomes per scan. The chosen restrictions were checked against this simulated example, which has minimum spacing 0.25285 and minimum weight 0.03284. They are not inferred from those outcomes and are not facts about other systems.

On 200 additional paths with links drawn as lengths between 1 and 1.3 and no imposed spectral minima, the lower bound equalled the true size 151 times at $L=240$, and never exceeded it in that set. An inconclusive lower bound is valid. The coverage claim is per preselected scan, not simultaneous across the explored schedules. No confidence bound for every individual length has been proved here.
