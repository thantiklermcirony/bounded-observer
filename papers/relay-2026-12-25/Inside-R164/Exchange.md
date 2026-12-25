# Which interactions can a shared rotation hide?

**R164 · A characterization on qubits and a finite-time inverse**

[Overview](README.md) · [Verification](Checks.md) · [Calculator](exchange.py) · [Saved results](exchange.txt) · [Two moving copies](https://github.com/thantiklermcirony/bounded-observer/blob/ff7018d121202764518d18384da49d7593ac1f62/papers/relay-2026-12-25/Inside-R161/Frame.md)

An instrument watches a collection of spins turn together. It sees a rigid rotation. The spins could still be exchanging their states. Which interactions are compatible with that observation, and how could someone inside the collection measure them?

Here are two conditions on what can be observed.

1. The three collective spin readings evolve within their common linear span.
2. At the initial instant, changing one other spin's preparation alters a local response by an amount independent of the preparation at any third site.

**On a specified tensor product of qubits, the two conditions together select exactly a common field and arbitrary pair exchanges, up to a scalar.** The individual couplings remain free. With a bound on their total strength at each site, two product preparations per ordered pair and one common duration determine every signed coupling from ideal local probabilities. A stability estimate includes errors in those probabilities.

The conditions are hypotheses one can test. The inference assumes finite-dimensional unitary dynamics, the qubit factors, shared calibration and sufficiently complete control of preparations and readout. No claim that nature uses these hypotheses follows from the calculation.

## 1. Which closure condition?

Take $N\ge2$ labelled spin-one-half sites with Hilbert space $(\mathbb C^2)^{\otimes N}$ and time-independent Hermitian drift $B$. Work in units with $\hbar=1$. In calibrated orthonormal coordinates let $\sigma=(X,Y,Z)$ be the Pauli matrices, with $XY=iZ$ and cyclic permutations. Define

```math
S_a=\sum_{j=1}^N\sigma_a^{(j)},\qquad S(u)=\sum_a u_a S_a,\qquad
\mathcal S=\{S(u):u\in\mathbb R^3\}.
```

Thus $[S(u),S(v)]=2iS(u\times v)$. The axes are common to all sites, including their handedness. If an earlier response experiment supplies a metric, this is an orthonormal frame in that metric. We additionally assume this particular local representation and identification of sites.

**A stronger condition would forbid the interaction.** Suppose one demanded the previous plane law on the entire enlarged real span of $\mathcal S$ and the traceless part of $B$. Its triple form in our normalization is

$$
[[U,V],W]=4\big(G(V,W)U-G(U,W)V\big).
$$

To recover this triple identity from $[U,[U,V]]=4(G(U,U)V-G(U,V)U)$, subtract the proposed right side from the left side of the triple identity. The residual is alternating in the first two entries and vanishes when the first and third agree. Polarization makes it fully alternating. The cyclic sum vanishes by Jacobi and symmetry of $G$, so three times the residual vanishes.

Project the traceless part of $B$ orthogonally to $\mathcal S$ in this inferred positive metric and call the remaining perpendicular component $M$. The triple relation gives $[[S_a,S_b],M]=0$ for every pair. These first brackets span $i\mathcal S$, so $[S_a,M]=0$. The same plane law gives $[S_a,[S_a,M]]=4M$, forcing $M=0$. An independent drift cannot join this particular three-dimensional plane system. The argument uses the closure of Pauli collective commutators. Other representations of the plane law need not have this property.

**The condition we test here** is preservation of the existing collective space by evolution

$$
e^{itB}S(u)e^{-itB}\in\mathcal S
\qquad\text{for all }t,u.
$$

Equivalently $i[B,S_a]\in\mathcal S$ for the three axes. Differentiate for necessity and exponentiate the linear map for sufficiency. This is an operator statement on the full tensor product. Equality of the corresponding expectation identities for all product inputs is enough because one-site density matrices span the one-site Hermitian space and their products span all Hermitian matrices. A single preparation is generally inadequate.

For a device fixed before the experiment, exact preservation at one time drawn with a density is almost surely equivalent to preservation for all time. The components outside the span are real analytic in time, and any nonzero component has a zero set of measure zero. Passing at a **preset** time can be an accidental recurrence. Approximate equality does not imply exact closure.

## 2. Can the pair assumption itself be tested?

Write a product state as

```math
\rho(r)=\bigotimes_j \frac{I+r_j\cdot\sigma}{2},
\qquad \|r_j\|\le1 .
```

Its initial response at site $j$ along axis $a$ is

```math
f_{j,a}(r)=\left.\frac{d}{dt}\mathrm{tr}
\big(\rho(r)e^{itB}\sigma_a^{(j)}e^{-itB}\big)\right|_{t=0}
=\mathrm{tr}\big(\rho(r)i[B,\sigma_a^{(j)}]\big).
```

Independently switch the preparations at two distinct other sites $k,l$ between chosen plus and minus alternatives. Keep the input at $j$ and all other sites fixed for the four measurements. Require

$$
f_{++}-f_{+-}-f_{-+}+f_{--}=0
$$

for every local reading, every such pair and every choice of inputs including the spectators. Only $f$ is being varied in this display. This is a condition on an initial time derivative. Later responses can exhibit a mixed dependence even for a pair Hamiltonian.

**Equivalence.** This test passes exactly when the Pauli expansion of $B$ contains terms supported on at most two sites. In one direction, only terms touching $j$ enter the commutator. Each such term depends on at most one other input, so the contrast vanishes.

Conversely expand $B$ in products of $I,X,Y,Z$. A term involving $j$ has a nonzero commutator with either of the two other Pauli directions at $j$. For a fixed readout the two contributing directions turn into distinct Pauli directions with coefficients of magnitude two. All spectator letters are unchanged. Thus there is no cancellation between different contributing strings at the operator level.

In the product expectation each nonidentity letter becomes the corresponding component of $r$. Choosing the alternatives at $k,l$ as opposite unit vectors on two specified axes keeps precisely the strings having those two letters there and multiplies each surviving coefficient by four. Vary all remaining inputs over the six signed coordinate directions at each site. The four one-site functions $1,r_x,r_y,r_z$ are linearly independent on these six points, so their products are independent on the grid. Vanishing of every contrast forces every coefficient with $j,k,l$ in its support to vanish. Every string on three or more sites contains such a triple. For two sites the condition is vacuous and correct.

This proof gives a finite grid of product inputs, potentially exponential in the number of sites. Estimating the initial derivatives still costs timing precision and repetitions. Pair locality here limits how many sites share an individual term. It imposes no restriction on spatial distance or degree.

## 3. The selected family

Commutator evolution preserves the trace inner product. Also $\mathrm{tr}(S_a S_b)=N2^N\delta_{ab}$. Under collective preservation the map $S(u)\mapsto i[B,S(u)]$ therefore acts by a real skew matrix on three coordinates. Every such matrix has the form $u\mapsto -2h\times u$ for a unique $h\in\mathbb R^3$. This is exactly $i[S(h),S(u)]$ in operator coordinates. Hence $B-S(h)$ commutes with every collective spin.

Under the pair condition its Pauli expansion consists of a scalar, a three-vector of coefficients at each site and a real three-by-three coefficient matrix for each pair. Commutation with collective spin implies invariance under simultaneous rotations. Conjugation preserves each support set. The one-site coefficients must be fixed by all rotations, hence vanish. Each pair matrix $T$ satisfies $RTR^{\mathsf T}=T$ for every rotation $R$. Half-turns about the axes force the off-diagonal entries to vanish. Quarter-turns force the diagonal entries to agree.

For the unitary $P_{jk}$ interchanging the two qubits, evaluation on the four two-site basis vectors gives $2P_{jk}=I+\sum_a \sigma_a^{(j)}\sigma_a^{(k)}$. Thus the full answer is

```math
\boxed{B=cI+S(h)+\sum_{j<k} J_{jk}P_{jk}}\,,\qquad
J_{jk}=J_{kj}\in\mathbb R,\quad J_{jj}=0.
```

Conversely every swap commutes with every collective spin and involves only two sites. The displayed form passes both tests. It is isotropic exchange in a uniform field. The sign and magnitude of each $J_{jk}$ are unrestricted. Even noncommuting swaps on overlapping edges are allowed. With only collective controls and equal-duration path comparisons, this entire exchange motion factors out because it commutes with the controls and field.

**Failure of an inference from the first condition alone.** On three sites the Hermitian operator $\sum_{abc}\epsilon_{abc}\sigma_a^{(1)}\sigma_b^{(2)}\sigma_c^{(3)}$ is invariant under all proper collective rotations by the determinant identity. It passes collective closure and fails the mixed-response test by its nonzero three-site coefficients. The replay checks ranks on the 64-dimensional Hermitian space of three qubits. Collective closure allows eight dimensions including the scalar. Pair locality reduces this to seven.

## 4. Read one spin after one duration

Subtract the common rotation operationally. Write $`B_{\rm ex}=\sum_{j<k}J_{jk}P_{jk}`$. It commutes with $S(h)$. For $V=e^{-it h\cdot\sigma}$, measuring the one-site projector $V(I-Z)V^\dagger/2$ on the full evolution gives exactly the down probability for exchange alone in the original frame. Rotations on the other sites disappear from a local expectation. The collective rotation at that same time supplies the needed readout orientation. Its scalar phase and the choice of logarithm do not matter.

For each ordered pair $j,k$ prepare site $j$ in $+x$, site $k$ in $+y$ or $-y$ and all others in $+z$. Evolve for the same fixed duration $t>0$ in both preparations. Let $p^\pm_{jk}$ denote the corrected down probabilities at site $j$. These are single-site readings of product preparations. The reference axes, relative phase of the two preparations and readout rotation must be calibrated.

Let $|j\rangle$ denote the configuration with just site $j$ down. Define a real signed graph Laplacian, with no assumption of positive edge weights,

$$
L=\mathrm{diag}(J\mathbf1)-J,\qquad U=e^{itL}.
$$

In the one-down sector $`B_{\rm ex}=(\sum_{a<b}J_{ab})I-L`$. Indeed $P_{jk}$ exchanges the two configurations carrying the down spin at $j,k$ and fixes the others. After removing a common phase the one-down evolution is $U$.

The input vector in the $Z$ basis is

$$
\tfrac12\big(|\mathrm{up}\rangle+|j\rangle\pm i|k\rangle\pm i|jk\rangle\big).
$$

Here the first ket has all sites up and the last has two down. Exchange and the down projector preserve the number of down spins. The zero- and two-down contributions to the two probabilities agree. Subtracting leaves

```math
p^+_{jk}-p^-_{jk}
=\tfrac14\left(|U_{jj}+iU_{jk}|^2-|U_{jj}-iU_{jk}|^2\right)
=-\mathrm{Im}(\overline{U_{jj}}U_{jk}).
```

Define the response $`F_t(J)_{jk}=(p^+_{jk}-p^-_{jk})/t`$ off the diagonal and zero on it. Its first term is $J_{jk}$. Paths through other sites affect the exact finite-time value. The following inverse accounts for all of them.

## 5. Recover all signed couplings with a stability bound

Use the row norm $`\|A\|_\infty=\max_j\sum_k |A_{jk}|`$. Suppose an independently justified scale bound $D>0$ satisfies $`\|J\|_\infty\le D`$. Take

$$
t=\frac1{16D},\qquad \Lambda=2D .
$$

Write $\mathrm{Diag}(W)$ for the matrix retaining only the diagonal of a square matrix $W$. To solve the inverse, extend the formula to **all real zero-diagonal matrices** $A$ including nonsymmetric ones. Put $L_A=\mathrm{diag}(A\mathbf1)-A$ and

$$
F_t(A)=-t^{-1}\mathrm{Im}\big(\mathrm{Diag}(e^{-itL_A})e^{itL_A}\big)
=A+R_t(A).
$$

For real $A$, the diagonal entries of the product are real even when $A$ is nonsymmetric. The extension is an algebraic tool. Only the physical $J$ needs to generate unitary evolution. In particular the iteration must use a general matrix exponential or its convergent series.

Let $Y$ be the recorded zero-diagonal response table with $`\|Y-F_t(J)\|_\infty\le\epsilon\le\Lambda/8`$. Starting at zero iterate

$$
A_0=0,\qquad A_{m+1}=Y-R_t(A_m).
$$

Then the iterates remain in the radius-$`\Lambda`$ ball and converge to its unique solution of $F_t(A)=Y$. They obey

```math
\boxed{\|A_m-J\|_\infty\le (4/7)^m D+\tfrac73\epsilon .}
```

Exact data therefore identify every signed coefficient in the stipulated family. No short-time differentiation of the exchange observations is needed. The initial characterization in Sections 1–3 remains a separate requirement.

**Proof.** The row norm is submultiplicative, diagonal extraction has norm at most one, and $`\|L_A\|_\infty\le2\|A\|_\infty`$. Expand the two exponentials. Only odd powers contribute to the imaginary part. In degree one the diagonal cancels, leaving $A$ after dividing by $-t$. In total degree $m$ the product coefficients are bounded before division by

$$
(2\Lambda t)^m\sum_{a+b=m}\frac1{a!b!}
=\frac{(4\Lambda t)^m}{m!}.
$$

For a difference of degree-$`m`$ terms at $A,A'$ in the ball, telescope the $m$ linear factors, using $`\|L_A-L_{A'}\|_\infty\le 2\|A-A'\|_\infty`$. The same bound gains a factor $`m\|A-A'\|_\infty/\Lambda`$. At $x=4\Lambda t=1/2$, summing over odd $m\ge3$ gives

```math
\frac{\|R_t(A)\|_\infty}{\Lambda}
\le 4\left(\frac{\sinh x}{x}-1\right)
\le 4\frac{x^2/6}{1-x^2/6}=\frac4{23},
```

```math
\|R_t(A)-R_t(A')\|_\infty
\le 4(\cosh x-1)\|A-A'\|_\infty
\le 4\frac{x^2/2}{1-x^2/2}\|A-A'\|_\infty
=\frac47\|A-A'\|_\infty .
```

The geometric majorants follow by bounding successive Taylor coefficient ratios. The update maps the ball into itself because

```math
\frac{\|Y-R_t(A)\|_\infty}{\Lambda}
\le\frac12+\frac18+\frac8{23}<1.
```

Successive differences shrink geometrically. Completeness gives a limit, continuity gives a solution and the strict contraction makes it unique. The error relative to $J$ obeys $e_{m+1}\le\epsilon+(4/7)e_m$ with $e_0\le D$, proving the estimate.

### Measurement cost and falsification

There are $2N(N-1)$ probability settings in this design. If each estimated probability differs from its ideal value by at most $\delta$, use $\epsilon=2(N-1)\delta/t$. This budget must include preparation, co-rotation, timing and readout errors as well as sampling. The stability constant has no factor of $N$ in the row norm. The accuracy needed **per probability** can still tighten with system size.

A direct rejection rule follows. If a fitted iterate has a pair of opposite entries differing by more than twice the displayed error bound, no symmetric $J$ in the stipulated ball can explain those data with that error allowance. An iterate leaving the larger ball also contradicts the stated assumptions in exact arithmetic. Include numerical error in any implementation of these decisions. Small residuals alone cannot prove the assumptions.

**Why a scale bound matters.** With a single edge and no field, the exchange signal is $\sin(2tJ_{12})/(2t)$. Choosing $J_{12}=\pi/t$ produces the scalar unitary $-I$, indistinguishable from zero coupling by any experiment confined to that one duration and final states. A prior scale, additional times or other information is essential to avoid such ambiguities.

**What remains open.** The theorem leaves the graph, coefficient values and the origin of the calibrated spin factors unspecified. Arbitrary distances, signs and disconnected systems are allowed. A theory of why one physical interaction occurs would have to select among those possibilities and justify the two response conditions. A finite experiment could also reject them.

## 6. Reproduce the calculations

Run **python -B exchange.py** with Python 3.12 and NumPy. The reference run used NumPy 2.3.5. The [saved output](exchange.txt) reports counts and tolerances.

* In the three-site calculation all response coefficients are small integers or exactly representable dyadic numbers. The script checks integrality after scaling. It tests the mixed-response Gram matrix against an exact diagonal matrix and reduces the collective response constraints by rational elimination. Four-site and higher statements rely on the general proof.
* For 24 constructed graphs with two through five sites the calculator evolves full product vectors, rotates the local readout, compares the probabilities with the reduced formula, and fits the signed coefficients. It repeats the fit with prescribed directed errors. These are floating-point checks with fixed tolerances.
* The three rational majorants are checked directly. The scale ambiguity is verified separately on two sites. The analytic estimates and physical interpretation are written arguments. No laboratory observations enter these results.
