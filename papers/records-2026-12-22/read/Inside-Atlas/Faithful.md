[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Atlas/Faithful.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When Alice alone can certify the distance limit

[Lean proof](../../collection/Inside-Atlas/Faithful.lean) · [Audit](../../collection/Inside-Atlas/Faithful-log.txt) · [Two-input theorem](../Inside-Local/Range.md) · [An arbitrary entangled blank](Entangled.md)

Can a test of Alice's control rule out a signal even when we have no idea what Bob prepared? **Yes, if the test distinguishes all the relevant local operators.** There are two ways to do this. One uses a sufficiently informative stationary reference. The other uses trace readings that the original loop law already defines.

Use the same fixed unitary pulse $W$ with support growth at most $n$ links in either direction. Let $X$ be Alice's local unitary and $P$ an effect at Bob's site, separated by $d$ links. Let $\alpha(A)=WAW^\dagger$. In either test below, success at order $r$ implies

$$
\boxed{\text{A signal at any tick on any input requires } d\le n\lfloor r/2\rfloor.}
$$

This holds for the comparison of $W^kXy$ against $W^ky$ for **every** input $y$ and every $k\ge0$, with no extra controls during the pulse sequence. The two tests use different quantities for $r$.

## 1. A single reference

The [ordinary return test](../../collection/Inside-Local/LagTest.lean#L31) certifies order $r$ on the vector $X\Omega$, with $W\Omega=\Omega$. Put $p=\lfloor r/2\rfloor$, $q=\lceil r/2\rceil$. Assume $\Omega$ separates operators on Alice's radius-$`qn`$ neighbourhood. This means that for any two such operators, $A\Omega=B\Omega$ implies $A=B$.

For the full matrix algebra of a region, separation is equivalent to its reduced density matrix $\rho$ having full rank. Indeed $`\|A\Omega\|^2=\mathrm{tr}(\rho A^\dagger A)`$. This vanishes for a nonzero $A$ precisely when $\rho$ has a kernel. Full rank for a pure global reference requires that the complement is at least as large in Hilbert dimension as the region. The condition can fail even for very strong entanglement.

The [centered window](../../collection/Inside-Local/LocalCycle.lean#L29) supplies representatives $A_k$ of radius $pn$ such that

$$
A_k\Omega=W^k X\Omega,\qquad \alpha(A_k)\text{ has radius at most }qn .
$$

Now $A_0$ agrees with $X$ on the reference. Each $\alpha(A_k)$ agrees with $A_{k+1}$ on that reference too. All these comparisons are within the separating region. Hence they are **operator equalities**, so $\alpha^k(X)=A_k$ for all $k$. At $d>pn$, $A_k$ commutes with Bob's effect. It is unitary, so Bob's expectation is unchanged on every input.

[Support theorem](../../collection/Inside-Atlas/Faithful.lean#L15) · [All inputs](../../collection/Inside-Atlas/Faithful.lean#L38) · [Converse witness](../../collection/Inside-Atlas/Faithful.lean#L58). A signal beyond this bound under the remaining assumptions would exhibit two distinct local operators indistinguishable on the calibration state.

## 2. Closed loop readings alone

Write $f$ for a loop value obeying the [exchange law](../../collection/One-Proof/InsideKernel/Law.lean#L257). Let $w,x$ be words representing the pulse and Alice's control. Form $`x_j=w^jx(w^j)^*`$ and measure

```math
G_{ij}=f(x_i^*x_j)=\mathrm{tr}\!\left(\alpha^i(X)^\dagger\alpha^j(X)\right),
\qquad 0\le i,j\le r.
```

Test whether column $r$ of $G$ is a linear combination of columns $0,\ldots,r-1$. This is a test of the **operator orbit**. It requires no choice of a separating input or even a stationary state. A common positive rescaling of the readings leaves the test unchanged.

To prove it, subtract the same combination of operators from $\alpha^r(X)$. The residual is orthogonal in the trace inner product to every operator in the list, hence to itself. It vanishes. Applying $\alpha$ repeatedly gives the recurrence at every later time. In particular expand $\alpha^{k+p}(X)$ in the first $r$ operators and apply $\alpha^{-p}$. The translated operator $\alpha^k(X)$ is a sum of terms of orders $-p,\ldots,r-1-p$. Each has radius at most $pn$. The same commutation argument proves the claim.

[Trace test](../../collection/Inside-Atlas/Faithful.lean#L90) · [Operator support](../../collection/Inside-Atlas/Faithful.lean#L130) · [Connection to the loop representation](../../collection/Inside-Atlas/Faithful.lean#L153) · [Signal bound in every realization](../../collection/Inside-Atlas/Faithful.lean#L167) · [From the exchange law](../../collection/Inside-Atlas/Faithful.lean#L186). The representation follows from the exchange law. The selected controls, the support rules and access to the necessary loop values still need justification for a physical system.

## 3. A sharp example

Arrange $2d$ qubit registers in a loop with label $j$ at site $\min(j,2d-j)$ for $0\le j<2d$. Shift each label by one cyclically per pulse. This has one-link support in both directions, using the same [abstract update convention](../Inside-Local/Range.md) as the earlier rail construction. Alice flips register zero. Its translated operators are the $2d$ single-register flips, mutually orthogonal in trace, and repeat after $2d$ pulses. Thus $r=2d$. On a blank input Bob reads the bit perfectly at site $d$ on pulse $d$.

For the first test, put an identical register loop on a separate component and shift both copies together. The product of maximally entangled pairs between corresponding registers is stationary. Its reduced state on the original loop is proportional to the identity. The isolated vector orbit again has order $2d$. The support certificate applies also when the actual input is the all-empty state.

These examples and the reduced-state criterion are written arguments. The Lean results certify the two exact algebraic implications. Finite precision cannot certify a vanishing eigenvalue or an exact recurrence from a small fitted residual alone. The [slow-transfer example](../Inside-Local/Precision.md) explains the practical risk.

[Example calculations](../../collection/Inside-Atlas/blank.py) · [Results](../../collection/Inside-Atlas/blank.txt)
