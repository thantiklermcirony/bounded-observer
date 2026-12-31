# How long must a link stay the same for an observer to know what survived?

**Daniel John Murray · Bounded Observer R520 · 31 December 2026 · Written theorem for review**

[Guide](README.md) · [Three contrasts in a qubit](Blind.md) · [Optimal readout for one pair of examples](Power.md) · [Checks](rank.py)

## The result

Two observers have named $k$ independent distinctions at departure. They want to rule out the possibility that **every** transfer loses at least one distinction. Which distinction disappears can change on each occasion. What they can afford to repeat before that change matters more here than how many observations they can make over a lifetime.

**The worst-case number of uses within one unchanged context is exactly $2k$.** Below it, even the complete probability law of every available transcript can be the same in a world where a distinction always disappears and a world where all survive on every occasion. At it, a signed statistic has expectation zero in the first case and strictly positive in the second.

**If the input and output have $k$ calibrated coordinates and the determinant is promised nonnegative, the sharp number is $k$.** A fixed choice of coordinate names alone does not give this promise.

These are thresholds for identifiability of probability laws. Repetition of many independent contexts can be needed for confidence. Without quantitative separation, finitely many samples cannot in general certify an exact zero. No implication about the dimension of space, the existence of life, or the persistence of every unobserved object follows.

## 1. Model

A context chooses a channel or linear record transfer once. The observer gets fresh independent uses of that map conditional on the choice. They may change the inputs between uses. Stable preparations and comparisons let them probe its real action $A$ from a named $k$-dimensional contrast space to the observed output. A contrast is a signed difference of preparations with total weight zero. We assume the output comparison is a known positive definite bilinear form, or use calibrated coordinates with ordinary dot product. A change of positive definite form rescales volumes but cannot change the rank.

For the lower bound the hidden contexts are redrawn independently between blocks. No flag, implementation, inverse, or measured environment reveals the choice. Inside a block the observer has ordinary input-output access to a quantum channel. Arbitrary input states, auxiliary memories, joint measurements, feedback and adaptive stopping are allowed up to the stated number of calls. A coherent controlled implementation with extra information about a realization is a different resource.

The question concerns the chosen contrasts. Erasure outside their span is allowed. Full rank can coexist with substantial noise. An invertible linear image need not be physically reversible or able to transmit entanglement.

## 2. Why twice the number suffices

Let $`K=A^*A`$ in orthonormal input coordinates, using the measured output pairing for the adjoint. Each entry is a comparison between two transported contrasts. To read it, independently draw one of the two preparations in each contrast with equal probability, multiply the comparison sign by the two drawn signs and multiply by four for unit differences. Adjust for known scale factors.

Pick a uniform permutation $\pi$ of the $k$ inputs. Estimate each $K_{i,\pi(i)}$ once using a distinct pair of calls. Multiply the $k$ estimates by one another, the permutation sign and $k!$. Conditional independence gives conditional expectation

```math
Q(A)=\det(A^*A).
```

This is the squared volume, nonnegative in every context. Its expectation vanishes exactly when $A$ loses rank almost surely. A positive value proves that some full-rank transfers occurred with positive probability. Under the two extreme promises it distinguishes the alternatives. Intermediate mixtures need separate interpretation.

When the determinant sign is supplied and the output has $k$ coordinates, draw a permutation and estimate one signed matrix entry per call by comparing to a calibrated local readout. This gives an unbiased estimate of $\det A$ with $k$ calls. The same positivity argument now applies. The shortcut depends on both the common orientation and the separate readout of individual coordinates.

## 3. A hidden phase that defeats every shorter test

Fix $k\ge1$, let $\beta=\pi/(2k)$ and index $j=0,\ldots,k-1$. Introduce the real gains

$$
a_j(\theta)=\sin\beta\ \sin(\theta+\pi j/k).
$$

Their absolute values sum to at most one. The sum of absolute sines is periodic with period $\pi/k$. On $[0,\pi/k]$ all terms are nonnegative, and summing a geometric progression gives $\cos(\theta-\beta)/\sin\beta$ before the prefactor. Also

```math
\prod_j a_j(\theta)=2^{1-k}(\sin\beta)^k\,\sin(k\theta)
```

by factoring the $`k`$th roots of unity. The phase simply indexes maps. It need not correspond to a physical rotation or to any spatial direction.

Choose $d$ a power of two with $d^2-1\ge k$. Use any $k$ different nonidentity Hermitian tensor-Pauli matrices $P_j$. In particular $d=2$ suffices for $k=3$. Implement

$$
\Phi_\theta(X)=\mathrm{Tr}(X)I/d+
\frac1d\sum_j a_j(\theta)\mathrm{Tr}(P_j X)P_j .
$$

With probability $|a_j|$, measure $P_j$ and prepare the normalized eigenspace $(I\pm P_j)/d$, choosing the measured sign times the sign of $a_j$. With leftover probability return $I/d$. This gives exactly the displayed map and is a quantum channel even in the presence of an arbitrary reference. Every call uses fresh internal randomness. Only $\theta$ is held fixed. On the contrasts $P_j/\sqrt d$ the transfer is diagonal with gains $a_j$. In the same coordinates the input and output comparison is known.

Draw $\ell$ uniformly from $0,\ldots,m-1$ in each context.

| Promise | Always loses a direction | All $k$ survive |
|---|---|---|
| Unrestricted, $m=2k$ | $\theta=2\pi\ell/m$ | $\theta=\beta+2\pi\ell/m$ |
| Nonnegative determinant, $m=k$ | $\theta=2\pi\ell/m$ | $\theta=\beta+2\pi\ell/m$ |

At every unshifted point exactly one sine is zero. At every shifted point the least absolute gain is $\sin^2\beta$. In the second row the product is positive at every shifted point. In the first row its sign alternates. The laws differ on the proposed volume readout by $2^{2-2k}(\sin\beta)^{2k}$ in the first row and $2^{1-k}(\sin\beta)^k$ in the second.

**Why any shorter experiment is blind.** The channel itself is affine in sines and cosines of $\theta$, even though the internal sampling construction uses absolute values. On a specified transcript keep the unnormalized state, so there are no divisions by branch probabilities. Fixed intermediate operations are linear. Each use of the channel increases the largest absolute Fourier frequency by at most one, including on an entangled input. Adaptive choices are fixed on that transcript. A probability from $l$ calls is consequently a trigonometric polynomial of degree at most $l$. The same argument applies to general measurement events by linearity and integration, or by expanding a finite-dimensional tester in matrix entries.

For $`0<|r|<m`$ and any offset $u$,

$$
\frac1m\sum_{\ell=0}^{m-1} e^{ir(u+2\pi\ell/m)}=0.
$$

Only the constant term survives for $`l<m`$. Both ensembles therefore give the same law for every such test. The argument holds for each matrix element of the conditional output state as well. Averaging a block gives identical transformations on any surviving observer memory. Fresh independent phase draws then give identical laws over any number of blocks by induction. The first possible surviving frequency is precisely $m$. The volume statistics attain it.

This is also an obstruction for ordinary classical records. Replace the Pauli matrices by $k$ distinct nonconstant sign characters on a uniform alphabet of size $2^k$, use diagonal probability matrices and the same preparation rule. The rank statement already occurs with completely classical randomization.

## 4. Consequences and limits

For three contrasts in a qubit the least surviving gain in this example is $1/4$. The two phase grids have gain *magnitudes* given by permutations of $(\sqrt3,\sqrt3,0)/4$ and $(2,1,1)/4$. Randomizing signs and permutations further gives the separate example in [the drift study](Blind.md). The [power calculation](Power.md) refers to that symmetrized pair, with its own specified observation resources.

For a full $d$-level carrier of power-of-two dimension, preserving every trace-zero direction gives $k=d^2-1$. One qubit needs six calls in the unrestricted worst case, two qubits thirty, three qubits 126. Here “needs” concerns worst-case identification over hidden ensembles with exact transcript probabilities. It is not a requirement on a fixed channel that remains available throughout tomography.

The same construction gives a threshold $2r$ for testing whether rank ever reaches $r\le k$ in the corresponding unrestricted class. Sum the principal $r$-minors of $K$ for the upper test and pad the $r$-gain lower examples with inactive inputs. Positivity prevents cancellation across contexts in the sum. To compare two particular worlds an easier operation may suffice.

The physical constraint is the number of uses for which the hidden map stays the same. A larger archive of unrelated contexts cannot make up for missing one of those uses in these examples. If the link changes inside a block, the products can combine different maps and the conclusion can fail. This gives a concrete limit on what an observer may infer from repeated agreement.
