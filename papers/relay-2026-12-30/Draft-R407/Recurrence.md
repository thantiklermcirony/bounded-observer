# A late Bell return tests the whole earlier history

**Daniel John Murray · Bounded Observer R407 · 30 December 2026 · Conditional theorem for review**

[The hierarchy](Hierarchy.md) · [Clock constructions](Clock.md) · [Numerical checks](recurrence.py) · [Output](recurrence.txt)

One late snapshot can constrain every finite collection of earlier snapshots. If a device nearly restores one half of a maximally entangled pair, either some earlier channel already exposes quantum memory when compared with this return, or every earlier tuple is close to a classical explanation. The error bound for normalized Choi states has **no factor of the visible dimension**.

This extends the obstruction from a qubit to every finite visible dimension. It also bounds how much of a launch can occupy discrete energy levels if a separation between pair and higher-order tests persists indefinitely.

## 1. Experiment and result

Use the [ordered channel-snapshot definition](https://arxiv.org/pdf/2611.17268#page=2). All maps act on the same $d$ levels, $2\le d<\infty$, from a common initial time. Each is measured on separate launches. The simulator may retain the visible system and a classical history of unlimited size. It must reproduce the specified channels on every input, without receiving the input as side information. Different tuples may have different simulators.

Let $\Phi=d^{-1/2}\sum_{i=1}^d |i,i\rangle$ and write $J_E=(E\otimes\mathrm{id})(|\Phi\rangle\langle\Phi|)$. Use trace distance $`D(\rho,\sigma)=\|\rho-\sigma\|_1/2`$ and **squared** fidelity $`F(\rho,\sigma)=\|\sqrt\rho\sqrt\sigma\|_1^2`$. Let $\mathcal U$ be the set of mixtures of unitary channels. For an early channel $E$ define
$$
 b(E)=\max_{R\in\mathcal U}F(J_E,J_R).
$$
For a late channel $T$, let $f(T)=\langle\Phi|J_T|\Phi\rangle$. The pair test also applies after undoing a common known unitary on the late output. This correction is a permitted final action. The recurrence estimates below use the uncorrected channel.

**Lemma.** The greatest possible $f(T)$ over all late channels with a classical two-time explanation at fixed $E$ is exactly $b(E)$. In particular,
$$
 (E,T)\text{ classical}\quad\Longrightarrow\quad
 \min_{R\in\mathcal U}D(J_E,J_R)\le\sqrt{1-f(T)}. \tag{1}
$$
The maximum concerns possible continuations of the early channel. A score below the ceiling alone does not certify a particular pair as classical.

**Consequence for earlier tuples.** Suppose a specified earlier tuple has distance $\delta$ from all classical tuples, using maximum normalized Choi trace distance over its snapshots. If every snapshot can separately pair classically with the same later $T$, then
$$
 \boxed{\delta\le\sqrt{1-f(T)}.} \tag{2}
$$
Indeed choose a unitary mixture for each earlier snapshot by (1). Sample one unitary for each requested time independently of the unknown input. Apply the first one, then undo the preceding one before applying the next. Its recorded label makes this possible. This is one ordered classical tree reproducing all the approximants.

Consequently $f(T)>1-\delta^2$ forces a nonclassical pair with at least one of those earlier times. For exact exclusion one can work directly with a single earlier $E\notin\mathcal U$. Such an $E$ must occur in any nonclassical tuple by the same sampling argument. It has $b(E)<1$ since the convex hull of unitary channels is compact in finite dimension.

**Robust version.** If each of those pairs lies within $\eta$ of a classical pair in the same maximum distance, then
$$
 \delta\le \eta+\sqrt{1-f(T)+\eta}.
$$
The classical approximants may use different late channels. Each late Bell probability drops by at most $\eta$ because it is the probability of one measurement outcome. Apply (1) separately, add the early error by the triangle inequality and use the same sampling construction. In particular a perfect return forces at least one pair to have distance at least $(1+2\delta-\sqrt{1+4\delta})/2$ from all classical pairs, by solving $\delta\le\eta+\sqrt\eta$.

The classical tuple sets used in (2) are compact as well. For one snapshot this is compactness of the channel set. For the next length, take branches with first operation $K(\cdot)K^\dagger$ normalized by $`\mathrm{Tr}\,K^\dagger K=d`$, followed by any shorter classical tuple acting on the branch output. The resulting lists of linear maps form a compact set by induction. Take their convex hull and impose trace preservation on the first summed operation. This gives precisely the desired trees, since branch weights can be absorbed in the Kraus operators. In a finite real vector space the convex hull of a compact set is compact by the finite-point convex combination theorem. This argument also covers mixtures with unbounded label cardinality. A nonclassical finite tuple therefore has positive distance.

## 2. Proof of the Bell ceiling

The fixed-instrument part is [Gregoratti and Werner, Proposition 4](https://arxiv.org/pdf/quant-ph/0403092#page=8). The optimization over pure decompositions also follows from [Streltsov, Kampermann and Bruß, Appendix A](https://arxiv.org/pdf/1006.3077#page=10). Here is a direct matrix proof connecting the two in this experiment.

For a classical pair one has
$$
 E(\rho)=\sum_i K_i\rho K_i^\dagger,\qquad
 T(\rho)=\sum_{i,j} B_{ij}K_i\rho K_i^\dagger B_{ij}^\dagger,\qquad
 \sum_j B_{ij}^\dagger B_{ij}=I .
$$
Write $K_i=U_i S_i$ with $S_i\ge0$ and extend the polar isometries to unitaries. Set $`t_i=\mathrm{Tr}\,S_i/d`$. Cauchy–Schwarz on the two matrices $S_i^{1/2}$ and $B_{ij}U_i S_i^{1/2}$ gives

```math
 f(T)=\frac1{d^2}\sum_{ij}|\mathrm{Tr}\, B_{ij}K_i|^2
 \le \sum_i t_i^2=:b_K.
```

For this Kraus list the correction $U_i^\dagger$ on branch $i$ attains $b_K$. The inequality $b_K\le1$ follows also from $`(\mathrm{Tr}\, S_i)^2\le d\mathrm{Tr}\,S_i^2`$ and trace preservation.

Write $`|A\rangle\!\rangle=(A\otimes I)\Phi`$. Form a matrix $X$ with columns $`|K_i\rangle\!\rangle`$ and a matrix $Y$ with columns $`\sqrt{p_i}|W_i\rangle\!\rangle`$ for a unitary mixture $R$ with probabilities $p_i$. Pad with zero columns to equal lengths. Then $XX^\dagger=J_E$, $YY^\dagger=J_R$ and

```math
 \sqrt{F(J_E,J_R)}=\|X^\dagger Y\|_1
   =\max_{Q\ {\rm unitary}} |\mathrm{Tr}\, Q^\dagger X^\dagger Y| .
```

The first equality follows by polar decomposition, since multiplying by the associated isometries on the supports preserves the nonzero singular values. The second follows by singular value decomposition.

Take $W_i=U_i$, $p_i=t_i^2/b_K$ and $Q=I$. This yields fidelity at least $b_K$. Conversely, for any maximizing mixture $R$ choose a maximizing $Q$. The columns of $XQ$ give another Kraus list $`K'_i`$ of $E$. Bounding each overlap by $`\mathrm{Tr}|K'_i|/d`$ and applying scalar Cauchy–Schwarz gives

```math
 \sqrt{F(J_E,J_R)}
 \le\sum_i\sqrt{p_i}\frac{\mathrm{Tr}|K'_i|}{d}
 \le\sqrt{b_{K'}} .
```

Thus $b(E)=\max_K b_K$. To get (1), take the columns as components of two purifications aligned by $Q$. Their overlap has squared magnitude $F$. The trace distance of two pure states is $\sqrt{1-F}$ by diagonalizing their difference on their span. Discarding the column register cannot increase this distance.

In the limit of exact recovery this recovers the unitary-mixture criterion of [Gregoratti and Werner, Proposition 2](https://arxiv.org/pdf/quant-ph/0209025#page=4). [Bäcker, Beyer and Strunz, Theorem 1](https://arxiv.org/pdf/2603.17010#page=2) use this criterion for unital channels followed by the identity in the memory problem. In dimensions above two, unitality alone is insufficient.

## 3. What recurrence forces

Assume now a single time-independent Hamiltonian on the visible system and its environment, with a fixed, independent environment state and $\hbar=1$. Purify that state with an untouched spectator. Write $\xi$ for the joint launch of this purification and the Bell pair, and $\mu$ for the probability measure of the Hamiltonian's energy in $\xi$. The Hamiltonian acts trivially on the spectator and the Bell reference. The Bell projector contains $\xi$, so

```math
 f(E_t)\ge|\langle\xi,e^{-itH}\xi\rangle|^2
       =\left|\int e^{-itx}\,d\mu(x)\right|^2. \tag{3}
```

This bound uses only the launch spectrum. Degeneracies and energy levels of zero launch weight do not enter.

### A finite deadline

Assume $\mu$ is supported on $r$ distinct energies. Fix any spacing $h$ greater than the last time of an earlier nonclassical tuple. For any integer $Q\ge5$ there is a late time
$$
 t=nh,\qquad 1\le n\le Q^{r-1},\qquad
 f(E_t)\ge \cos^2(2\pi/Q).
$$
Subtract one reference energy and take the other $r-1$ phases in turns at $0,h,\ldots,Q^{r-1}h$, modulo one. Divide the unit cube into $Q^{r-1}$ equal boxes. Two points share a box. At the difference of their times all relative phases are within $2\pi/Q$ of zero. The real part of the amplitude after removing the common phase is at least $\cos(2\pi/Q)>0$. This is a direct simultaneous recurrence estimate. See the [quantum recurrence theorem](https://doi.org/10.1103/PhysRev.107.337) and [Gupta and Short](https://arxiv.org/abs/2604.14995) for related recurrence-time questions.

Choose $Q$ with $\sin(2\pi/Q)<\delta$ in (2). **Some pair must expose quantum memory by time $hQ^{r-1}$.** The bound is conservative. It does not locate the first exposing pair. Conversely if every pair through time $T\ge h$ is classical, the launch needs
$$
 r>1+\frac{\ln(T/h)}{\ln Q}.
$$
This is a constraint on a specified closed model given a certified earlier margin $\delta$. It uses no estimate of individual energy spacings.

### How much spectral weight can be discrete?

Let $w$ be the total mass of the atoms of $\mu$, allowing countably many. The rest of $\mu$ may include singular continuous weight. For every fixed $h>0$,
$$
 \limsup_{n\to\infty} f(E_{nh})\ge w^2. \tag{4}
$$
To prove this, select finitely many atoms of total weight at least $w-\epsilon$. Their phases return simultaneously within any fixed angular tolerance of zero on a set of integers with positive lower density. Indeed at least $M^2/B$ ordered pairs of the first $M$ phase points share a box when $B$ boxes are used, by the sum of squared occupancies. Remove the $M$ diagonal pairs, halve the count to keep positive differences, and note that a fixed difference occurs at most $M$ times. There are at least $(M/B-1)/2$ suitable positive differences below $M$.

Let $\nu$ be the nonatomic remainder and $z_n=\int e^{-inhx}d\nu(x)$. Its average squared modulus tends to zero. Expand the square as a double integral. The average of $e^{-inh(x-y)}$ for $1\le n\le M$ tends to zero except when $h(x-y)$ is a multiple of $2\pi$. For each $y$ that exceptional set is countable, hence has zero $\nu$-measure. Bounded convergence proves the claim. Thus integers with $|z_n|>\epsilon$ have density zero. Arbitrarily late simultaneous returns of the chosen atoms occur outside this exceptional set. The remaining atoms contribute at most $\epsilon$ in modulus. Sending the tolerance and $\epsilon$ to zero in (3) proves (4).

If all pairs on the half-line admit classical explanations, then
$$
 \boxed{w^2\le\inf_{s>0} b(E_s),\qquad
 1-w\ \ge\ 1-\sqrt{1-\delta^2}}
$$
for every earlier finite tuple of margin $\delta$. Indeed each late return can be paired with any fixed earlier time once it is late enough. Use the lemma and (2), then take the upper limit. Pure point launch spectrum therefore forces every individual snapshot to be a unitary mixture and every finite tuple to be classical. A finite closed device is one case. The conclusion concerns explanations of finite tuples. It places no uniform bound on the classical storage used by their simulators.

For $w<1$ the bound is necessary. Continuous spectral weight alone does not supply the desired dynamics or preclude recurrences. The [clock construction](Clock.md) supplies a specific example. Dissipative descriptions require separate accounting for the degrees of freedom removed from the model.

## 4. Sharpness, examples and measurement limits

**A qubit calibration.** For $`E(\rho)=\mathrm{Tr}(\rho)\,\sigma`$ with $\sigma=\mathrm{diag}((1+s)/2,(1-s)/2)$, $0\le s\le1$, the nearest mixture has normalized Choi trace distance $s/2$. Every unitary mixture sends the mixed state to itself, and the completely depolarizing mixture attains the marginal lower bound. Its Choi state is $I/4$. It also maximizes fidelity, since discarding the reference increases fidelity and this candidate attains that bound on the product states. Monotonicity here follows from the purification formula above by allowing the discarded factor as an extra purifying system. Consequently
$$
 b(E)=\frac{1+\sqrt{1-s^2}}2,\qquad
 \frac{s/2}{\sqrt{1-b(E)}}=\sqrt{b(E)}\quad(s>0).
$$
The ratio tends to one as $s\downarrow0$. Hence the coefficient of one in (1) cannot be reduced uniformly.

**A unital obstruction on three levels.** Consider the antisymmetric channel with Kraus operators

```math
 K_{ij}=(|i\rangle\langle j|-|j\rangle\langle i|)/\sqrt2,\qquad 0\le i<j\le2 .
```

It preserves the identity. Every Kraus list lies in the same skew-symmetric matrix space, by the support of its Choi state. Every such three-by-three matrix has rank at most two by transposing its determinant. Thus $`(\mathrm{Tr}|K|)^2\le2\mathrm{Tr}\,K^\dagger K`$ and $b(E)\le2/3$. The displayed list attains the bound. This is the qutrit Werner–Holevo example. Any later Bell return above $2/3$ certifies a nonclassical pair with this snapshot.

The example admits a finite autonomous realization. In an environment with one blank and three distinct outcome labels, the isometry $`x\mapsto\sum_{i<j}K_{ij}x\otimes|ij\rangle`$ has image orthogonal to the blank sector. Let $S$ exchange that sector with this image using the isometry, and act identically on the remaining subspace. Then $H=\pi(I-S)/2$ gives $S$ at time one and identity at time two. The nonclassical pair follows without state recovery by the experimenter.

**What a Bell return cannot control uniformly.** In dimension $d$ let $P=I-|d-1\rangle\langle d-1|$ and use Kraus operators $P$ and $|0\rangle\langle d-1|$. The pair $(E,E)$ has an identity continuation and $f(E)=(1-1/d)^2$. Yet $E$ sends the uniform mixture of the first and last basis states to $|0\rangle$. A unitary mixture sends that input to a state bounded by $I/2$. Measuring $|0\rangle$ gives a probability gap of at least $1/2$. Even the ordinary worst-input trace distance stays large, so no dimension-independent estimate tending to zero in half diamond distance follows from Bell fidelity alone.

All estimates concern exact channel data. Statistical uncertainty, channel drift and imperfect isolation of the reference must be accounted for before using them in an experiment. The [numerical checks](recurrence.py) are synthetic and test selected bounds and constructions. No external observations or claims of priority enter the proofs.
