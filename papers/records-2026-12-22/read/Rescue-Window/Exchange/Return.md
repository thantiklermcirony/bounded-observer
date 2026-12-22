[All studies](../../../ORDER.md) · [Original source](../../../collection/Rescue-Window/Exchange/Return.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What can an observer recover from exchanges?

**Bounded Observer · Working paper · 21 December 2026**  
[Reader guide](README.md) · [Exact three-level example](Third.md) · [Particle study](Particles.md) · [Lean](../../../collection/Rescue-Window/Exchange/Exchange.lean) · [Independent calculations](../../../collection/Rescue-Window/Exchange/exchange-results.txt)

**Result.** For two quantum preparations with common support span of dimension at most $n$, exchange statistics through order $n$ determine the optimum performance of **every binary test with any prior and any independent symmetric probability of a wrong detector report**, in the sense of the attainable region of pairs of probabilities. In the worst case order $n-1$ cannot do this. This is a result about simultaneous exchange order, assuming exact ensemble averages. It gives no fixed trial count. A common basis, a calibrated reference state or access to tomography can change the problem.

## 1 · One polynomial from closed returns

The project's [law](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L107) gives finite matrix traces from positivity of relabelled round trips. Here we additionally assume independently prepared density matrices, permutation experiments and the ordinary probability rule. The law alone does not make these experiments available. For a list of preparations define

$$\Xi(\mathbf z)=\det\left(I-\sum_i z_i\rho_i\right).$$

Three ways of reading the same function are useful. Write $T=\sum z_i\rho_i$. Then

```math
-\log\Xi=\sum_{k\ge1}\frac{\mathrm{Tr}\,T^k}{k},\qquad
\Xi=\sum_{k=0}^{n}(-1)^k\mathrm{Tr}(\Pi_{\wedge^k}T^{\otimes k}),\qquad
\Xi=\prod_{[w]\ {\rm primitive}}\det(I-z^w\rho_w).
```

The first equality follows from the scalar logarithm on eigenvalues. The second follows in an eigenbasis by choosing $k$ distinct levels. Equivalently expand the antisymmetric projector as the signed average of permutations. A cycle reads the trace of the corresponding product. These identities extend as polynomial identities to linear combinations. For physical estimates one can mix the preparations at nonnegative weights and interpolate. No preparation with negative probability is needed.

In the third expression a word is an ordered string of **preparation labels** modulo cyclic rotation, primitive if it is not a repetition of a shorter string. Multiply its matrices in order to get $\rho_w$ and its variables to get $z^w$. In the trace series a primitive word of length $\ell$ repeated $m$ times occurs in $\ell$ distinct rotations, each with denominator $m\ell$. They sum to the logarithmic determinant series of its factor. This proves the product as a formal series and absolutely for $\sum |z_i|<1$. The [numerical check](../../../collection/Rescue-Window/Exchange/exchange_check.py) uses two noncommuting three-level states and words through length ten.

This is the connection to a zeta function. Its factors are irreducible repetitions of experimental instructions. The analogy to primes ends at the decomposition into primitive words and repetitions. No assertion about the Riemann zeta function, its zeros or the physical origin of prime numbers follows. The product is in the tradition of [dynamical zeta functions](https://people.math.harvard.edu/~knill/history/lanford/papers/BowenLanford.pdf). Direct use of swaps to estimate state functions is well established in [Ekert et al.](https://arxiv.org/abs/quant-ph/0203016) and [optical overlap measurements](https://muj.optol.cz/dusek/clanky/pla310-95.pdf).

## 2 · What the observer can predict from the coefficients

For two preparations $A,B$ let $\mathcal R$ be all pairs $`(\mathrm{Tr}\,EA,\mathrm{Tr}\,EB)`$ with $0\le E\le I$. The set is compact and convex. Its support function in direction $(u,v)$ is the sum of positive eigenvalues of $uA+vB$. Indeed the diagonal entries of E in this basis lie between zero and one, with the optimum attained by the positive spectral projector. The polynomial $t^n\Xi(u/t,v/t)$ supplies those eigenvalues. Support functions determine compact convex sets. Thus the exchange readings determine the full tradeoff curve. For priors $\pi,1-\pi$ the maximum correct probability is $1-\pi$ plus the support function at $(\pi,-(1-\pi))$. For a symmetric error $e$ replace each pair $(p,q)$ by $(e+(1-2e)p,e+(1-2e)q)$.

This determines **how well** one can do. The coefficients do not supply a laboratory orientation for the best measurement. They do not reconstruct every ordered experiment. Simultaneous transposition, for example, leaves the determinant invariant while it can reverse the sign of the imaginary part of a three-cycle trace.

**Necessity, $n\ge2$.** Take $B=I/n$ and $A$ diagonal with distinct strictly positive entries summing to one. Perturb only the constant term of its monic characteristic polynomial by a sufficiently small nonzero real amount. The roots remain real, positive and distinct by isolating each root in an interval with opposite endpoint signs. Their sum is unchanged. The first $n-1$ power sums agree by Newton's identities. Every exchange experiment on at most $n-1$ copies therefore agrees, since each cycle reduces to a power sum times a power of $1/n$. Yet $`\mathrm{Tr}[(A-tB)_+]`$ has a corner at each scaled eigenvalue and hence changes. This proves the worst-case lower bound even for commuting inputs. It concerns experiments generated by permutations on each batch, with independent batches and no coherent comparison between batches.

**Dimension check.** For a strictly positive mixture $M$ of the inputs, the kernel equals their common kernel by positivity. The antisymmetric probability of order $n+1$ on $M$ vanishes exactly when their joint span has dimension at most $n$. The size promise can therefore be tested one level higher in the ideal probability model. Finite data cannot establish an exact zero. With decreasing eigenvalues $\mu_i$ and $e_k$ the elementary symmetric sums, the tail beyond the first $n$ satisfies
$$e_n\sum_{j>n}\mu_j\le(n+1)e_{n+1}.$$
For each set of $n$ selected indices the unselected mass is at least this tail. Multiply by the selected product and sum. Each larger product occurs $n+1$ times. A rare component can still dominate an unrestricted likelihood ratio, as [the explicit example](Third.md) shows.

## 3 · When a flat ruler works

Consider the range of log likelihood ratios across all accessible binary yes events with the above report error, $0\le e<1/2$. Half its width is $d_e$. Write $\eta=1-2e$ and $x=e/\eta$. Then

$$R_x(A,B)=\sup_{0\le E\le I}\frac{\mathrm{Tr}(EA)+x}{\mathrm{Tr}(EB)+x},\qquad d_e=\tfrac12\log[R_x(A,B)R_x(B,A)].$$

For zero error take full-rank states on their common support, excluding the null test. For positive error solve $`\mathrm{Tr}[(A-tB)_+]=x(t-1)`$ for $t\ge1$. The left side is nonincreasing and the right strictly increasing. This follows by maximizing the numerator minus $t$ times the denominator. The reconstruction above determines the answer even in high dimension.

This family is a symmetric form of the known Hilbert $\alpha$ divergences of [Buscemi and Gour, equations 3–4](https://arxiv.org/abs/1607.05735), with $\alpha=(1-e)/e$. Related operational results appear in [Regula et al.](https://arxiv.org/abs/2209.10550). The reconstruction here asks how much exchange information suffices and what breaks if a dimension is missed.

For two levels put $`P_{ij}=(1-\mathrm{Tr}\,\rho_i\rho_j)/2`$. This is the probability of the antisymmetric outcome in a swap measurement. The diagonal $P_{ii}=\det\rho_i$. In the two-dimensional support, expanding a determinant gives
$$\det(sA+tB)=s^2P_{AA}+2stP_{AB}+t^2P_{BB}.$$
The ordinary equal-prior discrimination ruler and the likelihood ruler are therefore

$$\boxed{D^2=2P_{AB}-P_{AA}-P_{BB},\qquad
\cosh d_e=\frac{P_{AB}+x+x^2}{\sqrt{(P_{AA}+x+x^2)(P_{BB}+x+x^2)}}.}$$

Here $`D=\frac12\|A-B\|_1`$. The first identity follows from the two opposite eigenvalues of $A-B$. To prove the second, the positive subspace of $A-tB$ has rank at most one for $t\ge1$. For distinct states the optimizing effect is rank one. The extreme ratios are the generalized eigenvalues of $A+xI$ against $B+xI$. The quadratic formula gives the displayed identity. For equal states it holds directly. [Lean](../../../collection/Rescue-Window/Exchange/Exchange.lean) checks the determinant polarization, the effect of adding the floor and the covariance under an invertible filter before normalization. At zero floor the common determinant factor cancels exactly.

In Bloch coordinates $D=|r-s|/2$ is truly Euclidean. The second formula is the Klein distance between $\eta r,\eta s$. Calibrate both rulers to the same small displacement at the centre. Then $d_e/(2\eta)$ has constant intrinsic curvature $-4\eta^2$ and approaches $D$ as $\eta\downarrow0$. This limit follows in any dimension by expanding the ratio at large $x$, with leading increment $D/x$. At $e=1/2$ the actual detector carries no information. The calibrated limit involves rescaling a vanishing signal.

Even at zero report error the two-level rulers agree locally at the centre to first order after calibration. Farther out the difference is measurable. For two collinear states along the same radius at coordinates $0,0.1$ versus $0.8,0.9$, both pairs have $D=0.05$. Their ideal $d_0$ values are about 0.10034 and 0.37361. Absolute guessing advantage and relative evidence in a rare outcome answer different questions. Treating the first as though it fixed the second is the specific error. No statement about the spatial curvature of the universe follows.

## 4 · The same measurement repairs one failed inference

In the project's [boundary correction](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/papers/inside-2026-12-20/CORRECTION.md), two pure global preparations have identical classical configuration probabilities. On one side the first is pure, the second is uniform on $2^n$ orthogonal states. Two copies give antisymmetric probabilities zero and $(1-2^{-n})/2$ respectively. This separates the actual counterexamples. For an arbitrary known rank $n$, the determinant on one side determines all its eigenvalues and hence its entropy, using orders through $n$. This requires physical access to the reduced records and their exchanges.

For the [three-tick counterexample](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/papers/clock-control-2026-12-20/BALANCE.md), a single excitation gives regional occupation probabilities $a,b$ with $a+b\le1$. The project's separate channel argument gives the minimum $h(\min(a,b))$. The two antisymmetric probabilities on separate copies are $L=a(1-a)$ and $R=b(1-b)$. Since $L-R=(a-b)(1-a-b)$, the minimum is exactly

```math
h\!\left(\frac{1-\sqrt{1-4\min(L,R)}}2\right).
```

The [replay](../../../collection/Rescue-Window/Exchange/exchange-results.txt) recovers **0.691311275, 0.690185676 and 0.678261317 nats** from the two exchange readings per preparation in the model. This resolves the measurement ambiguity in that sector. It neither restores a general geometric area law nor removes the corner when the cheaper cut changes. The reconstruction needs no site labels within each region. Measuring occupations directly is simpler if those are already available.

**Status.** The paper proofs assume finite-dimensional quantum probability and specified measurements. The [nine Lean checks](../../../collection/Rescue-Window/Exchange/Exchange-log.txt) verify selected identities in this paper and its companion. The computational comparisons use manufactured states and previous exact model inputs. Only the separate [particle study](Particles.md) and earlier [ion comparison](../Commands/Ion.md) in these folders use newly analysed raw measurements.
