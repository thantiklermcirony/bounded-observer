[All studies](../../ORDER.md) · [Original source](../../collection/Return-Field/Metric.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Which kinetic law is visible in a return?

[Chapter guide](README.md) · [Earlier alternatives](../Quantum-Write/Selection.md) · [Checks](../../collection/Return-Field/metric.py) · [Results](../../collection/Return-Field/metric.txt)

**Result.** A return with a calibrated phase and a return seen only as a quantum channel give different answers. In the first case a natural calibration forces the normalized trace metric on reversible matrices. In the second, the same local comparison can miss the entire scalar direction. There is an exact way to recover that direction using more routes. In the class of coherent comparisons below, faithfully keeping $k$ independent returns and their additive kinetic cost requires at least $2k+1$ equally weighted routes. This many suffice.

This selects a kinetic term under explicit hypotheses. It also exposes the price of treating a field as a local return anywhere in space. The observer needs a means to compare returns in different places.

## 1. What is given

Begin with a finite complex matrix representation of trips, preserving composition, identity, reversal as adjoint and the trace of each closed trip. This is the conclusion of the project's [one-law equivalence](https://github.com/thantiklermcirony/bounded-observer/blob/c1534770d28ba86d7c1548304e273f5c6174a1be/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) under its positivity assumptions, also available as `one_law_iff_quantum` in the source tree. Take $d>0$. If reversal is also a two-sided inverse on the chosen trips then their matrices are unitary. Write $\tau_d=\mathrm{Tr}/d$. An available relative return gives the scalar
$$
 z(U,V)=\tau_d(U^\dagger V).
$$

Three steps add hypotheses.

* For the classification take all of $U(d)$ as available, or an extension to it on which the comparisons are defined. Positivity allows much smaller images, even a discrete set.
* Ask for a continuous local squared cost, quadratic on tangent vectors, unchanged when both alternatives are preceded by the same unitary or followed by the same unitary. This expresses a calibration that depends on the change alone. A biased detector or a cost depending on the absolute setting can violate it.
* For dynamics identify that cost with the kinetic metric of a field. This step has physical content beyond its inference from operational data. We return to it in §6.

A tangent vector at $U$ has the form $\dot U=iUH$ with $H$ Hermitian. Define $\mu(H)=\tau_d H$ and $v(H)=\tau_d H^2-\mu(H)^2$. A scalar generator $hI$ has mean $h$ and zero variance.

## 2. Complete classification and a calibration that selects one answer

**Proposition.** Every such nonnegative quadratic cost has the form
$$
 Q_d(H)=a_d v(H)+b_d\mu(H)^2,\qquad a_d,b_d\ge0. \tag{1}
$$
For $d=1$ only the second coefficient matters. For $d\ge2$ both must be positive for an honest Riemannian metric on the full group.

Left translation moves the problem to the identity. Right invariance there requires invariance under unitary conjugation. On diagonal matrices permutation invariance forces all diagonal coefficients of the quadratic form equal and all off-diagonal coefficients equal. Thus it is a linear combination of the sum of squares and the square of the sum. Unitary diagonalization proves (1) for all Hermitian inputs. Testing scalar and traceless matrices gives the signs. Polarization gives the full bilinear metric. No particular spatial geometry has been used.

**Idle companions.** Suppose tensoring with an unchanged return does not affect the cost per use. Then $Q_{de}(H\otimes I_e)=Q_d(H)$ for all sizes. The two moments are unchanged, so $a_{de}=a_d$ for $d\ge2$ and $b_{de}=b_d$. Swapping factors and using a common multiple gives a single pair $a,b$.

**Bypass calibration.** Suppose routing half the dimensions through the change and half through the identity costs half as much per available dimension. This is the rule $Q_{2d}(H\oplus 0_d)=Q_d(H)/2$. In (1) its discrepancy is
$$
 Q_{2d}(H\oplus0_d)-Q_d(H)/2=(a-b)\mu(H)^2/4.
$$
With idle companions, even one nonzero scalar test fixes $a=b$. Conversely this choice satisfies the rule for every $H$. Taking $a$ as the cost unit gives
$$
 \boxed{Q_d(H)=\tau_d H^2,\qquad G_U(iUH,iUJ)=\tau_d(HJ).} \tag{2}
$$
The zero law is excluded by requiring a nonzero response. A discrepancy of at most $\varepsilon$ at $H=I$ implies $|a-b|\le4\varepsilon$. A stronger justification for the bypass rule is to demand that the cost of an orthogonal direct sum be the dimension-weighted mean of the two costs. Physically this excludes a contribution due solely to the relative phase of the branches beyond the individual costs. It is a hypothesis about the comparison.

**Independent calibration by measured contrast.** Along a smooth path $V(r)$ with $V(0)=U$ and $\dot V(0)=iUH$,
$$
 2(1-\Re z(U,V(r)))=r^2\tau_d H^2+o(r^2),\qquad
 1-|z(U,V(r))|^2=r^2 v(H)+o(r^2). \tag{3}
$$
The first identity follows by expanding the exact trace of $(V-U)^\dagger(V-U)$, the second by using $\Im z=r\mu(H)+o(r)$. Thus identifying cost with the initial loss of the real interference contrast gives (2) directly. Any differentiable scalar rescaling of this loss fixing zero with positive slope gives the same ratio. In contrast, comparison of rays of $(U\otimes I)|\Omega\rangle$, for a normalized maximally entangled pair $|\Omega\rangle$, gives the second law since their overlap is $z$. See [Lu and Wang, equation 8](https://arxiv.org/pdf/1008.0321#page=2) for the operator geometric tensor with general reference state.

To access the first contrast, use a balanced coherent control with one arm implementing $U$ and the other $V$ on an input $I_d/d$. The returned control has Pauli $X$ expectation $\Re z$ as follows by tracing the off-diagonal block. This uses the type of trace measurement in [Knill and Laflamme](https://arxiv.org/abs/quant-ph/9802037). Implementing the two arms with a known relative phase is an additional physical resource. An unspecified black-box channel is unchanged by multiplying its matrix by a phase. A relative phase in an interferometer is measurable. There is no general procedure to supply such control using just an unknown channel, as emphasized by [Araújo, Feix, Costa and Brukner](https://arxiv.org/abs/1309.7976).

## 3. A consistency test that the real contrast fails

One might also require that two independently varying returns cost the sum when represented by a single tensor product. Their generator is $H\otimes I+I\otimes J$. Its variance is the sum of the variances, but its mean is the sum of the means. The discrepancy in (1) is therefore
$$
 Q_{de}(H\otimes I+I\otimes J)-Q_d(H)-Q_e(J)=2b\mu(H)\mu(J). \tag{4}
$$
Exact tensor additivity for every pair forces $b=0$. For $H=I,J=-I$ each motor changes its phase, yet the joint matrix is constant. No positive definite cost on the joint matrix alone can assign it the sum of those positive costs. With both means $+1$, formula (2) instead gives 4 against the expected 2.

Consequently a nonzero law cannot satisfy both the bypass rule and unrestricted tensor additivity on the bare matrices. This is a substantive choice in translating a return record to matter. A projective theory can discard the scalar degree of freedom. A phase-sensitive theory can retain a reference or treat the fields as separate factors with a product metric. The next section quantifies one way of supplying the reference.

Even a single projective readout makes the distinction. The projective cost $v(H\oplus0)$ is $v(H)/2+\mu(H)^2/4$. It underweights scalar motion after calibrating to the traceless part. Instead the two arms $U\oplus\overline U$ have Hermitian generator $H\oplus(-\overline H)$, with zero mean and variance $\tau_d H^2$. Complex conjugation respects path order. Taking the adjoint reverses it and would not give this representation of arbitrary composed trips. We assume the conjugate operation can be physically supplied. The two-arm encoding still identifies $U$ and $-U$ as projective matrices. A correct local metric need not keep the whole return.

## 4. How many routes suffice to retain independent phases?

There are $k$ independent matrices $U_i\in U(d_i)$, $d_i\ge2$. The apparatus can choose the original, its complex conjugate or the identity **once per factor per route**. It can maintain coherence among $m$ equally weighted routes of equal size $D=\prod_i d_i$. Let $S=(s_{ri})$ have entries $+1,-1,0$ for those three choices, and write
$$
 R(U_1,\ldots,U_k)=\bigoplus_{r=1}^m\bigotimes_{i=1}^k U_i^{[s_{ri}]},\qquad
 U^{[1]}=U,\quad U^{[-1]}=\overline U,\quad U^{[0]}=I.
$$
The projective matrix of $R$ is what survives outside. For example, the squared magnitude of the normalized trace of $R(U)^\dagger R(V)$ equals one exactly when those matrices agree up to phase. This follows from equality in the triangle inequality for unit eigenvalues. Faithfulness here concerns equality under all comparisons. One scalar overlap with a fixed reference need not reconstruct the return.

At the identity, the generator $Z$ in each block is a sum of tensor terms drawn from $H_i,-\overline H_i,0$. Write $\mu_i=\tau_{d_i} H_i$ and $p_i=m^{-1}\sum_r s_{ri}^2$. With a uniform random row $s_r$, the variance is

```math
 \boxed{v(Z)=\sum_i p_i v(H_i)+\mu^T\mathrm{Cov}(s_r)\,\mu.} \tag{5}
```

Within each block the normalized trace of a product on distinct factors factorizes. This makes the within-block variances add. The block mean is $s_r\cdot\mu$, so averaging over blocks adds the variance of these means. The construction is a group homomorphism, hence the identity calculation determines the metric everywhere.

**Criterion.** Reproducing $\sum_i\tau_{d_i}H_i^2$ up to a common positive multiplier $p$ requires and suffices that

```math
 {\bf 1}^TS=0,\qquad S^TS=mp\,I_k. \tag{6}
```

Testing a single traceless generator in turn gives every $p_i=p$. Testing single scalar generators requires $\mathrm{Var}(s_{ri})=p$, which forces the column means to vanish. Testing pairs of scalar generators gives the off-diagonal orthogonality. Conversely these conditions suffice by (5).

**Local cost alone.** The $k$ columns together with $\mathbf1$ are nonzero orthogonal real vectors, so $m\ge k+1$. The minimal number of binary route qubits is exactly $\lceil\log_2(k+1)\rceil$. For this many bits $b$, use all $2^b$ binary strings $x$ as row labels and any $k$ distinct nonzero binary strings $c_i$ as columns. Set $s_{xi}=(-1)^{x\cdot c_i}$. Flipping a bit that appears in a nonzero string pairs opposite signs. The same cancellation applied to the sum modulo two of distinct strings proves orthogonality. Here $p=1$. But every arm changes by a common minus sign if one $U_i$ is replaced by $-U_i$. No setup using only the two active choices can avoid this alias.

**Full return and local cost.** If the projective representation must also distinguish every tuple, the minimum number of equally weighted routes in this class is exactly
$$
 \boxed{m_{\rm faithful}=2k+1.} \tag{7}
$$
For the lower bound examine only the physical choices $U_i=\pm I$. In arithmetic modulo two, write these as bits $x_i$. The sign of each block is encoded by $Sx$. If $x\ne0$ and $Sx$ is a constant vector then the whole matrix is scalar, invisible projectively. Thus the $k+1$ columns of $[{\bf1},S]$ must be independent over the two-element field. By (6) each column of $S$ has equally many positive and negative entries, so its squared norm is even. Reducing (6) modulo two, the span of $S$ is orthogonal to the entire span of $[{\bf1},S]$, including itself. The coordinate pairing is nondegenerate over this field, so the former $k$-dimensional space fits into a complement of dimension $m-(k+1)$. This proves the lower bound. Independence modulo two alone need not rule out other kernels.

For attainment take a zero row followed by each single-channel row $e_i$ and its negative. Equation (6) holds with $p=2/(2k+1)$. A scalar representation value must equal the identity because of the idle row, and the individual positive rows then force every $U_i=I$. The homomorphism has trivial projective kernel. Padding by zero rows permits binary registers and makes the exact minimum $\lceil\log_2(2k+1)\rceil$ route qubits. These counts omit the data register, preparation, conjugation machinery, coherent control and final inspection. They are bounds for this architecture. Unequal weights, other representations or repeated calls within a route define other problems.

| Independent returns | Binary route qubits for local cost | Minimum faithful routes | Binary route qubits for full return | Multiplier in the unpadded construction |
|---:|---:|---:|---:|---:|
| 1 | 1 | 3 | 2 | $2/3$ |
| 2 | 2 | 5 | 3 | $2/5$ |
| 3 | 2 | 7 | 3 | $2/7$ |
| 7 | 3 | 15 | 4 | $2/15$ |

The full-return cost in **binary capacity** is exactly one extra route qubit for every $k\ge1$. The smaller response of the sparse construction matters for measurement precision. It is an achieved value, with no assertion that the multiplier is optimal.

## 5. Recovering a rate with finite resolution

The projective comparison in (3) seems to demand a limit of infinitely small changes. A stationary generator admits a different test. Suppose the available step is $A=e^{i\theta Z}$ with $\theta>0$, the same $Z$ at every repetition, and a known bound $\Delta$ on the spectral width satisfying $\theta\Delta\le\pi/2$. A maximally entangled probe across the matrix space and a copy, followed by projection onto its starting ray, has return probability
$$
 P_n=|\tau(A^n)|^2=\mathbb E\cos(nY),\qquad
 Y=\theta(\lambda-\lambda')
$$
for independent uniform eigenvalue samples of $Z$, including multiplicities. Thus $2\theta^2v(Z)=\mathbb E Y^2$. This uses one finite-width step and its repeats, with a spectral prior.

For $|y|\le\pi$ put $u=\sin^2(y/2)$. Then
$$
 y^2=4\arcsin^2\sqrt u
     =\sum_{j=1}^\infty c_j u^j,\qquad
 c_j=\frac{2\cdot4^j}{j^2\binom{2j}{j}} .
$$
Indeed $(1-x^2)f''-xf'=8$ for $f=4\arcsin^2 x$ with zero value and derivative at the origin. Its power series gives the displayed coefficients, and positivity followed by monotone convergence gives $\sum c_j=\pi^2$. On the prior interval $u\le1/2$, truncation after $M$ terms has error at most $\pi^2 2^{-(M+1)}$.

Expand $u^j=((1-\cos y)/2)^j$ as a cosine polynomial. Its coefficients have absolute sum one because the coefficient of $\cos(ny)$ has sign $(-1)^n$ and evaluation at $\pi$ gives one. Explicitly they are $\binom{2j}j/4^j$ for $n=0$ and $2(-1)^n\binom{2j}{j-n}/4^j$ for $1\le n\le j$. For the full truncated polynomial write the coefficients as $w_0,\ldots,w_M$ and $L=\sum|w_n|\le\pi^2$. Replace $\cos(ny)$ by $P_n$ to estimate $\mathbb E Y^2$, using $P_0=1$.

One trial can draw $n$ with probability $|w_n|/L$, use at most $M$ sequential applications and return $`L\,\mathrm{sign}(w_n)`$ times the zero-or-one measurement outcome. The sample mean divided by $2\theta^2$ estimates the variance. The expectation underestimates the true variance by at most $\pi^2 2^{-(M+1)}/(2\theta^2)$. For $N$ independent trials the probability of deviating from this expectation by more than $\varepsilon$ is at most
$$
 2\exp(-2N\theta^4\varepsilon^2/\pi^4).
$$
This is [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) applied on an interval of length $L/\theta^2$. To recover the unscaled sum in (6) divide both error allowances by $p$ before setting a target precision. The guarantee depends on the spectral width and the active fraction. Matrix dimension still affects hardware requirements.

For $\theta=1$, $\Delta\le\pi/2$, $M=9$, $N=165000$, the variance bias is below $0.00482$ and the probability of a statistical error above $0.04$ is below $0.009$. Unknown systematic errors in $P_n$ of at most $\xi$ add at most $\pi^2\xi/(2\theta^2)$ to the bias. Without a bound on the width, $Z=0$ and $Z=\mathrm{diag}(0,2\pi/\theta)$ give the same step and every repeat, despite different variances. A varying field along a path also need not implement powers of the same generator.

## 6. Can the observer calibrate composition without knowing the scalar phase in advance?

Yes, under a paired cost rule. This gives another derivation of (2) **without assuming quadratic cost**. It also works for tuples of generators that cannot be diagonalized simultaneously. Use the same continuity, nonnegativity, zero baseline, common change of basis, direct-sum flag and erasure hypotheses as in [Composition §1](Composition.md). For one slot, erasure is unnecessary. Replace its independent composition premise by the following test.

Write $JY=-\overline Y$ componentwise for the generator of the conjugate representation, and $`(X\boxplus Y)_i=X_i\otimes I+I\otimes Y_i`$. Compare the mean of the costs of two runs, reversing the phase of the second input by using its conjugate in the second run. Require
$$
 \tfrac12\big[E_{de}(X\boxplus Y)+E_{de}(X\boxplus JY)\big]
 =E_d(X)+E_e(Y). \tag{8}
$$
No prior test of a vanishing mean is needed. This is a calibration hypothesis on physical costs. The trace form satisfies it because the two cross terms cancel. Representing complex conjugation is a real requirement on which pairs of controls can be prepared.

Set the first factor to a zero scalar. Then (8) forces $E_e(JY)=E_e(Y)$. In the scalar sector $J$ negates each real rate, so (8) is the parallelogram identity for $f(x)=E_1(x)$. Continuous polarization gives a positive semidefinite form $x^TCx$. In one variable the recurrence gives $f(nx)=n^2f(x)$ for integers, then for rationals, then reals. The flag rule now gives (2) up to scale for every single rate by unitary diagonalization. For general tuples it gives $Q_d(X)=\sum_{ij}C_{ij}\tau_d(X_iX_j)$ on commuting inputs.

For the extension, form the twin $T=X\oplus JX$. Its cost is exactly $E_d(X)$, and every component has zero normalized trace. The tuple $JT$ is a block permutation of $T$. Taking $Y=T$ makes the two terms on the left of (8) identical, so adding one such independent twin is exactly additive. Iterate to get cost $nE_d(X)$ for the sum of $n$ tensor copies of $T$. This is exactly the centered-copy premise used in [Composition §§2–4](Composition.md). Erasure gives convexity and a dimension-independent bound on the change of cost. The divided sum has vanishing commutators in normalized mean square and uniformly bounded fourth moments, hence a nearby commuting tuple. Applying the bound before division of the cost by $n$ gives $E_{2d}(T)=Q_{2d}(T)$. Since $Q$ is also unchanged by the twin operation, $E_d(X)=Q_d(X)$, with no separate assumption about adding a scalar mean. Thus under the common hypotheses both composition tests characterize the same laws. This argument requires arbitrarily large finite composites. It provides no unbounded hardware to a given observer.

**Endpoint failure.** Imposing (8) on the costs of finite unitary endpoints instead of tangent rates, with group tensor products and complex conjugation, gives the zero law under the flag and basis rules. On a scalar phase the cost is a continuous periodic function of its real angle obeying the parallelogram identity. Repeated angle doubling multiplies cost by four, contradicting boundedness unless it vanishes. Diagonalization and flags give zero on every unitary. A physical rate law therefore needs information about increments, such as controlled repeats with a bandwidth bound.

## 7. From a comparison to a field

For a shared calibration of neighbouring return spaces and a field $U(x)$, write $H_\mu=-iU^\dagger\partial_\mu U$. The selected quadratic form pulls back to $\tau_d(H_\mu H_\nu)$. Contraction with a supplied spacetime inverse metric gives the conventional kinetic density of a principal chiral model, up to an overall factor and signature convention. Compare [Borsato, §6.4.1](https://link.springer.com/article/10.1140/epjc/s10052-024-12966-5) for the group currents and invariant forms. The law from [Composition](Composition.md) concerns the matrix contraction. The spacetime contraction and the role of energy require their own physical argument.

This has a concrete consequence for the previous [selection problem](../Quantum-Write/Selection.md). A metric with both translation symmetries on the whole group has the same scalar curvature at every point by transitivity. The earlier four-field geometry has a flat interval and curved gates, with a target scalar of different signs along sampled histories. Neither the original nor the perturbed recorder on that full domain can become this invariant metric by a local relabeling throughout the domain. The restriction replaces that family rather than selecting its original member. If the allowed configurations are a constrained submanifold of a larger return group, induced curvature may vary again.

Finally, fixed left and right calibrations and **independent local** left and right choices are different. Without any relation between adjacent frames, a change of frame $U(x)\mapsto L(x)U(x)$ with $L(x)=U(x)^\dagger$ can set every value to the identity. No nonzero ordinary derivative cost survives that freedom. One needs a physical alignment, transport maps, or a connection with a covariant derivative. A full group of reversible returns, the rule identifying cost with energy, the spacetime and its dimension, the group size realized in nature, and any energy scale remain additional inputs.

[The numerical checks](../../collection/Return-Field/metric.py) test the calibration and alias examples, route geometry and bounded-resolution estimate. They do not test a physical apparatus.
