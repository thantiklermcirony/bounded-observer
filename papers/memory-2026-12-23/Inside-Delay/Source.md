# One contact, two progressions

**Daniel John Murray · Bounded Observer · 23 December 2026**

[Overview](README.md) · [Reused population](Room.md) · [Finding the interaction](Law.md) · [Lean guide](Checks.md) · [Numerical record](source.txt)

## 1. Which reference belongs in the clock test?

[R17 and R18](https://github.com/thantiklermcirony/bounded-observer/tree/45f7fcb7d82ac498b1d0f46e1cc5905a28d626a8/papers/memory-2026-12-23) tested an energy law given a reference distribution. Here we ask when the same interaction can select an additive observable and generate a reference. We assume two isomorphic three-level quantum systems, a choice of how their factors correspond, and the interaction

$$
a=|11\rangle,\qquad b=(|02\rangle+|20\rangle)/\sqrt2,\qquad
V=|a\rangle\langle b|+|b\rangle\langle a|.
$$

Use $N=\mathrm{diag}(0,1,2)$ as a label. We have yet to identify energy. A nonconstant Hermitian single-site $A$ conserved additively satisfies

$$
[A\otimes I+I\otimes A,V]=0
\quad\Longleftrightarrow\quad A=uI+vN.
$$

For a density matrix $\rho$ the corresponding condition on independent identical preparations is

$$
[\rho\otimes\rho,V]=0
\quad\Longleftrightarrow\quad
\rho=\mathrm{diag}(p_0,p_1,p_2),\qquad p_1^2=p_0p_2.
$$

Neither condition assumes diagonality. To see this, commute a matrix $M$ with $C=\sqrt2 V$. Outside the three rows $11,02,20$ its column $11$ must vanish and the sum of its columns $02,20$ must vanish. For the additive matrix these restrictions kill the off-diagonal entries by Hermitian symmetry. For the product matrix they give $\rho_{01}^2=\rho_{21}^2=0$ and $\rho_{00}\rho_{02}=0$. Positivity gives $|\rho_{02}|^2\le\rho_{00}\rho_{22}$, including a zero corner. Now the diagonal entries at $11,02,20$ must coincide, which is also sufficient. [PairSource.lean](PairSource.lean) checks these implications with the zero-corner condition stated separately.

Thus for positive probabilities, $p_0>p_1$ and an increasing energy assignment, the same contact gives

$$
E_i-E_0=c\log(p_0/p_i),\quad
c=(E_1-E_0)/\log(p_0/p_1)>0.
$$

[Prepare.together](Prepare.lean) checks the implication for both matrices at once. Reversing the population order changes the sign for fixed energy order. A uniform reference corresponds to zero inverse temperature and cannot recover a nonzero gap from a finite $c$. The endpoints are pure. Identifying the conserved variable with the free generator, orienting it and fixing its scale still require independent information.

More generally, for a faithful product, commuting with $\rho\otimes\rho$ is equivalent to commuting with its logarithm, $\log\rho\otimes I+I\otimes\log\rho$. Whenever there is only one additive Hermitian direction besides the identity, this fixes the family of faithful stationary products. It says nothing by itself about attraction or the value of the conserved mean.

## 2. Prepare the reference dynamically

Use $U=\exp(-i\theta V)$ with fixed $s=\sin^2\theta>0$. Each round takes two independent copies of $\rho$ and returns one marginal $\rho'$ of $T=U(\rho\otimes\rho)U^\dagger$. Both marginals coincide by exchange symmetry. We analyse the contact in isolation. A commuting identical free rotation can be removed in a rotating frame.

The conserved difference $d=p_0-p_2=1-\mathrm{Tr}(\rho N)$ fixes the outer probabilities as $(1-x\pm d)/2$ when $x=p_1$. For diagonal inputs the dark antisymmetric state stays put. Rotation of $a,b$ changes the population at $11$ by $s(p_0p_2-x^2)$, precisely the change in the marginal middle probability. Partial tracing the remaining exchange coherence gives zero. Therefore

```math
x'=x-s(x^2-p_0p_2),\qquad
x_*=\frac{\sqrt{4-3d^2}-1}{3}.
```

The nonnegative root lies in the physical interval since the imbalance is increasing and changes sign between $0$ and $1-|d|$. Factoring the difference gives

```math
x'-x_*=(x-x_*)\left[1-s\left(\frac12+\frac34(x+x_*)\right)\right].
```

The bracket has magnitude at most $1-s/2$ since $0\le x\le1$ and $`0\le x_*\le1/3`$. [Prepare.lean](Prepare.lean) checks the root, factor, contraction and iterated estimate conditional on the recurrence.

**A deliberately matched example.** Start at $(33,4,24)/61$. Its difference $9/61$ was chosen to match the earlier example. The root is $20/61$ and the outer weights follow. No late population is estimated from data. At full transfer the first middle reading is $4/61+776/3721$. After four rounds it is 0.3278686350, within 0.00000022 of the limit. This explains how the earlier reference can arise within the model. It is a retrospective construction.

## 3. Initial coherence and the entropy account

This part is a written argument. For von Neumann entropy, invariance under the joint unitary and equality of the marginals give

```math
2(S(\rho')-S(\rho))=I(1:2)_T\ge0.
```

Equality holds precisely when $T=\rho'\otimes\rho'$. We show this forces $\rho'=\rho$. The untouched diagonal entries at $00$ and $22$ fix $p_0,p_2$ by nonnegativity, hence $p_1$. Matrix elements between $00,01$ and between $12,22$ then fix $\rho_{01},\rho_{12}$. If the corresponding diagonal vanishes, positivity already forces the entry to vanish. The element between $01,21$ fixes $\rho_{02}$ when $p_1>0$. If $p_1=0$ and $p_0p_2>0$, the outgoing population at $11$ is $s(p_0p_2+|\rho_{02}|^2)>0$, contradicting product equality. The other cases are pure endpoints.

The three eigenphases of $U$ are distinct when $s>0$, so commuting with $U$ is equivalent to commuting with $V$. The only zero-increase state at each $d$ is the unique product solution above. Entropy along the orbit increases to a finite limit. Every cluster point has zero increase by continuity. Compactness gives convergence of the whole sequence, including rank-deficient inputs. The diagonal contraction rate need not apply to coherences. [One near-endpoint calculation](source.txt) retains over 99.9% of the initial trace distance after 50 rounds.

An implementation by disjoint binary trees uses $2^j$ independent inputs for one output at depth $j$. Unused outputs can be retained. The global unitary conserves entropy, with the local entropy gain accounted for by correlations. Reusing the same two members can simply oscillate. [The finite-group alternative](Room.md) uses random contact and dephasing instead of fresh copies. Those resources matter.

## 4. Can the laboratory find this contact?

[The calculation](source.py) simulates the [field test](Law.md) with the hidden answer $K=0.7(N\otimes I+I\otimes N-2I)+V$. It fits all 80 traceless Hermitian coefficients from three response matrices and the applied fields. The fields are zero, a diagonal bias with entries $-4,\ldots,4$, and simultaneous nearest-level transitions on both sites. The diagonal distinguishes the nine joint basis states. The transverse field connects the grid. Spectral projectors and products along paths generate every matrix unit.

Subtracting the two measured one-site parts by normalized partial traces recovers the zero-partial-trace interaction. The null space of its additive commutator has one traceless direction. The inferred free terms align with it. Normalize the levels to $0,1,2$, use the initial mean and solve for the geometric distribution. This returns $(25,20,16)/61$. These are exact-model simulations with floating-point fits. The basis, factorization, controls and measurements are supplied.

**A decisive limit.** The selected product commutes with the joint law. It generally cannot be the Gibbs state of that law. With coupling $gV$ the two combinations $(a\pm b)/\sqrt2$ have equal product probabilities but energies separated by $2g$. Their thermal ratio would be $\exp(-2\beta g)$, unequal to one for $\beta g\ne0$. In the simulated example the trace distance is 0.038748324 at the inverse temperature fixed by the free term. This rules out extending the local logarithm to the full interacting generator using the product reference alone.

For related quantum collision equilibria and additive invariants see [Carlen, Carvalho and Loss, especially Theorem 3.13](https://arxiv.org/abs/1804.10280). The arguments above specify a particular contact, its degeneracies and two distinct preparation protocols. No priority claim is made.
