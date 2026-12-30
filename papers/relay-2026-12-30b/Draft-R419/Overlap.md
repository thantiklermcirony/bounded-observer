# Can separate probes be seeing the same Hamiltonian?

**Daniel John Murray · Bounded Observer R419 · 30 December 2026 · Written argument for review**

[Guide](README.md) · [R418 individual reconstruction](../Draft-R418/README.md) · [Calculation](overlap.py) · [Output](overlap.txt)

Three probes each report a plausible spectrum. The overlaps between the probes are known. Every pair can be realized by a common Hamiltonian, yet no Hamiltonian can realize all three. In the example below the failure survives arbitrary energy degeneracy, unmeasured relative phases and small errors in every number. With more probes the same obstruction can first appear at the very last one.

## 1. The exact test

Use normalized pure probes $x_i$ with a supplied Gram matrix $G_{ij}=\langle x_i,x_j\rangle$. For each probe let $p_{iE}$ be the probability at energy $E$, extended by zeros on the union of all reported energies. Each list sums to one. The energy units, origins and orientations are already aligned. [R418](../Draft-R418/README.md) on its own leaves an unknown translation for each probe. No coherent superposition of the probes is required for our measurements.

There is one finite-dimensional Hamiltonian realizing all the lists and overlaps if and only if there are Hermitian matrices satisfying

```math
 \boxed{M_E\succeq0,\qquad (M_E)_{ii}=p_{iE},\qquad \sum_E M_E=G.} \tag{1}
```

The entries away from the diagonals are free subject to these equations. This is the constant-output specialization of the Gram criterion of [Chefles, Jozsa and Winter, theorem 3, equation 7](https://arxiv.org/pdf/quant-ph/0307227#page=6). Here is a direct spectral proof.

For a realization let $M_E$ be the Gram matrix of the projected vectors $\Pi_E x_i$. Conversely factor each positive matrix as a Gram matrix and form the orthogonal direct sum of those vectors, giving each summand its labelled energy. Equality of the total Gram matrices identifies the two probe spans by an isometry, including all linear dependencies. The least ambient dimension is the minimum of $`\sum_E \mathrm{rank}\,M_E`$ over (1). A prescribed degeneracy at each energy calls for the corresponding rank cap. Extra unobserved levels cannot rescue an infeasible instance, since zero diagonal in a positive matrix forces every entry to vanish.

For mutually orthogonal probes and unrestricted dimension, choosing every $M_E$ diagonal always works. Separate probability lists then cannot force the Hamiltonian to mix any two probes. A measurement that compares them, a degeneracy bound or some other restriction is needed.

For **two** probes and unrestricted degeneracy the condition reduces to
$$
 |G_{12}|\le\sum_E\sqrt{p_{1E}p_{2E}} .
$$
Positivity bounds each off-diagonal magnitude by its summand. To attain any allowed overlap, distribute the complex overlap in proportion to those summands. If their sum vanishes the only choice is zero.

## 2. Three probes, a sharp boundary and an error margin

Consider one group of energies and its complement. Write $p_1,p_2,q$ for the group probabilities of probes $x_1,x_2,z$. Use

```math
 G=\begin{pmatrix}1&0&3/5\\0&1&3/5\\3/5&3/5&1\end{pmatrix},
 \qquad (p_1,p_2,q)=(1/20,1/20,4/5).
```

The determinant is $7/25$ and $G$ is positive definite. Each leaf and the centre may overlap by as much as $1/5+\sqrt{19}/10>3/5$ in a two-probe test. The two leaves are orthogonal, so their pair also passes. We can take just two distinct energies. Any realization with more levels would still have to pass the grouped test.

**A phase-independent witness.** Write $u_i=|\langle x_i,z\rangle|$ and $v=|\langle x_1,x_2\rangle|$. Any common realization satisfies
$$
 \boxed{12(u_1+u_2)+15q\ \le\ 22+4v+20(p_1+p_2).} \tag{2}
$$
Rephase the two leaves mathematically so that both overlaps with $z$ are nonnegative. Put $y=x_1+x_2$, $`L=\|y\|^2\le2(1+v)`$ and $`a=\|\Pi y\|^2\le 2(p_1+p_2)`$, where $\Pi$ projects onto the group of energies. Splitting the inner product gives
$$
 u_1+u_2\le\sqrt{a q}+\sqrt{(L-a)(1-q)}.
$$
Apply $2\sqrt{AB}\le hA+B/h$ with $h=2$ on the first term and $h=1/3$ on the second to obtain (2). The vector $y$ is used in the proof only. The example violates (2) by $12/5$. Holding the other numbers fixed, equal centre overlaps can reach exactly $1/2$, as proved below.

**A simultaneous tolerance.** Measure errors by the largest absolute change among the three probabilities and three overlap *magnitudes*. In this metric the exact distance from the example to compatibility lies between **0.031907994709 and 0.031907994710**. Set
$$
 p=1/20+d,\quad q=4/5-d,\quad v=d,\quad u=3/5-d,\qquad
 B(d)=\frac{\sqrt{2pq}+\sqrt{(1+v-2p)(1-q)}}{\sqrt2}.
$$
For $0\le d\le0.04$ the preceding inner-product bound implies $u\le B(d)$ for any compatible instance within $d$. Indeed $L\le 2(1+d)$ and $a\le4p$. Increase $L$ to its upper bound first. The right side then increases with $a$ and decreases with the centre probability throughout the allowed range since $a/L$ is below the smallest centre probability. The most permissive data are therefore the displayed ones. They are attained simultaneously at the first crossing $u=B(d)$ by the symmetric construction in section 3. The two sides vary strictly in opposite directions. [Rational checks](overlap.py) bracket the root by squaring nonnegative quantities.

Every perturbation within 0.008 still passes the pair tests. The least favourable leaf-centre bound is $\sqrt{0.042\cdot0.808}+\sqrt{0.958\cdot0.192}>0.608$. The leaf pair has even greater margin. The determinant remains positive for any phases since it is bounded below by $1-2(0.608)^2-(0.008)^2-2(0.008)(0.608)^2>0$. In the larger incompatibility neighbourhood some pairs may already fail.

## 3. Failure can be delayed to any number of probes

Take $k\ge2$ leaves with common group probability $p$, real mutual overlap $v$, and equal real overlap $u$ with a centre of probability $q$. Assume the original Gram matrix is positive. Write $`L=\|(x_1+\cdots+x_k)/\sqrt k\|^2=1+(k-1)v`$. Define

```math
 I=[\max(0,L-k(1-p)),\ \min(kp,L)],\qquad
 a_*=\mathrm{clamp}(Lq,I).
```

Here clamp means the closest point in the interval. The exact condition is

```math
 \boxed{\sqrt k\,|u|\le\sqrt{q\,a_*}+\sqrt{(1-q)(L-a_*)}.} \tag{3}
```

Average any feasible decomposition over permutations of the leaves and complex conjugation. The constraints are convex and the prescribed data are invariant. In the direction $(1,\ldots,1)/\sqrt k$ the first energy block has leaf eigenvalue $a$ and the complementary block has $L-a$. The $k-1$ perpendicular leaf eigenvalues are respectively $(kp-a)/(k-1)$ and $(k(1-p)-L+a)/(k-1)$ by the traces. Positivity of these eigenvalues gives exactly $a\in I$ together with $0\le a\le L$. In the sum direction and centre, the two remaining two-by-two blocks have diagonals $(a,q)$ and $(L-a,1-q)$. Their free cross entries must add to $`\sqrt k\,u`$. This is possible precisely when the two square-root bounds cover that value. The sum of the bounds is maximal at $a=Lq$ before clamping, by Cauchy–Schwarz and concavity. This proves necessity and constructs the blocks for sufficiency. At $k=1$ use the pair test, equivalently $L=1$ and $`I=\{p\}`$.

In the three-probe example $k=2$ and $`a_*=1/10`$, giving the claimed $1/2$ threshold. At the perturbed data in section 2 it gives $B(d)$. The construction can choose positive real phases throughout.

**Arbitrary order.** Fix $m\ge2$ leaves, set $v=0$, $p=1/(10m)$ and $q=4/5$. For any $k\le m$ selected leaves, $`a_*=kp`$ and the threshold on $u$ is
$$
 U_k=\sqrt{pq}+\sqrt{(1-q)(1/k-p)}.
$$
It decreases strictly with $k$, and $U_m=1/\sqrt{2m}$. Choose $`U_m<u<\min(U_{m-1},1/\sqrt m)`$. All $m+1$ probes have a positive definite Gram matrix. For example use $m$ orthonormal axes and a centre with component $u$ on each axis and the remaining norm on a new axis. Every proper subset with the centre passes (3). Every subset of leaves alone works by splitting its identity Gram matrix in proportions $p,1-p$. The full family fails. Thus no fixed maximum subset size tests all such experiments when the number of probes is unrestricted.

## 4. A prospective binary test

Suppose the three energy-group probabilities are directly measurable and the three squared overlaps can be sampled by projecting one prepared probe onto another. These are extra calibration capabilities. They avoid preparing linear combinations. The following counts apply to direct Bernoulli outcomes. They do not include estimating the weights indirectly from return curves.

Use 35,000 independent fresh trials per quantity. Flag incompatibility if both measured leaf probabilities are at most 0.06, the centre probability at least 0.79, both measured squared leaf-centre overlaps at least 0.35, and the squared leaf-leaf overlap produces zero successes.

For a compatible device at least one true value must breach the expanded limits $p_i\le0.07$, $q\ge0.78$, $u_i^2\ge0.34$, $v^2\le0.01$. Even those limits violate (2). For any such fixed device, passing the flag condition requires a one-sided error of at least 0.01 on a breached coordinate, or zero successes for a probability above 0.01. [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) bounds the false flag probability by $e^{-7}<0.000912$. For the synthetic incompatible target, the first five probabilities have margin 0.01 and the last is zero, giving flag probability at least $1-5e^{-7}>0.99544$. This is a model check. Inconsistent preparations, a shifted energy calibration or different dynamics between runs can all cause a flag.

[R326](https://github.com/thantiklermcirony/bounded-observer/blob/92beb6727c08c0a0955a8c8864e81549dad15b58/papers/relay-2026-12-28b/Inside-R326/README.md) tested whether separately published summaries could come from one finite list of records using counting and divisibility conditions. Here the test asks whether exact probabilities and overlaps admit one spectral decomposition. It applies even with unlimited sampling. Its failure would challenge the joint model and calibration, without identifying the cause.

[Code and controls](overlap.py) · [Recorded output](overlap.txt). The checks use rational comparisons at the thresholds, 500 simulated compatible complex triples and a family ranging from three to 65 probes. No experimental data.
