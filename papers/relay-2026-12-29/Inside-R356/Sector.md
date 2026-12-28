# Use only operations the observer can perform

**R356 · Working theorem · 29 December 2026**

[Full-algebra ambiguity](Order.md) · [Original fit](../Inside-R355/Pace.md) · [Sector replay](sector.py) · [Output](sector.txt)

The previous example lets terms acting solely outside an observer's world change the inferred graph. Here is a way to remove that dependence. It changes the coefficient even relative to the smallest full-space extension.

## 1. A clock fit without a tensor decomposition

Work on the actual invariant space of the experiment with its normalized trace. At each address $i$ supply an available group of unitaries with an averaging operation $R_i$ given by conjugating and averaging. The finite groups below suffice. For compact groups use normalized invariant measure. Require the averages to commute, as happens if controls at different addresses commute. No tensor factorization of the invariant space is required.

Each $R_i$ is an orthogonal projection onto matrices fixed by every local conjugation. Indeed averaging twice equals averaging once by invariance, and averaging inverses gives the adjoint. Set $T_i=1-R_i$ and

$$
H_S=\prod_{i\in S}T_i\prod_{j\notin S}R_j H .
$$

Then the argument of [Pace](../Inside-R355/Pace.md) applies word for word to scalar rates. The fit is the average over the requested rates in each nonempty support. The graph again has weights

```math
w_{ij}=\sum_{S\supseteq\{i,j\}}\|H_S\|_2^2/|S|.
```

Here support means the list of local tests that detect that component. The joint kernel now includes every operator commuting with all the controls. Thus the sum of the assigned energies is $H-H_\varnothing$. Adding terms to a larger generator outside the invariant sector has no effect if it continues to preserve the sector and its restriction. This follows directly from the use of the restricted trace and restricted operations. Other choices of available controls or preparation weighting can still give other graphs.

## 2. One excitation

With one possible occupied site among $n$, let $P_i$ indicate occupation of $i$. Supply a sign flip $I-2P_i$ at each site. Averaging with identity deletes the off-diagonals touching that site. Products isolate each pair of opposite off-diagonal entries. The graph weights are

$$
w_{ij}=|H_{ij}|^2/n.
$$

The share at a site is half of each off-diagonal term incident to it. **All diagonal terms are invisible to this instantaneous clock comparison.** This is not a claim that the entire dynamics is blind to them. For diagonal $D$, the first derivative of a position observation is unchanged on replacing $H$ by $H+D$. The change of its second derivative at zero is $-[D,[H,P_i]]$. Its $ji$ entry is $-(D_{jj}-D_{ii})H_{ji}$ for $j\ne i$. With access to these operator entries, one can recover the differences on a connected graph. Such recovery requires more than the stated first-order test.

## 3. A numerical and exact distinction on the star

For two independent field copies in the one-occupation sector of [Order](Order.md), the hop amplitude on each spoke in one copy has magnitude $\sqrt d$, where $d=1/(\sqrt n+1)$. At each site allow both occupation phase flips. The two off-diagonal operators are orthogonal and see normalized trace on their own $n$-dimensional copy. The total spoke coefficient is therefore $2d/n$. It does not depend on the unvisited double-occupation energy.

The smallest possible full-space value in the previous family is $d/2$. The ratio is $4/n$. At four sites the two tests agree by accident, at three the sector coefficient is greater, and at large sizes it is a vanishing fraction of the full one. The use of a normalized trace is important. A single occupation becomes rare in a large system. A different filling or number of particles is a different experiment.

Add the matter signs on the spokes and permit all Pauli tests on each matter qubit as well as the independent field flips. Write $s$ for the frequency scale in [Star](../Inside-R355/Star.md), $h$ for the matter coefficient, and $R$ for the unscaled sum of endpoint field readings. For a given spoke the inferred weight is

$$
w_{\rm sector}=s^2(2d/n)+\frac{h^2}{2}\tau_{\rm sector}\left[(I+gR/(2\sqrt s))^2\right].
$$

The first term comes solely from hopping. The diagonal clocks commute with the flips and the two matter signs make the second term detectable at exactly those two addresses. Trace orthogonality removes the mixed term. The restricted trace in this equation averages uniformly over both occupied positions. It differs in general from the ground-state expectation and from the full local trace. The [checks](sector.py) compare the formula to direct conjugation averages on the two-copy space with endpoint matter qubits.

This is a concrete instance of the observer issue. A reference space may permit changes of energy that observers never visit. The inferred graph depends on when and how they are permitted to test a generator. Removing inaccessible sectors repairs one ambiguity, while the first-order test still fails to register local clock energies. A universal account would have to explain which observations fix a physical geometry, and why.
