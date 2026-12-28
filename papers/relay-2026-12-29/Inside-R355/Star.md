# Count the measuring field too

**R355 · A consistency equation with one solution, two solutions or none**

[The clock fit](Pace.md) · [The finite fields](Field.md) · [Matrix calculation](star.py) · [Results](star.txt)

The measuring field is part of the world. Its interactions can therefore change the very graph inferred by comparing clocks. Can we make the field operate on the same weighted graph that the whole system returns?

**Yes in an explicit finite family.** In the two-spin wave model below the consistency equation fixes the common spoke weight uniquely. A different field gives two weights or none. Requiring this agreement still leaves a choice of dynamics.

## 1. What is being equated?

Choose dimensionless units. Group a matter qubit and all local field spins at a site as one controllable factor. The trace comparison here covers that **full** local space even when a field preparation uses only a particular sector. This requires access beyond that preparation. Work on an $n$-site star for $n\ge3$. The matter Hamiltonian has spoke terms $hZ_0Z_i$, $h>0$, where $Z$ is Pauli sign, plus arbitrary traceless on-site terms. Apply [the least-discrepancy fit](Pace.md) to this matter. Each site gets its on-site term and half of every incident spoke.

Now use those shares in a field interaction $g\sum_i E_i\otimes X_i$, with $g\ge0$. The full generator contains the matter, the free field and the interaction. Infer a **new** graph from its full clock discrepancy. It still has no edges between leaves, since every term involves at most one spoke. The field parameters are chosen for a desired spoke weight $w$. Require that the weight inferred from the full generator equal $w$.

The fit of the matter clocks chooses how matter couples to the field. The fit of the entire system measures the graph including the field. These are separate uses of the same rule. We have not required the field to source itself with its own local energy.

## 2. Two spins and the wave response

Use Section 4 of [Field](Field.md). Put $s=\sqrt w$. Multiply its free two-copy generator by $s$, and divide its local readings by $\sqrt s$. The frequencies become $s$ and $s\sqrt n$. On the nonconstant modes the linear response kernel becomes exactly $\sin(t\sqrt{w L_0})/\sqrt{w L_0}$, where $L_0$ is the unit star Laplacian. Its static gain is the inverse on that subspace. These are response coefficients for the chosen field parameters, obtained by varying the interaction around zero with those parameters held fixed. An actual finite interaction also has the errors discussed in the field study.

Write $p=1/\sqrt n$, $q=(1-p)/(n-1)$, $d=q/p=1/(\sqrt n+1)$. One unscaled field bond on one copy is the outer product of $|01\rangle-\sqrt d|10\rangle$. Its exact two-site part is

$$
-\frac{1+d}{4}Z_0Z_i-\frac{\sqrt d}{2}(X_0^{\rm P}X_i^{\rm P}+Y_0^{\rm P}Y_i^{\rm P}),
$$

where the superscript marks Pauli matrices. Its squared normalized Hilbert–Schmidt norm in the sense of [Pace](Pace.md) is $c=(1+d)^2/16+d/2<1$, since $`0<d<1`$. The two copies are trace orthogonal. The conductance takes half the squared norm, so they contribute $cs^2$ together.

Let $R$ be the sum of the two original **unscaled** field readings at the hub and one leaf, and write $b=\tau(R)$, $a=\tau(R^2)$. Ground centering need not give trace centering. From the field coefficients with $m=n-1$,

$$
b=\alpha(1-p-q)+\beta\left(\frac12+\frac{2p-3/2}{m}\right)>0 .
$$

Indeed $p+q<1$, and the second bracket is positive for $m=2$ by substitution and for $m\ge3$ by inspection.

The entire contribution carrying the two matter signs is $hZ_0Z_i\otimes(I+gR/(2\sqrt s))$. It is already supported on both sites and trace orthogonal to the pure field term. On-site terms have no effect. Thus the equation is

$$
(1-c)s^2=\frac{h^2}{2}\left(1+\frac{g b}{\sqrt s}+\frac{g^2a}{4s}\right).
$$

**There is exactly one positive solution.** The left side increases from zero to infinity, the right side is positive, nonincreasing and tends to $h^2/2$. Nothing requires an iteration of this equation to converge. For four sites, $h=1$ and $g=0.02$, the inferred and supplied weight agree at about $0.70436155$.

A long-time check is available even if the material bandwidth is large in one special case. Use only on-site terms diagonal in the same matter sign basis. Then each sign configuration is invariant under the coupling. In that block the material contribution is a scalar, so the one-particle-per-copy field gap is the relevant separation in Section 6 of [Field](Field.md). Off-diagonal matter coherences contribute nothing to the field reading or the local energy means. The sector estimates may therefore be averaged with the diagonal probabilities. This gives the controlled time-averaged response to a stationary source. It does not treat a moving packet with resonant transitions.

## 3. One spin can defeat uniqueness

Use the single-spin field from Section 2 of [Field](Field.md), with spoke coefficient $w$, no pin and $X_i$ equal to the Pauli flip divided by $\sqrt2$. This scale gives unit static gain on the nonconstant modes in the same convention. Its frequencies are $w$ and $nw$.

A bond has two-site part $-w(XX+YY)/2$ in Pauli notation. This contributes $w^2/4$ to the conductance. The two local readings sum to a trace-centered operator of mean square one. The full equation is

$$
w=w^2/4+b_0,\qquad b_0=h^2(1+g^2/4)/2 .
$$

For $`0<b_0<1`$ there are two solutions $2\pm2\sqrt{1-b_0}$. They merge at $b_0=1$, and no real solution remains above that value. At $h=1,g=0.02$ the two weights are about $0.58585715$ and $3.41414285$. Thus the same matter test admits several consistent choices. Agreement of static response **relative to each inferred graph** does not force the dynamic law.

[The calculation](star.py) constructs the full bond matrices and removes the partial traces at both endpoints. It checks all 63 wave examples directly and nine alternate parameter pairs. The exact roots and uniqueness statements follow from the equations. This star has diameter two. The matter content, tensor factors, equal trace weights, field state and units were supplied. Neither the family nor its algebraic consistency establishes a macroscopic geometry, a universal source or physical gravity.
