# Can the readers establish that a record stayed still?

**Daniel John Murray · Bounded Observer R543 · A finite trace inequality**

[Matrix checks](tree.py) · [Replay](tree.txt) · [Formal statements](Archive.lean) · [Physical inference](Dynamics.md) · [What if only the answer is stable?](Wait.md)

A counter can change while always giving the same answer. That distinction matters if we want to learn the dynamics of an unknown physical carrier from the reliability of its records. Here we give sufficient tests for stability of the carrier itself. The initial record may be mixed. The argument starts without a clock, an energy spectrum, a spatial metric, or a division into laboratories.

**Main conclusion.** Suppose $N$ equally frequent labels can be read from the same finite system. Other checks agree with the records, and their combined trace is at most $N$ in the precise sense below. If every test passes, each label occupies one fixed pure state across the entire sampled ensemble. This includes any unobserved interventions or waiting times present in that ensemble. There is an explicit tolerance when the tests sometimes fail.

One way to meet the trace condition is through a connected set of readers. Choose a first reader of dimension $N$. For each new reader, an earlier reader predicts a complete basis outcome at the new one. Use one such check per new reader on fresh trials. The predictions can concern auxiliary correlations, even if no pair knows the stored message. The final read of the label is a separate test.

## 1. Inputs and the link to the One Law

In the [One Law representation](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/one-law-2026-12-17/formal) reversal becomes adjoint and the return weight of a word is the ordinary, unnormalized matrix trace. In that setting $w(K^\dagger K)$ is a return weight for a trip and its reversal, extended linearly to combinations of trips. The identity weight counts the representation dimension. We use that trace normalization.

We additionally assume preparations represented by positive matrices of trace one, tests by positive contractions, and outcome probabilities by the trace pairing. The theorem applies to any such finite representation. To infer a return weight from the original words, the specified operators must belong to that represented algebra and their coefficients must be known. Existence of the representation does not itself implement the tests or provide a trusted preparation.

Let $\sigma_q$ be the conditional state for label $q$, averaged over the hidden history. This could mean a mixture over ages, repeats, environments or device choices **on the declared system**. All tests address this same ensemble. Select the test independently of the preparation. Label effects $M_q$ sum to at most $I$, with an inconclusive read counted as an error. Other checks use common effects $0\le A_j\le I$ for $1\le j\le m$. Define

$$
 K=A_m\cdots A_1,\qquad B=\mathrm{tr}(K^\dagger K),\qquad
 \mathcal P=\frac1N\sum_q\mathrm{tr}(\sigma_q^2).
$$

Here $B$ counts how much squared matrix norm survives these tests in the chosen order. It need not be an integer. The observed quantity is the **sum** of the error probabilities on fresh trials,

$$
 s=\frac1N\sum_q\left[1-\mathrm{tr}(\sigma_q M_q)+
 \sum_{j=1}^m(1-\mathrm{tr}(\sigma_q A_j))\right].
$$

The ordered product is a proof device. There is no requirement to apply noncommuting tests to a single copy. Calibration of $B$ needs an independent argument. For instance, with a known dimension $D$ a maximally mixed input and consecutive successful filters with Kraus matrices $A_j$ give probability $B/D$. A single instrument whose outcome has effect $A_j$ need not have that Kraus matrix.

## 2. Trace bound

For $s\le1$,

$$
 \boxed{\frac{B}{N}\mathcal P\ \ge\ \left(\frac{1-s}{1+s}\right)^2 .}
$$

With $B\le N$ and $s=0$ we must have $B=N$ and $\mathcal P=1$. Each $\sigma_q$ has rank one. Perfect label discrimination makes their supports mutually orthogonal. Every member of a given label's mixture agrees with that pure state almost surely, since its positive weight on the orthogonal complement averages to zero. More precisely the common unit-eigenvalue space of the $A_j$ then consists exactly of these $N$ directions. The product acts as identity there, exhausting its trace budget. This forces it to annihilate the orthogonal complement. If $`B<N`$, the observed error must be at least $(1-\sqrt{B/N})/(1+\sqrt{B/N})$.

**Proof.** Work with the real part of the Hilbert–Schmidt inner product on the direct sum over $q$. Take the unit vector of blocks $`u_0=(\sqrt{\sigma_q/N})_q`$. Apply the effects $A_1,\ldots,A_m$, then the block effect $M_q$, by left multiplication. Call these positive contractions $X_j$ and write $u_j=X_j u_{j-1}$ and $`x=\mathrm{Re}\,\langle u_0,u_{m+1}\rangle`$. We have $\sum_j\langle u_0,(I-X_j)u_0\rangle=s$.

For any real $a$, complete the square in the positive form $I-X_j$ on $a u_0-u_{j-1}$. Since $I-X_j\le I-X_j^2$,

```math
 2a\mathrm{Re}\,\langle u_0,u_{j-1}-u_j\rangle
 \le a^2\langle u_0,(I-X_j)u_0\rangle
   +\|u_{j-1}\|^2-\|u_j\|^2 .
```

Summation and $`x^2\le\|u_{m+1}\|^2`$ give $2a(1-x)\le a^2s+1-x^2$. Put $r=(1-s)/(1+s)$ and choose $a=1+r$. Using $(1+r)^2s=1-r^2$ gives $2(r-x)+(x-r)^2\le0$. Hence $x\ge r$. This step uses the same kind of telescoping estimate as the quantum union bound of [Gao](https://arxiv.org/abs/1410.5688) and [O’Donnell and Venkateswaran](https://arxiv.org/abs/2103.07827).

On the other hand,

```math
 x=\frac1N\sum_q\mathrm{Re}\,\mathrm{tr}(\sigma_q M_q K)
 \le\sqrt{\mathcal P}\sqrt{\frac1N\mathrm{tr}\,
 K^\dagger\left(\sum_q M_q^2\right)K}
 \le\sqrt{\mathcal P B/N}.
```

This is Cauchy–Schwarz and $\sum M_q^2\le I$. Combining proves the bound. The proof uses no commutation between tests. A common change of representation preserves the entire argument.

**Formal scope.** In [Lean](Archive.lean), record_from_squares proves the normalized inequality from finite real arrays. To instantiate its first two arrays concatenate the real and imaginary coordinates of $(I-X_j)^{1/2}u_0$ and $(I-X_j)^{1/2}u_{j-1}$ indexed by step. Its second pair of arrays concatenates $\sigma_q/\sqrt N$ and $M_qK/\sqrt N$. The construction of these arrays, the trace identities and physical interpretation are written arguments. The general scalar budget, purity, dispersion and spectral implications are separate statements.

## 3. How a connected comparison supplies the budget

Here we do assume a tensor decomposition into readers. Choose any rooted spanning tree. A vertex can be any finite dimension. Its parent guesses the outcome of a complete rank-one basis measurement of that child. For a parent measurement with guess effects $L_b$, $\sum_b L_b\le I$, the pass effect is

$$
 A=\sum_b L_b\otimes |b\rangle\langle b|.
$$

Each check may choose its own basis and measurement. Order the proof factors so each edge appends a new child, with identities elsewhere. Then $`\mathrm{tr}_{\rm child}(A^2)=\sum_b L_b^2\le I`$. For the previous product $K_0$ on the existing readers,

$$
 \mathrm{tr}[(K_0^\dagger\otimes I)A^2(K_0\otimes I)]
 \le\mathrm{tr}(K_0^\dagger K_0).
$$

Start at the root identity. Thus $B$ is at most the dimension of the root, irrespective of branching or the number of readers. Only the partial-trace bound is necessary for this argument. An unresolved child multiplicity $g$ can instead cost a factor of $g$. Unchecked registers also multiply the budget.

For example, each of three readers has three levels. Two pair tests check whether a root outcome predicts the two other outcomes in specified bases. A separate test reads one of three labels, with the alphabet fixed. If each test has error at most 0.1 percent, $s\le0.003$ and the mean purity is at least 0.9880717, rounded. This is an ensemble mean. A bound for one particular label must allow the other labels to have performed better.

**The hidden-memory control.** Append a two-level maximally mixed spectator and let every test ignore it. The error can remain zero while purity halves and $B$ doubles. No amount of repeating the visible measurements alone can exclude that extra degree of freedom. The conclusion applies to the system for which the trace budget was justified.

## 4. The clock enters after the bound

Let each conditional state be a mixture of histories $\rho_{qh}$. The mean purity equals the mean overlap $\mathrm{tr}(\rho_{qh}\rho_{qh'})$ of two independent histories conditional on the same label. With $B\le N$ their mean squared Hilbert–Schmidt distance is at most

$$
 2(1-\mathcal P)\le \frac{8s}{(1+s)^2}.
$$

Now suppose histories are different waiting times under any fixed finite Hamiltonian. Exact zero error with a waiting distribution whose support contains an interval forces the same pure projector throughout the interval by continuity. Unitary time differences then give stationarity at all times. Alternatively the infinite continuous-time average removes all unequal-energy matrix elements. A pure average has support on only one energy, even if it is degenerate. Sampling only at scheduled ticks does not suffice. The [script](tree.py) exhibits exact revivals giving sampled purity one while the continuous mean state has purity one half.

For a finite waiting distribution with characteristic function $\phi$, let $\kappa$ bound $|\phi((E-E')/\hbar)|^2$ over distinct occupied energies. If $\kappa<1$, the infinite-time mean purity $\mathcal P_\infty$ obeys

$$
 1-\mathcal P_\infty\le\frac{1-\mathcal P}{1-\kappa}.
$$

Indeed in energy coordinates the squared off-block entries contribute at most $\kappa$ times their initial weight. A uniform wait of duration $T$ gives $\kappa\le\min(1,(2\hbar/(T\Delta E))^2)$ when $\Delta E$ is a known positive lower bound on distinct gaps. The bound may be useless if splittings are unresolved.

## 5. Working backwards to dynamics

Run this test separately on each complete alphabet. Require additionally that all proper two-reader quantum reductions hide the message within an alphabet and that the different alphabets are perfectly distinguishable together. Neither additional property follows from a high score on the three tests. In the exact unknown-age case, purity and stationarity are now **derived**. With three independent readers, common dimension $d$ and simple free spectra, [the inverse theorem](Dynamics.md) gives $3k\le2d$ for $k$ alphabets. Equality selects three levels, two alphabets and common centered spectra. If only readability is known, [the moving alternative](Wait.md) survives in dimension three.

A quantitative link is also possible. Suppose the launch alphabets already obey exact purity, hiding and orthogonality. Use two alphabets with $d=3$ and total error at most $s$ in each. For an infinite wait, at least one launch in each alphabet has energy distribution with largest mass at least $((1-s)/(1+s))^2$, since the sum of squared masses is bounded by the largest. If the full energy range is $W$, its energy standard deviation is at most $2W\sqrt{s}/(1+s)$ by measuring deviations from that most occupied energy. This supplies the spread input to section 4 of [Dynamics](Dynamics.md). Finite resolution further divides the bound by $\sqrt{1-\kappa}$. These estimates do not bound unknown interactions.

The argument explains how a fixed record can be certified under a capacity constraint. It leaves the origin of that constraint, the choice of tests and the physical status of the generator as separate questions. A classical memory with one distinct deterministic state per label can satisfy the trace bound too. The hiding, dynamical and interference tests carry additional content.
