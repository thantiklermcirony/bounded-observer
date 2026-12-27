# Four readings that test the triangle inequality

**Daniel John Murray · The Bounded Observer · R270 · Mathematical draft**

[Guide](README.md) · [Walk derivation](Delays.md) · [Test bench](index.html) · [Calculations](rays.py) · [Lean subset](Record.lean)

An observer can ask two signals to meet, then repeat the experiment with one signal changing sides. Can all their internal durations be lengths in a single ordinary geometry? A strict inequality rules that out even if the ambient dimension is unknown. A fourth signal checks the alternative.

## 1 · Start with repeatability

Hold two emission events $A,B$ fixed across preparations. Think of repeating their separation in a laboratory. A label identifies one motion and one clock rate transported from one launch to another. Use a common calibrated duration unit. In a real vector space of displacements let $U_i$ be displacement per unit of a signal's own duration. Assume straight additive motion, no launch offsets in those readings and one common translation rule. These are substantial assumptions. There is no specified metric, dimension, simultaneity, spatial distance, velocity or rest clock in the inversion.

| Which rays meet | From A | From B | Use |
|---|---:|---:|---|
| 1 and 2 | $p$ | $q$ | Fit |
| 2 and 3 | $r$ | $s$ | Fit |
| 1 and 3 | $e$ | $f$ | Check straight motion |
| 2 and 4 | $g$ | $j$ | Test the fitted form |

All durations are positive. In the [walk realization](Delays.md) each entry comes from a phase scan over repeated trials, with a selection and calibration protocol. Individual positions and arrival times are discarded. The detector's total success probability is unnecessary for the geometric fit, beyond having enough hits to measure the contrasts.

The two fit rows imply, for $\Delta=B-A$ and $z=q+r$,

$$
\Delta=pU_1-qU_2=rU_2-sU_3,\qquad zU_2=pU_1+sU_3.
$$

**Norm obstruction.** If $z>p+s$, no norm in any dimension gives all three $U_i$ unit length. Taking norms of the last equality would give $z\le p+s$. The same argument excludes a subadditive positively homogeneous length on these combinations. If every reading has error at most $\epsilon$, observed excess greater than $4\epsilon$ suffices. In [Lean](Record.lean) see triangle_budget and robust_excess.

This is a test of the identification of these durations with length. Euclidean coordinates can still label events. A theory using such coordinates with a different clock rule can give precisely these readings. The comparison that closes the argument is that label 2 transports **the same vector per unit reading** when moved to the other launch. Independent gains or launch history can break it.

## 2 · What the sign fixes

Allow a symmetric bilinear form $Q$, requiring $Q(U_i,U_i)=1$. With $U_1,U_3$ as formal basis the only possible off-diagonal entry is

$$
C=Q(U_1,U_3)=\frac{z^2-p^2-s^2}{2ps}.
$$

This is sufficient on that plane by substitution. Under the strict excess $C>1$. The determinant $1-C^2$ is negative and the sum and difference of the basis vectors have opposite signs. Any physical realization supporting such a form must keep the two vectors independent, since a dependent pair has zero Gram determinant. Nothing fixes the form outside this span. At equality the fitted Gram matrix is singular. In the strict band $`|p-s|<z<p+s`$ the formal fit is positive definite. Values below the band are incompatible with three future unit timelike rays in a common Lorentz plane.

In a chart where the middle ray is at rest, choose the spatial orientation of ray 1 positive. Define

$$
A_1=(p+sC)/z,\qquad A_3=(s+pC)/z,\qquad
U_2=(1,0),\quad U_1=(A_1,\sqrt{A_1^2-1}),\quad U_3=(A_3,-\sqrt{A_3^2-1}).
$$

Indeed $pA_1+sA_3=z$ and $A_1^2-1=s^2(C^2-1)/z^2$ with the exchanged identity for $A_3$. All three are future unit rays. The chart follows from the fitted form. One can now recover the signed delay $T$, oriented separation $X$ and squared interval $S$,

$$
T=pA_1-q,\quad X=p\sqrt{A_1^2-1},\quad
S=T^2-X^2=\frac{rp^2+qs^2}{q+r}-qr.
$$

The last formula follows by expanding $p^2+q^2-2pqA_1$. The sign of $S$ classifies the **emissions**. The positive triangle excess tests the **signature of the sampled plane**. Either sign of $S$ is possible in the same plane. A rescaling of all duration units preserves both signs. A changed rest ray changes $T,X$.

## 3 · Separate tests for three different claims

1. **Repeated straight motions.** Eliminating $U_2$ predicts $e=pr/z$ and $f=qs/z$ for the unused 1–3 meeting if the outer rays are independent. This check needs no quadratic law.
2. **Quadratic rate.** In the 2–4 meeting hold back $j$. The predicted value is

$$
j=\sqrt{(g-T)^2-X^2},\qquad g-T>X.
$$

Indeed $jU_4=gU_2-\Delta$. The branch condition is necessary and sufficient for a positive duration on a future unit ray with that vector. This uses only durations. A failed test with stable repeatability and independently bounded errors rejects the fitted form. For any previously fitted $U_i$, the more general test is $j^2=g^2-2gQ(U_i,\Delta)+S$ with future orientation required.

3. **Contact dynamics.** For these particular walks, the contact probabilities should satisfy

$$
K_{ij}=1-(C_{ij}-\sqrt{C_{ij}^2-1})^2,\qquad (C_{12},C_{23},C_{13})=(A_1,A_3,C).
$$

The [walk calculation](Delays.md) supplies the physical reason. Ordered rapidity differences add, so $(1-K_{13})=(1-K_{12})(1-K_{23})$. Absolute per-launch yields can be withheld when fitting from conditional contrasts. Sampling errors can still be correlated. A separate batch separates those errors. Extra losses can spoil the yield test while leaving the duration test intact.

## 4 · A competing law that survives both strict triangles

Use a chart with velocity $v$ and time increment $dt$. Give the clock rate

$$
F(v)=(1-v^2)(1+25v^2/36),\qquad |v|<1.
$$

It is even, positive, strictly concave, one at rest and zero at the same speed limit as the square-root law. It agrees with that law at $0,\pm3/5$. Set $\Delta=(0,3)$ and take velocities $3/5,0,-3/5,-9/10$. The two fit rows give $(4,5,5,4)$. The 2–4 test gives $g=10/3$ and $j=95/96$. The squared-law prediction is $j=\sqrt{19}/3$. The 3–4 test separately gives durations $(8,95/32)$ against $(8,\sqrt{19})$. Both adjacent triples have strict excess, since $10>8$ and $12>5+95/32$. The discrepancy distinguishes coherent clock laws even though both have the reverse inequality.

Any finite list of tested speeds can miss another such law. Add a sufficiently small nonzero multiple of $v^2(1-v^2)\prod_i(v^2-v_i^2)^2$ to $\sqrt{1-v^2}$ on the open interval. The perturbation has bounded second derivative while the original second derivative is at most $-1$. Strict concavity, endpoint zeros and all listed values survive. Conversely a dense set of successful fourth-ray tests in a fixed velocity interval, with continuous rate and one common chart, forces that quadratic rate on that interval by continuity. It does not determine the rest of physics.

## 5 · Extending the test across a network

For fixed $\Delta$, each measured edge with readings $a,b$ gives $U_j=(aU_i-\Delta)/b$. Propagate from a strict triple along any spanning tree of connected labels, inverting the edge equation when needed. Check each new vector for unit value and future orientation, and check each extra edge for exact vector equality. These conditions are necessary and sufficient for a common fit on this sampled plane. Necessity follows by substitution. For sufficiency the constructed vectors realize every meeting. With $n$ labels and $m$ edges, a tree needs $n-1$ edges, leaving $m-n+1$ extra vector checks. This is a count of checks, without an independence claim for their errors.

After calibration, one meeting between any two new emissions gives their difference $aU_i-bU_j$ in the same chart. On a connected graph of emissions, common event coordinates exist exactly when every oriented cycle sums to zero. Assign coordinates by path sums from one origin. Cycles are precisely the ambiguity between paths. A failed cycle can signal drift, offsets, failure of transport, finite resolution or failure of the flat model. It alone cannot identify curvature.

## 6 · Where the proof starts and stops

The triangle argument itself is elementary. Reverse triangle inequalities are standard in [Lorentzian geometry](https://arxiv.org/pdf/1508.00531#page=8). Reconstructing geometric information from clocks has a substantial history, including [Coll, Ferrando and Morales on emission coordinates](https://arxiv.org/abs/gr-qc/0602015). The question here is narrower. What can repeated, selectively recorded encounters say when neither the arrival coordinates nor the source offsets enter the fit? The walk is already a structured quantum system with a discrete time and a spatial line. Nothing here derives that substrate, a spacetime dimension, a universal calibration or the observed geometry of nature from boundedness alone.
