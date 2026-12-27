# How much must the reference gravitate?

**Daniel John Murray · The Bounded Observer · R238 · A sharp resource bound under stated symmetries**

[Guide](README.md) · [Clock model](Crossing.md) · [Finite tests](reference.py) · [Numbers](reference.txt) · [Explore](index.html)

## 1 · One decision and its constraints

A phase between two opposite rotations carries one sign. Reading it requires a comparison. What if the object used for that comparison is also matter in the universe? We calculate an energy cost and the associated effect on the longitudinal geometry. The price can fall sharply when the two instruments are prepared together.

Use the two pointer states $|+\rangle,|-\rangle$ of the [clock construction](Crossing.md), with integer charges $+N,-N$ and physical momenta per reference volume $+1,-1$. Set $\epsilon=\hbar/V=1/N$. The incident sign $m=\pm1$ has equal prior probabilities. The only outputs available to the decision are **pointer and reference**. No clock position, frequency label, wave or geometric output may be used as an extra reference.

Let the reference have commuting observables for integer charge $Q$ and reduced energy coefficient $E$. Use a discrete joint spectrum with finite-dimensional eigenspaces and the inertia normalization

$$
 E\ \ge\ Q^2/(2N^2).
$$

Our examples have this property in the specified units. Changing the inertia, charge unit, or size of an internal circle changes the energy scale. The actual reference term in the Hamiltonian per volume is $E/(bt)$.

Grant any binary decision effect on the two instruments commuting with both the **total** charge and their total **free** energy coefficient. The latter reduces to conservation of $E$ within the pointer pair since its two kinetic energies are equal. This models comparison without an external angle zero or borrowed free energy. It is an explicit restriction on operations. Simultaneous rotation averaging may be performed at preparation since it does not affect these tests. A product preparation can still specify a relative phase. Independent randomization of both angles would erase it. A signed measurement uses a handedness convention. [The two-record construction](Flag.md) explains the reflection obstruction and removes the need for an absolute sign.

Fix the same initial wave, clock and $b$ preparations as in the clock model, independent of the two instruments except for the unknown input sign of the wave. No sign-dependent side information. The initial state of the pointer and reference may be a product, a mixture of products, or a joint state as separately indicated. We count all runs. Arbitrary invariant terminal effects and the ability to prepare the stated states are grants, not implementations of their gates.

## 2 · The exact finite decision rule

At a given final area time define

```math
 z=\int |a(b)|^2
 \langle\psi_-(\log t/b),\psi_+(\log t/b)\rangle\,db,
 \qquad d_N=|\mathrm{Im}\,z|.
```

Here $a(b)$ is the normalized initial geometric wave function, and $\psi_\pm$ are the clock packets for the two values of $k=sm$ from Crossing. The inner product is conjugate linear in the first argument. The two sign inputs multiply the pointer off-diagonal block by $z$ and $\overline z$ after tracing out the other systems, within each reference energy block. The free phases of the reference cancel there. The clock proof implies

$$
 1\ge d_N\ge 1-2(84/N)^2
$$

throughout its read interval. Indeed with a freely readable balanced pointer, the fixed ideal sign basis succeeds with probability $`(1+\mathrm{Im}\,z)/2`$ in the stated phase convention.

For an initial joint density operator $\rho$ denote by $\rho_{+-}$ its off-diagonal block on the reference. Let $\Pi_{e,q}$ project to energy $e$ and charge $q$. The exact optimum within the stated measurements is

```math
 P_*=\frac12+d_N\sum_{e,q}
 \left\|\Pi_{e,q}\rho_{+-}\Pi_{e,q+2N}\right\|_1 .
```

To prove this, discard matrix elements between distinct conserved labels. The two sign outputs then differ only by off-diagonal blocks coupling $|+,q\rangle$ to $|-,q+2N\rangle$. Each difference block is $`2i\mathrm{Im}\,z`$ times the displayed compression, up to complex conjugation, and the opposite block is its adjoint. A matrix with off-diagonal blocks $B,B^\dagger$ and zero diagonal has eigenvalues given by positive and negative singular values of $B$. Taking the positive spectral projection in each conserved subspace maximizes the difference of the two event probabilities. The equal-prior excess over one half is one fourth the trace norm of the state difference. This gives the formula, including degeneracy. Countably many blocks follow by trace norm approximation.

## 3 · Best possible independent reference

In a product preparation with a balanced pure pointer the last sum is half the reference coherence

```math
 C=\sum_{e,q}\|\Pi_{e,q}\rho_{\rm ref}\Pi_{e,q+2N}\|_1 .
```

A general product has pointer off-diagonal magnitude at most one half. For fixed energy $e$, connect the occupied charge spaces if their charges differ by $2N$. Each connected component is a path. If its longest path contains $k+1$ vertices then

```math
 P_*\le \frac12\left(1+d_N\cos\frac{\pi}{k+2}\right).
```

For the proof, take a pure reference first. In a connected component let $a_j$ be the norm of its charge component at vertex $j$. Then $C$ receives $\sum a_j a_{j+1}$. The symmetric path matrix has off-diagonal elements $1/2$ on neighbours. On a path of length $k+1$ vertices, substitution gives eigenvectors $\sin((j+1)l\pi/(k+2))$, for $0\le j\le k$ and $1\le l\le k+1$, with distinct eigenvalues $\cos(l\pi/(k+2))$. The largest corresponds to positive sine weights. Disjoint paths contribute by their probabilities. Convexity gives the same bound for mixtures. It is attained by one normalized sine vector on a longest path and the block decision of section 2.

A single free circle has energies $q^2/(2N^2)$. The two adjacent charges have equal energy only for $q=-N$. The longest path is a pair. Thus a separate circular reference gives **at most 75%** even with arbitrarily high mean energy in that circle. For a unit two-sphere use its angular Laplacian with integer degree $l$ and magnetic labels $-l,\ldots,l$. At energy $l(l+1)/(2N^2)$ the path has $\lfloor l/N\rfloor+1$ vertices. The sphere can exceed the circle's limit. What matters is its charge spectrum at fixed energy. This does not identify the geometry of ordinary space.

## 4 · A sharp energy frontier, including mixed preparations

Write
$$
 e_k=k^2/2,\qquad c_k=\cos(\pi/(k+2)),\qquad k=0,1,\ldots
$$
and let $F$ join the points $(e_k,c_k)$ by straight lines. Then for **every separable preparation**, with mean reference coefficient $\overline E$,

```math
 \boxed{P_*\le \tfrac12(1+d_N F(\overline E)).}
```

A path with $k$ steps spans $2Nk$ units of charge. One end must have magnitude at least $Nk$, hence energy at least $e_k$. The bound at fixed energy follows from section 3. The function $\cos(\pi/(x+2))$ is increasing and concave for $x\ge0$ by differentiation. Its increments decrease while the steps in $e_k$ grow. Thus $F$ is increasing and concave. Apply the mean inequality to the reference energy blocks and then to mixtures of product preparations. For general separable states first truncate to finitely many reference energy shells by local projection, where separability is preserved and the subnormalized bound follows by convexity. Remove the truncation using trace norm convergence, convergence of the finite energy means and continuity of the frontier. The underlying assumption that $d_N$ is independent of the instruments' preparation matters.

**Saturation with one fixed flat target.** Use a reference of five independent unit circles, with $Q$ the momentum label of the first circle. At energy $e_k$ choose the first labels $q_j=N(2j-k)$, $0\le j\le k$. The other four momentum labels must have squares summing to
$$
 (kN)^2-q_j^2=4N^2j(k-j).
$$
This is a nonnegative integer. Lagrange's four-square theorem supplies the labels. [Lean](Record.lean) constructs their existence from Mathlib for all $N,k,j$ with $j\le k$. Thus every energy vertex can be saturated with the same target and the same charge convention. Mix the two neighbouring shells to attain the straight segment. The blockwise invariant measurement can optimize both simultaneously. No extra dimension of physical spacetime is needed. The four auxiliary phases are material coordinates. Mixing the four auxiliary momentum labels within an energy shell is granted. If all four auxiliary momenta are also separately conserved by the measurement, each such block returns to the single circle ceiling. We do not claim that five circles are minimal.

The price of high accuracy is steep. In the ideal limit $d_N\to1$, with probability target $1-\delta$, the least possible separable mean energy behaves as $\pi^2/(8\delta)$ for small $\delta$. This uses $1-c_k\sim\pi^2/(2k^2)$ and the ratio $e_{k+1}/e_k\to1$. Take the large-$`N`$ limit first. A fixed $d_N<1$ limits attainable accuracy regardless of energy. If the reference has an additional uncharged rest cost it must also be included in the geometry.

## 5 · What an initially shared state changes

With one circular reference prepare
$$
 \frac{|+,-N\rangle+|-,N\rangle}{\sqrt2}.
$$
This state has total charge zero, exact reference energy $1/2$, and no dependence on the wave sign. Its optimum is $(1+d_N)/2$. Both the preparation and the comparison commute as density operator and effects with the two conserved quantities. The ideal measurement at $\gamma=\pi/4$ is the comparison of opposite relative phases in this two-dimensional block. It needs no absolute angle zero.

At mean reference energy at most $1/2$, every separable state has success at most $1/2+d_N/4\le3/4$. For $N\ge169$ the pulse estimate guarantees success above $3/4$ with the joint preparation. Subject to the calibrated source, energy, symmetry, initial independence from the other systems and readout menu, this gives an entanglement witness. It would be invalid with an extra reference hidden in the measuring device. The shared state itself costs preparation. Initial entanglement can store a comparison that is expensive to reconstruct separately.

## 6 · The same coefficient changes the geometry

Compare with the reference term removed, at the same initial $b$ distribution, wave, pointer and clock data, and same area time. The reference unitary at fixed $b$ is exactly $\exp(-iE\log t/(b\epsilon))$. Differentiating with $D=-i\epsilon(b\partial_b+1/2)$ gives the Heisenberg difference
$$
 D_{\rm with}(t)-D_{\rm without}(t)=(\log t)E/b.
$$
Define both operators on a common space by making the reference a spectator in the second calculation. This identity holds on smooth compactly supported geometric data and finite energy shells and gives the mean shift when finite. In a product with the initial geometry, the extra expected dilation is $`\overline E\,\langle 1/b\rangle\log t`$. This is the change of a symmetrized longitudinal log-size variable times the clock momentum. It is not a fractional change in mean proper volume.

Thus in this reduced dynamics the same energy budget sets a sharp accuracy bound for separable preparations and a term in the gravitational response. This comparison holds the rest of the specified canonical data fixed, allowing the constrained area momentum to adjust. It is not a claim that all quantum correlations reduce gravity.

## 7 · A missing operation can erase the advantage

The effect conserves the free coefficient. Requiring a pointer and reference effect $M$ to commute globally with the interacting $A$ as well would impose $g_0 L_x[p_R,M]=0$. This eliminates the useful block. On the late prepared state the norm of the interacting commutator applied to that state is at most $`2\epsilon\|g_0\|_\infty(84/N)`$, since the comparison packet has exited. The free and interacting requirements are distinct.

Invariant effects may still be difficult to build. The comparison transfers $2N$ integer units between pointer and reference. If every allowed effect $M$ has Fourier bandwidth strictly below $2N$ in the pointer angle, its off-diagonal block is zero. Both signs give exactly the same output.

More generally suppose $`\|[p_R,M]/\epsilon\|\le B`$ on the pair for all permitted effects. Since $p_R$ has eigenvalues $+1,-1$, the off-diagonal norm is at most $B/(2N)$. The sign decision advantage is at most $d_N B/(2N)$ by pairing the off-diagonal blocks with $`\|\rho_{+-}\|_1\le1/2`$, a consequence of positivity. A fixed bound of this kind makes the advantage vanish.

For a unitary comparison followed by a terminal flag commuting with the initial pointer momentum, the Heisenberg commutator bound is at most twice the integral of $`\|[p_R,H_{\rm gate}]\|/\epsilon^2`$ over the gate time. Differentiate $U^\dagger p_R U$ and commute its change with the pulled-back flag. This estimate permits a drive with bounded angular derivative of its Hamiltonian over a fixed time. It is a necessary transfer test and does not prove a universal gate-time obstruction. A gate supplying an uncounted reference or violating energy symmetry changes the problem.

The angular phase preparation and gathering of the collective readout from the extended apparatus need a microscopic implementation. The result classifies what the stated algebra can do. It does not show that a pointlike observer can reach it.

## Context

For quantum reference frames and charge blocks see [Bartlett, Rudolph and Spekkens](https://arxiv.org/abs/quant-ph/0610030). The path spectrum and four-square identity are established mathematics. The calculation here concerns their joint consequences in the specified clock and gravity model. It is a draft for critical review.
