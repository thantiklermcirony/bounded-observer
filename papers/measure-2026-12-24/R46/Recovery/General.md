# A finite detector for every distinguishable count history

**R46 · General theorem** · [Exact four modes](README.md) · [A finite certificate with matched moments](../UnderRoot/README.md)

Suppose $m$ distinct source loads $k_i\ge0$ can be applied one at a time for equal durations. Include the source history in the experimental specification. A stationary source with one substituted detector record is a special case. Assume that a finite body may have any prescribed positive Hermitian operator $A$, independent of the actual source. Its conditional generators are

$$H_i=\sqrt{k_i I+A}.$$

**For any finite list of words, one finite body and one common duration suffice to distinguish every different count vector perfectly. No body of this kind can distinguish two orders with the same counts.** The statement holds for every sufficiently large common duration, with a body chosen for that duration. It even holds with the spectrum of $A$ restricted to any fixed interval $`0<a<b<\infty`$. Precision, clock and preparation resources are unrestricted. A single fixed body for all durations is a different demand.

A second requirement can be included. For continuous functions $q_1,\ldots,q_r$ on $[a,b]$, prescribe their initial expectations at any point in the relative interior of the convex hull of the curve $q(\lambda)$. These may include means of expansion, mean squared energies and constraints on differences between source priors. Discard affine redundancies, using $r$ below for the dimension after this operation.

Let $h$ be the number of nonzero pairwise differences of the count vectors, counting a difference and its negative only once. Dimension at most $1+2h+r$ suffices. Thus the 19 vectors and 117 differences with three constraints in [the certified example](../UnderRoot/README.md) give the number 238. The concrete certificate is independent of this existence proof. It verifies one duration and an exact target directly.

## Proof

For a word with count vector $c$, the final detector state from an initial vector $\psi$ is
$$
 \exp\left(-iT\sum_i c_i\sqrt{k_i I+A}\right)\psi .
$$
All generators commute. Order has disappeared. With initial spectral probability law $\mu$ of $A$, orthogonality between two count vectors with difference $d$ amounts to

```math
 \int e^{iT f_d(\lambda)}\,d\mu(\lambda)=0,\qquad
 f_d(\lambda)=\sum_i d_i\sqrt{k_i+\lambda}.
```

Only one real and one imaginary condition per unoriented difference are required.

**Oscillation.** For every nonzero real $d$, $f_d$ is nonconstant. Otherwise differentiate at an interior point in orders 1 through $m$. After division by nonzero row factors, the columns are proportional to the successive powers of the distinct numbers $1/(k_i+\lambda)$ of orders 0 through $m-1$. Invertibility of the Vandermonde matrix forces $d=0$. By real analyticity on a neighborhood of $[a,b]$ the derivative has only finitely many zeros there. For any continuous weight $w$,

```math
 \int_a^b w(\lambda)e^{iT f_d(\lambda)}\,d\lambda\longrightarrow0. 
```

Indeed remove intervals of arbitrarily small total length around the stationary points. Change variables on the remaining monotone intervals and use the usual cancellation of Fourier integrals of continuous functions on finite intervals, proved by approximation with step functions.

**A reference density.** There is a positive continuous density $\rho$ with the required expectations. With the target in the relative interior, the convex hull of finitely many curve points surrounds a relative ball about it. For example represent the vertices of a sufficiently small cross-polytope about the target by finite convex combinations. Replace each selected point by the average of the curve under a narrow continuous density near that point. Perturbing all points by less than half the ball radius keeps a smaller ball in the hull by the supporting half-space characterization. Now give a small positive weight to the uniform density and adjust the other weights to hit the target. When $r=0$ use just the uniform density.

**Make the zeros exact.** Form a real vector $v_T$ from $1$, the centered functions $q_j-\mathbb E_\rho q_j$ and the cosines and sines of all $T f_d$. Its Gram matrix $G_T=\int v_Tv_T^\mathsf{T}\rho$ tends to a block diagonal positive definite matrix. The fixed block is nonsingular by affine independence and full support. The oscillatory block tends to half the identity by product-to-sum and the preceding argument applied to $2d$ and $d\pm d'$ for distinct selected differences. The cross block tends to zero.

Let $e_0=(1,0,\ldots,0)^\mathsf{T}$. Since $G_Te_0\to e_0$ and the inverses remain bounded, $u_T=G_T^{-1}e_0\to e_0$. All entries of $v_T$ are uniformly bounded. Hence $v_T^\mathsf{T}u_T$ is uniformly positive for sufficiently large $T$. The probability density $`\rho\,v_T^\mathsf{T}u_T`$ has vector expectation $G_Tu_T=e_0$, exactly as required.

Finally the constant coordinate can be dropped. The expectation belongs to a compact convex hull in dimension $r+2h$. By Carathéodory's theorem at most $1+r+2h$ atoms suffice. Equivalently remove redundant weights along affine dependencies until the remaining points are affinely independent. Use these atoms as the eigenvalues of $A$ and square roots of their probabilities as the initial amplitudes. The resulting word states are orthogonal for every distinct count vector in the list. A common change of basis can assign these orthogonal states to chosen output labels.

## Why the hypotheses matter

- An arbitrarily narrow allowed band can require arbitrarily long waits. The proof chooses the duration and detector together. It offers no uniform robustness under timing errors. If every interval is off by at most $u$ and the longest word has length $n$, a direct norm bound on state error is $nu\sqrt{b+\max_i k_i}$. For deterministic labels the error probability is bounded by the square. The same telescoping calculation covers small errors in the conditional generators.
- At a boundary point of the moment hull, admissible spectra may collapse to one atom. Fixing the mean equal to the lower edge of the allowed interval is enough. Such a detector records only a global phase.
- A positive matrix chosen by this theorem may be dense in any fixed tensor decomposition. A collection of free integer rotors has extra restrictions. [The four-mode detector](README.md) is an exact member of that smaller class. The theorem does not imply a local field realizes an arbitrary matrix or that the interactions originate spontaneously.
- The law can register counts while permanently losing their order. An order-sensitive detector with no intermediate control would falsify the joint assumptions of stationary commuting steps, source independence of the body and equal exposure for each matched step. This conclusion is specific to those assumptions.
