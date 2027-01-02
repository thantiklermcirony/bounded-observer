# How many field modes does this calculation need?

**R600 · Finite canonical realization and a bound on the launch tails**

[Model and normalization](Room.md) · [Linear estimates](Transverse.md) · [Quantum channel](Coherent.md)

The linear response in this calculation uses infinitely many axial harmonics. Assigning unsuppressed independent vacuum fluctuations to each local field at arbitrarily high frequency would leave a local energy problem. Instead one can ask a narrower, exact question. Can a finite canonical system realize **the same smeared readout**, preserve the skew commutators and have bounded mean-square launch derivatives as the box grows?

Within the projected response model the answer is yes, with a fixed upper bound on the number of canonical pairs per block. This uses a special preparation of a subspace and a fixed bandwidth for the readout. The subspace need not consist of local oscillators. The regulator below counts canonical pairs, each of which still has an infinite-dimensional oscillator Hilbert space.

## 1. Preserve the measured row and its conjugate

For a nonexceptional Fourier chain use the real Hilbert space of independent, volume-normalized canonical coordinates paired with the conjugate chain. Its standard orthogonal complex structure is $J$, with $J^2=-I$. The number of output harmonics in the pressure band is fixed up to the two endpoint conventions. Let $F$ take a vector of those outputs to their Riesz representatives on launch data. Thus $F$ is the adjoint of the corresponding rows of $\ell$. The [adjoint estimate](Transverse.md) places each column in an exponentially weighted sequence space. Put

```math
 E=\mathrm{ran}\, F+J\mathrm{ran}\, F .
```

This is finite dimensional, $J$-invariant and symplectic. Orthogonal projection onto $E$ leaves the readout rows and their canonical pairings unchanged. With vacuum covariance $hI/2$ on $E$, both $`\ell\ell^*`$ and $`\ell J\ell^*`$ on the retained outputs have the required values. The pressure derivative is left unchanged. Indeed the source-only final tangents pulled back to launch lie in $`J\mathrm{ran}\, F`$ by the pairing argument in Transverse. The resulting finite-mode displacement operators reproduce the specified channel exactly.

Use the separately specified homogeneous and axial packets on the exceptional chain. For the other chains one may take the span for all six labels at once after placing the finite stream coordinates in a common Cartesian list, with zero columns for missing stream weights. Including complete free coordinate pairs in any fixed launch band is also allowed. These enlargements preserve both pairings and cost only a constant number of additional directions per chain. Pair conjugate wave vectors and include symmetry images. There are $O(L^3)$ canonical pairs in total.

This construction restricts free launch data and follows their exact linearized trajectories. It is not a claim that throwing away the other Fourier harmonics in the differential equations gives the same result.

## 2. Normalizing nearly dependent directions

A bound on each column separately would be insufficient. Two nearly identical columns could differ only in an arbitrarily high harmonic. Orthonormalization would then amplify that harmonic. The following argument rules this out for the analytic families here.

**Lemma.** Let $H_s$ inject continuously into $H_0$, both real Hilbert spaces. Let $F(x)$ be a finite list of vectors real analytic into $H_s$ on an open neighborhood of each point of a compact finite-dimensional parameter set. Then on the union of their pointwise spans $`\|w\|_s\le C\|w\|_0`$ for a common finite $C$.

Suppose otherwise and take unit coefficient vectors $c$ with $w=F(x)c\ne0$ and $`t=\|w\|_0^2/\|w\|_s^2\to0`$. Pass to a convergent parameter and coefficient subsequence and one analytic chart. The functions $`a=\|w\|_s^2`$ and $`b=\|w\|_0^2`$ are real analytic there. On the finite-dimensional open chart with the extra variable $t$ the set $b=ta$ is a closed analytic subset. Use the proper analytic parametrization of this subset supplied by [Bierstone and Milman, Uniformization Theorem 0.1](https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf#page=2). Lift the sequence and extract a converging subsequence by properness. At the limit the pullback of $a$ has nonzero germ because positive values approach it. In local coordinates on the parametrizing manifold take a line on which its first nonzero homogeneous Taylor polynomial does not vanish. This gives an analytic arc with $a>0$ for sufficiently small nonzero parameter and $t\to0$. The analytic vector along the arc has a first nonzero Taylor coefficient $v$ in $H_s$. Its image in $H_0$ is nonzero by injectivity. Hence $`b/a\to\|v\|_0^2/\|v\|_s^2>0`$, a contradiction. This proof uses the entire local analytic zero set, so the arc need not stay inside the original compact set.

## 3. Why the regularity hypothesis applies here

Use an ambient Cartesian tensor description, so TT directions can be included as projected redundant columns. TT projection on nonzero frequency $k$ is algebraic in $kk^T/|k|^2$. Orthogonal projections permit the Euclidean fiber norm without a global choice of polarization axes. Take $H_0$ to be the square-sum space and $H_s$ to have weight $e^{s|m|}$ in the sequence norm for sufficiently small fixed $s>0$.

In a neighborhood of $q=0$ use radius and direction, $q=r n$, adjoining $r=0$ with $n$ on the unit sphere. Multiply the response rows by $r$ there, which does not change the spans for $r>0$. This removes the only first-order pole of the launch map. The projector at harmonic zero is now $nn^T$. Elsewhere the rational multipliers have denominators bounded away from zero locally, uniformly over the noncentral harmonics. Use a finite collection of patches and include one-sided closures at the band faces. Changes in the list of retained harmonics are covered by finitely many such lists or by taking their union locally.

Here are details behind real analyticity in the **wave parameters**. Extend the direction charts and wave vector a short complex distance, with bilinear rather than conjugate denominators. For the launch contraction of [Transverse, section 2](Transverse.md), the norm bound $1/3$ persists with a slightly larger constant below one by uniform continuity of these multipliers. The geometric series retains uniform exponential decay because one application shifts at most two indices. For the evolution of section 4 there, the diagonal transport acquires at most a factor $`e^{C|\mathrm{Im}\, q_z|t}`$ along any ordered path. Its longitudinal integer part remains real. Horizontal derivatives and all lower coefficients stay locally bounded by the same square-root bound with a larger constant. The factorial path estimate and the composed exponential tails are uniform on a smaller complex neighborhood. Termwise analytic operations therefore converge normally in $H_s$ for the rows at fixed output bandwidth. Taking the real adjoint on the real section preserves real analyticity. No analyticity through the time at which the pressure law changes is needed. The calculation uses the active side through a fixed background endpoint.

Apply the lemma to this finite column list and its $J$ images. Every unit vector in the chosen launch subspace has a common exponential tail bound. Under the constraint solve and subsequent linearized evolution it has any fixed finite number of spatial derivatives bounded in mean-square norm by $C_d(1+1/|q|)$ in **root** units. This follows by summing the exponential tail against the polynomial launch coefficients and the subexponential growth in the propagation estimate. The special zero prescription is finite and bounded separately.

## 4. Size and limits

Summing variances for the orthonormal canonical pairs gives an upper bound proportional to
$$
 \frac{1}{\Omega N}\left(1+\sum_{q\ne0}(1+|q|^{-2})\right)=O(1/\Omega)
$$
for the volume average of the entrywise variances of any fixed finite collection of these linear fields and derivatives on the active interval. The adapted harmonic envelopes also give an absolute Fourier bound on each chain, so no averaging over a macroscopically empty transverse area is required to obtain this order. The constant is not numerically bounded here. This is a uniform size estimate, not a guarantee of small gravitational backreaction at the chosen parameters.

The finite span is selected using the action and the final observation band. It is a possible effective representation, not a dynamically selected vacuum, a quantum state with sharp zeros on discarded canonical pairs, or a local regulator for all fields. No finite energy or gate budget for the observer's preparation follows from counting oscillators. A derivation of the retained sector from the same autonomous material dynamics remains open.
