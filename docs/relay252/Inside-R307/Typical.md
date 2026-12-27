[Reading edition](../README.md) · [R307 overview](../R307.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R307/Typical.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R307/index.html)

# How many pieces must the observer hold?

Daniel John Murray · Bounded Observer · R307 · 27 December 2026 UTC

[Guide](README.md) · [Finite bounds](Finite.md) · [Arithmetic](../../../papers/relay-2026-12-28/Inside-R307/haar.py) · [Examples](Witness.md)

**Theorem.** Draw a pure complex Haar state of $n$ qubits and fix one qubit $D$ as the new piece. With probability tending to one, **simultaneously for every subset** of the remaining qubits, a reader with that subset can attain 90% Bell probability exactly when its size is at least

```math
 b_*=\lfloor n/2\rfloor+1 .
```

This means two more than the inaccessible remainder for odd $n$, three more for even $n$. At $n=12$ a [finite calculation](Finite.md) gives probability greater than 0.963 for this entire split. The limiting claim also survives a union bound over the $n$ choices of new piece. The 12-qubit figure fixes that piece.

The reader knows the state and subset. It gets those original wires, clean workspace and an arbitrary deterministic quantum channel, with no time bound. It cannot act on $D$, take a previous compression of all the wires, obtain side information from the omitted ones or select successful trials. The threshold counts inputs to a decoder. The best subset may depend on the full state.

## 1 · A test without solving for a decoder

Call the held part $H$, the remainder $E$ and their dimensions $h,e$. Temporarily allow new piece dimension $d$. Write $N=de$, $L=Nh$ and $\rho=\rho_{DE}$. Let $`F_*`$ denote the best probability for a projection onto the normalized maximally entangled vector on $D$ and a $d$-dimensional output. We use squared fidelity throughout. Then

```math
 F_*=\max_{\sigma_E}\|\sqrt\rho\sqrt{S}\|_1^2,\qquad S=I_D/d\otimes\sigma_E .
```

Dilate a decoder to an isometry $H\to D'J$. The norm of the projection equals the largest absolute overlap with a Bell vector times a unit vector on $EJ$. Fix that last vector. Its marginal specifies $\sigma_E$. Maximizing over isometries gives the trace norm by polar decomposition of the product of the two amplitude matrices. Their positive factors are the reduced square roots. Enlarging $J$ permits completion of a partial isometry and every choice of $\sigma_E$. See also [König, Renner and Schaffner](https://arxiv.org/abs/0807.1338) for the operational entropy formulation.

Define the Hilbert–Schmidt orthogonal projection $`T(X)=I_D/d\otimes\mathrm{Tr}_D X`$. Put

```math
 P=\|T(\sqrt\rho)\|_2^2=\frac1d\|\mathrm{Tr}_D\sqrt\rho\|_2^2,\qquad
 P\le F_*\le\sqrt P .
```

Choose $\sqrt{\sigma_E}$ proportional to $`\mathrm{Tr}_D\sqrt\rho`$. This maximizes the nonnegative trace $`\mathrm{Tr}\,\sqrt\rho\sqrt S`$ at $\sqrt P$ by Cauchy–Schwarz and gives the lower bound. For the upper bound write $`\mathrm{Tr}\,U\sqrt\rho\sqrt S=\mathrm{Tr}\,AB`$ for $A=\rho^{1/4}S^{1/4}$ and $B=S^{1/4}U\rho^{1/4}$. The squared Hilbert–Schmidt norms are the trace just maximized and at most one respectively, by Cauchy–Schwarz. Maximize over unitaries $U$. This uses the fidelity comparison in [Iten, Renes and Sutter](https://arxiv.org/abs/1608.08229).

Average conjugations by the $d^2$ clock-and-shift matrices $U$ on $D$, leaving $E$ alone. This kills off-diagonal entries and equalizes diagonal blocks, exactly $T$. Thus

```math
 P=1-\frac1{2d^2}\sum_U\|[\sqrt\rho,U]\|_2^2 .
```

The accessible partner test is controlled by how much the **inaccessible** joint square root changes under operations on the new piece. See [finite exchange tests](Partners.md) for polynomial probes. This uses quantum composition and the chosen split into systems.

## 2 · One scalar from a random spectrum

Conditional on the spectrum of $\rho$, its eigenbasis can be sampled independently with Haar measure. Write $`A=(\mathrm{Tr}\,\sqrt\rho)^2/N`$. The scalar part of $\sqrt\rho$ has squared norm $A$ and the traceless part has squared norm $1-A$. Its covariance on the real space of traceless Hermitian matrices is a scalar. Indeed, a covariance eigenspace is invariant under conjugation. Diagonalize any nonzero element, subtract a transposition of unequal entries, and permute. This spans the traceless diagonals. Two-coordinate rotations and phase changes then span all remaining Hermitian directions. The range of $T$ has $e^2-1$ traceless dimensions among $N^2-1$. Therefore

$$
 \mathbb E[P\mid\mathrm{spectrum}]=A+(1-A)\frac{e^2-1}{N^2-1}.
$$

At fixed $c=N/h$ and $d=2$, the empirical spectrum of $N\rho$ tends to the mean-one Marchenko–Pastur law. This is the normalized complex Wishart limit, see [Nechita](https://arxiv.org/abs/quant-ph/0702154), with reciprocal ratio if columns are counted first. Its continuous density is $\sqrt{(x_+-x)(x-x_-)}/(2\pi cx)$ between $x_\pm=(1\pm\sqrt c)^2$ with extra mass at zero for $c>1$. The empirical first moment is exactly one, so the square-root tail beyond $M$ contributes at most $1/\sqrt M$. Substitution gives

```math
 \lim\mathbb E P=\frac{1+3m(c)^2}{4},\qquad
 m(c)=\frac{2}{\pi}\int_0^\pi
 \frac{\sin^2 t}{\sqrt{1+c-2\sqrt c\cos t}}\,dt.
```

Here $0\le A\le1$ permits taking expectations. The integral gives $m(1)=8/(3\pi)$ and $m(c)=m(1/c)/\sqrt c$. For $`0<c<1`$, expand the two conjugate factors with binomial coefficients $`b_j=(1/2)_j/j!`$ where parentheses denote rising factorials. The weight $1-\cos(2t)$ leaves the constant and $b_j^2-b_{j+1}b_{j-1}$ at order $c^j$, $j\ge1$. Thus

```math
 m(c)=\sum_{j\ge0}\frac{(-1/2)_j(1/2)_j}{(2)_j j!}c^j .
```

All nonconstant terms are negative. Their successive magnitudes have ratio below $c$. The [arithmetic check](../../../papers/relay-2026-12-28/Inside-R307/haar.py) bounds $m(1/2)$ between 0.93279946 and 0.93279948 using 32 terms beyond the constant and a geometric tail. This small margin matters.

| Parity and input | $c=2^{n-2b}$ | Limiting bound on the mean optimum |
|---|---:|---:|
| Odd, one short | 2 | upper below 0.760 |
| Odd, threshold | 1/2 | lower above 0.902586 |
| Even, one short | 1 | upper below 0.890 |
| Even, threshold | 1/4 | lower above 0.952 |

For the last row the same series at $1/4$ suffices. The upper bounds use concavity of the square root. These are one-sided limits of bounds, with no assumption that the optimum equals either endpoint.

## 3 · Why choosing the best subset does not evade the count

Write $`\theta=\arccos\sqrt{F_*}`$. For any fixed isometry, the angle is the distance to the unit sphere in the Bell success subspace after the isometry. It is 1-Lipschitz for geodesic distance on the real sphere of dimension $2L-1$. An infimum over the same family of isometries preserves this constant. Allowing the optimizing isometry to change with the state is therefore harmless.

For a bounded 1-Lipschitz function $f$ on this sphere, each one-sided deviation of size $t$ from its mean has probability at most $\exp(-(L-1)t^2)$ and its variance is at most $\delta=1/(2L-2)$. Here is the normalization. Lift $f$ radially to a standard Gaussian vector in $2L$ real dimensions. Its gradient has length at most the reciprocal radius. The mean inverse squared radius is $\delta$ independently of direction. For positive $g$ the Gaussian entropy inequality is

```math
 \mathrm{Ent}(g)=\mathbb E(g\log g)-\mathbb E g\log\mathbb E g
 \le \tfrac12\mathbb E(\|\nabla g\|^2/g).
```

For completeness, with $P_tg(x)=\mathbb E g(e^{-t}x+\sqrt{1-e^{-2t}}Z)$ and standard Gaussian $Z$, differentiate the entropy of $P_tg$. Gaussian integration by parts gives derivative $`-\mathbb E(\|\nabla P_tg\|^2/P_tg)`$. The gradient commutes through the average with factor $e^{-t}$, so weighted Cauchy–Schwarz and invariance bound the integrand in magnitude by $`e^{-2t}\mathbb E(\|\nabla g\|^2/g)`$. Integrate to infinity. Approximation by smooth functions applies to the radial lift by first cutting it off to a constant inside radius $\eta$, with gradient cost $O(\eta^{2L-2})$ on the transition annulus.

Take $g=\exp(\lambda f)$. For $\psi=\log\mathbb E g$ this gives $\lambda\psi'-\psi\le\lambda^2\delta/2$. Integrating the derivative of $\psi/\lambda$ for positive $\lambda$ and using the same argument on $-f$ bounds the centered moment generating function by $\exp(\lambda^2\delta/2)$. Taylor expansion gives the variance bound and exponential Markov gives the tails.

Since $|(\cos^2)''|\le2$,

$$
 \mathbb E P-\delta\le \cos^2(\mathbb E\theta)
 \le\sqrt{\mathbb E P}+\delta .
$$

The strict margins in the table imply a constant positive angular gap for large $n$ at each of the two boundary sizes. Summing tails over at most $2^{n-1}$ subsets still tends to zero because $L=2^n$. Every smaller subset can be extended to one of the failing sets and every larger one contains a passing set. A decoder can ignore extra inputs. This proves the theorem.

## 4 · What can change the result

Measuring a specified separate set of $k$ qubits in a fixed product basis and giving a free outcome record changes the game. In each branch the remaining state is Haar on $n-k$ qubits, by disjoint blocks of independent Gaussians before normalization. The optimum is the outcome-weighted average of the branch optima. For fixed $k$ the same split follows with $n-k$ in place of $n$ with high probability by a finite union bound. If those $k$ input wires are charged, keeping them coherently always permits that measurement later. A prior joint decoder with access to all wires could instead send only its output. Neither experiment justifies identifying the input threshold with a falling observer's mass.

The Haar distribution is a specific hypothesis. The [deterministic body](Light.md) makes its failure consequential. No conclusion here establishes an actual horizon or a necessary law of stirring.
