[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R129/Edge/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# One visible line determines a hidden chain

[A local gap instead of a known top](Gap.md) · [Formal scope](Lean.md)

**Daniel John Murray · Bounded Observer R129 · 25 December 2026 · Exact inverse problem**

[Overview](../README.md) · [Exact reconstruction](../../../../papers/signal-2026-12-25/Inside-R129/Edge/check.py) · [Transcript](../../../../papers/signal-2026-12-25/Inside-R129/Edge/check.txt) · [Formal steps](../../../../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean) · [Reports](../../../../papers/signal-2026-12-25/Inside-R129/Edge/Edge-log.txt) · [Other spectral tests](../Rival/README.md)

An observer can change one control on the first site of a chain. The rest of the chain is inaccessible. The observer knows where its highest energy starts and can track just that line as the control changes. What does the line reveal?

**For an irreducible real symmetric chain with positive nearest-neighbour couplings and an endpoint probe, $2n$ exact positive shifts suffice to identify a chain of $n$ sites, even against longer chains.** Separate the unperturbed reading from these $2n$ further readings. The common scale of the control can be unknown. One fewer positive shift leaves an exact rival when no size limit is supplied. The conclusion concerns this experiment with unknown gain. No priority claim is made for the underlying interpolation or moment methods.

The proof has four parts. One moving line measures a transform of the unseen spectrum. Positivity rules out every extra coupled level at exact precision. A recurrence restores the chain. An explicit rival shows that finite precision permits hidden structure even when the exact reconstruction is unique.

## 1. What the observer gets

Let $H$ be self-adjoint and bounded above by its known top energy $E_0$. Use a unit vector $b$ and a known positive control setting $t$. The perturbed operator is
$$
 H_t=H+t g |b\rangle\langle b|,\qquad g>0.
$$
The gain $g$ is fixed but unknown. In the candidate the spectral measure of $b$ has $n$ distinct atoms $E_0>E_1>\cdots>E_{n-1}$ of positive weights $w_i$ summing to one. No bound on the dimension of a rival is supplied. The rival must obey the same upper energy bound and rank-one control law.

For a measured energy $x>E_0$, solve the eigenvector equation by applying $(x-H)^{-1}$. Taking the inner product with $b$ gives

```math
 F(x)=\int \frac{dm(E)}{x-E}=\frac1t,\qquad
 dm(E)=g\,d\langle b,P_E b\rangle .
```

Here $P$ is the spectral resolution. Conversely this equation produces an eigenvector proportional to $(x-H)^{-1}b$. The transform strictly decreases above $E_0$. In the candidate it ranges from infinity to zero, so every positive control gives one such line and different controls give different lines. A rival matching the observations necessarily obeys the same equations there.

This is a measurement of one **extremal** line. An arbitrary line in the middle of a band does not supply a known one-sided support constraint. The experiment assumes a common affine energy scale and exact relative control strengths. It has no requirement to see the spectral weights beforehand.

## 2. Why no larger coupled spectrum can fit

Use $2n$ distinct settings with observed $x_j$. Any polynomial $Q$ of degree at most $2n-1$ gives
$$
 \frac{Q(E)}{\prod_j(x_j-E)}
 =\sum_j\frac{c_j}{x_j-E},\qquad
 c_j=\frac{Q(x_j)}{\prod_{l\ne j}(x_l-x_j)} .
$$
Clear the denominator and evaluate the two polynomials at all $2n$ points to prove the identity. The integral of the left side against **any** matching measure equals the observed number $\sum_j c_j/t_j$.

Choose
$$
 Q(E)=(E_0-E)\prod_{i=1}^{n-1}(E-E_i)^2 .
$$
It is nonnegative on the entire allowed support. The denominator is positive there. The integral is zero for the candidate, hence zero for every rival. A positive measure integrating a nonnegative function to zero is concentrated on its zeros. Thus every matching measure, even one initially allowed a continuous part, is supported on the same finite list. A possible atom at the known endpoint costs only one power in this polynomial.

For each candidate energy choose an interpolation polynomial taking value $\prod_j(x_j-E_i)$ there and zero at the others. Degree $n-1$ suffices. Its corresponding integral recovers the scaled mass at that energy. Adding the masses gives the gain and dividing by their sum gives the ordinary weights. This proves uniqueness of the entire coupled measure.

**How to find the candidate.** Fit a rational function $F=P/Q_0$ with monic denominator of degree $n$, known root $E_0$ and numerator of degree at most $n-1$. Solve $t_j P(x_j)=Q_0(x_j)$ on $2n-1$ samples. For a genuine $n$-pole solution it is unique. Cross multiplying two candidates gives a polynomial of degree at most $2n-1$ vanishing at those samples and at $E_0$. It vanishes identically. The genuine numerator and denominator are coprime. Check the final sample, all pole locations and positivity of the residues $P(E_i)/Q_0'(E_i)$. A positive candidate passing every check has the certificate above. Trying increasing degrees does not require an a priori dimension bound. For an infinite spectrum no finite termination is promised.

## 3. Recover the dynamics in the coupled subspace

Orthogonalize $1,E,E^2,\ldots$ against the measured weights with positive leading coefficients. Multiplication by $E$ in the orthonormal basis has only three diagonals, since it raises degree by at most one and is symmetric. The next coefficient is positive until the last one by comparison of leading terms. This gives the unique Jacobi matrix with these endpoint data. For a pre-existing such chain, powers of its Hamiltonian applied to the first site acquire one new nonzero coordinate at each step, with coefficient the product of the intervening positive couplings. The orthogonalization therefore recovers the original ordered sites.

For a general system the same construction recovers only the cyclic subspace generated by $b$, up to unitary equivalence. Appending an uncoupled sector below the top, or increasing invisible degeneracy, leaves the entire experiment unchanged. Calling the recurrence sites physical places requires separate justification. No Euclidean positions were inputs.

## 4. Why $2n-1$ positive settings are insufficient

Take any $2n-1$ measured positions from the candidate. Between every consecutive pair of old energies insert a new energy and put one more below the bottom. List these $2n$ nodes in decreasing order $z_i$ starting with $z_0=E_0$. The original nodes have even indices. Define
$$
 h_i=\frac{\prod_j(x_j-z_i)}{\prod_{l\ne i}(z_i-z_l)} .
$$
These coefficients alternate in sign, positive on the old nodes. For every sample $\sum_i h_i/(x_j-z_i)=0$. Indeed cancellation leaves a polynomial of degree $2n-2$ evaluated at the nodes and divided by the Lagrange denominators. Summation gives the coefficient of degree $2n-1$ in its interpolant, which is zero.

Subtract a sufficiently small positive multiple of the signed masses $h_i$ from the original scaled masses, extended by zeros on the new nodes. Every mass is now strictly positive. The top is unchanged, all readings still match, and normalization supplies another gain. This is a second genuine endpoint chain by the construction above. The same argument covers shorter lists by first extending them to $2n-1$ settings. It also covers adaptive choices of settings along the observed transcript. If the gain is known independently this lower bound need not apply.

## 5. Exact example

Use energy band $[-7/8,7/8]$ with initial highest energy zero known independently. The synthetic input consists of these readings.

| Relative strength $t$ | Highest energy $x$ |
|---:|---:|
| 75/1424 | 1/8 |
| 65/696 | 2/8 |
| 297/2320 | 3/8 |
| 7/44 | 4/8 |
| 1885/10032 | 5/8 |
| 105/488 | 6/8 |

The [exact replay](../../../../papers/signal-2026-12-25/Inside-R129/Edge/check.txt) recovers

```math
 F(x)=\frac{6x^2+18x+6}{x(x+1)(x+3)},\quad g=6,\quad
 H=\begin{pmatrix}-1&1&0\\1&-2&1\\0&1&-1\end{pmatrix}.
```

The energies are $0,-1,-3$ with weights $1/3,1/2,1/6$. Two are outside the band. A six-site rival agrees exactly on the first five positive settings. At the sixth it predicts between 0.7500001706 and 0.7500001707 instead of 0.75. This shows how little room there can be between exact uniqueness and practical ambiguity.

## 6. What survives noise

Suppose the true readings are within $\epsilon<\min_j(x_j-E_0)$ of the listed $x_j$, with exact strengths and upper bound. For the rival transform $`F_*`$ the difference-of-reciprocals identity gives

```math
 |F_*(x_j)-1/t_j|\le \epsilon/[t_j(x_j-E_0)] .
```

Consequently the nonnegative certificate integral is at most $\epsilon\sum_j |c_j|/[t_j(x_j-E_0)]$. This controls a response-weighted amount of missed spectrum. With $x_1$ the first sample, outside radius $\delta>0$ of **every** candidate pole,
$$
 \frac{(x_1-E)Q(E)}{\prod_j(x_j-E)}\ge
 B_\delta=\frac{\delta}{x_2-E_0+\delta}
 \prod_{i=1}^{n-1}
 \frac{\delta^2}{(x_{2i+1}-E_i+\delta)(x_{2i+2}-E_i+\delta)} .
$$
Pair each absolute numerator factor with a denominator and use the triangle inequality. Divide the certificate bound by $B_\delta (1-\epsilon/(x_1-E_0))/t_1$. This bounds the fraction of $`F_*(x_1)`$ contributed outside those windows. In the example with $\delta=1/4$ and $\epsilon=10^{-12}$ the fraction is below 0.184%.

**There is no corresponding unrestricted guarantee on total spectral weight.** Add mass $M$ at $-R$ and renormalize the gain. The original transform is strictly decreasing. Choose $R$ so large that $M/R$ is below every positive difference $1/t_j-F(x_j+\epsilon)$. Each new line moves upwards by less than $\epsilon$. The added normalized weight can tend to one as $M$ grows. In the replay this weight exceeds 99.999% with every movement below $10^{-9}$. A bound on gain or on the far spectrum would matter.

### Scope and related work

The positive rational certificate is a specialization of the moment and separation approach used in [nonnegative super-resolution](https://people.maths.ox.ac.uk/tanner/papers/ET4_superresolution_dsw2018.pdf). The endpoint recurrence uses established [finite Jacobi inverse theory](https://arxiv.org/abs/2505.06143). Here we combine those methods with the extremal line of a positive rank-one perturbation and make the unknown-gain lower bound explicit. The [finite-menu rival](../Rival/README.md) concerns different admissible operators and perturbations. A scalar load over a continuum interval is generally not rank one.

[Edge.strengths](Lean.md) proves the exact implication from the observed transform equations to equality of the unknown gains and normalized weights against every finite rival. The operator, general measure extension, chain recurrence, sharpness and conditioning arguments include written proofs. The [script](../../../../papers/signal-2026-12-25/Inside-R129/Edge/check.py) uses rational arithmetic to decide the displayed example, including the false solution. Its integer search is specific to the example. No measurements of a physical chain or the universe enter these calculations.
