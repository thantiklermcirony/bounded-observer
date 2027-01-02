# How much can one site remember?

**R569 · Written theorem for independent review**  
[State at the cut](Cut.md) · [Time evolution](Layer.md) · [Return dynamics](Decay.md) · [Checks](orbit.py) · [Output](orbit.txt)

Independent occupations need not give writable memory. A maximally mixed bank of modes has maximal occupation entropy and cannot be changed by a unitary on that bank. Here the original one-site cut of the open stack supplies both fluctuations and usable contrast. The equal-occupation cut of the very same state has zero local writing capacity for these operations.

## 1. A criterion for storing a positive fraction of the mode count

Take $r q^2$ fermion modes with $r$ fixed. Start with a number-conserving Gaussian state with one-particle occupation matrix $0\le C\le I$. This includes restrictions of pure Slater states. The writer applies the exterior action of

$$
 S(V)=I_r\otimes V\otimes\bar V,\qquad V\in U(q).
$$

The resulting occupation matrix is $C_V=S(V) C S(V)^\dagger$. The reader has access only to these modes. It may measure calibrated number-preserving tests. Define the group average $`C_0=\int C_V\,dV`$ using normalized Haar measure and

```math
 \Delta_q=q^{-2}\|C-C_0\|_F^2 .
```

**Theorem.** A positive asymptotic rate of reliable classical bits per $q^2$ is possible for all sufficiently large $q$ exactly when $\liminf\Delta_q>0$. On such a sequence at least $\exp(c q^2)$ messages can be written with worst-case error $\le\exp(-c' q^2)$, with positive constants depending on $r$ and a lower bound for $\Delta_q$. There are at most $r q^2+o(q^2)$ bits at vanishing error. Rates count messages. They do not include the cost of control or readout. Scaling with mode count does not imply scaling with physical area.

**Converse.** Write $`\mathcal H(C)=\mathrm{Tr}\,s(C)`$ with $s(p)=-p\log p-(1-p)\log(1-p)$. This is the Gaussian state's entropy by independent occupation. A possibly non-Gaussian mixture of code states with mean occupation $\bar C$ has entropy at most $\mathcal H(\bar C)$ by subadditivity in the modes diagonalizing $\bar C$. Group averaging sends $\bar C$ to $C_0$. Trace concavity gives $\mathcal H(\bar C)\le\mathcal H(C_0)$ since in an eigenbasis of $C_0$ its diagonal is a doubly stochastic mixture of eigenvalues of $\bar C$. The [Holevo bound](https://arxiv.org/abs/quant-ph/9611032) and the entropy bound conditional on a wrong guess give, for $M$ equiprobable labels and average error $p$,

$$
 (1-p)\log M-\log 2\le\mathcal H(C_0)-\mathcal H(C).
$$

If $\Delta_q\to0$ on a subsequence, the mean squared difference of ordered eigenvalues tends to zero there. Expanding $\mathrm{Tr}(C-C_0)^2$ and using the doubly stochastic eigenbasis change bounds it below by the sum of squared ordered differences. Uniform continuity of $s$ gives a bound of $o(q^2)$. This proves necessity. The general ceiling follows from $\mathcal H(C_0)\le r q^2\log 2$.

**Packing the orbit.** The group average is an orthogonal projection in Frobenius metric. For Haar $V$,

```math
 F(V)=q^{-2}\|C-C_V\|_F^2,\quad
 \mathbb E F=2\Delta_q,\quad
 |F(V)-F(W)|\le \frac{16 r}{\sqrt q}\|V-W\|_F .
```

Use $`\|C\|_F\le\sqrt r q`$ and $`\|S(V)-S(W)\|_F\le2\sqrt{rq}\|V-W\|_F`$. For $\Delta_q\ge d>0$, apply [Meckes and Meckes, Corollary 17](https://arxiv.org/pdf/1210.2681#page=13) to $-F$. The chance that $`F<d`$ is at most $\exp(-c_d q^2)$. Comparing pairs of independent Haar choices gives the same bound by invariance. A union bound gives $\lfloor\exp(c q^2)\rfloor$ labels with every pair of occupations at squared distance at least $d q^2$ for small enough $c>0$.

**A decoder on one site.** Label the packed matrices $C_j$ and put $L_j=C_j-C_0$. Its eigenvalues lie in $[-1,1]$. Test whether $d\Gamma(L_j)$ is at least $q^2(\Delta_q-d/4)$. On input $k$ the mean is

```math
 \mathrm{Tr}(L_j C_k)=q^2\Delta_q-\tfrac12\|C_j-C_k\|_F^2.
```

The positive and negative answers have margins at least $d q^2/4$. For a Hermitian contraction $L$ the generating identity in [Cut §1](Cut.md) gives

```math
 \log\langle e^{t d\Gamma(L)}\rangle
 =\log\det(I+\sqrt{C_k}(e^{tL}-I)\sqrt{C_k})
 \le t\,\mathrm{Tr}(C_k L)+\tfrac e2 r q^2 t^2
 \qquad (|t|\le1).
```

Here $e$ is Euler's number. Use $\log(1+x)\le x$ on the eigenvalues and bound the exponential remainder. Choosing a small fixed $|t|$ with the sign of the tail bounds each wrong answer by $\exp(-c_1 q^2)$.

Test the labels sequentially, stopping at the first positive. These are projective thresholds retaining only the yes/no result. Resolving all occupations separately might disturb later tests more. Purify the input for the estimate. Along the correct branch the unnormalized vector differs from the original by at most $M\exp(-c_1 q^2/2)$ by telescoping the projections, each of norm at most one. Its squared norm is the success probability. Decrease $c$ to obtain uniform exponentially small error. This decoder can require exponentially many tests.

**Persistence.** The proof works if the states remain number-conserving Gaussian and each actual occupation remains within $d q/(8\sqrt r)$ in Frobenius norm of the planned one. The margins reduce to $d q^2/8$. In particular, if the whole pure state evolves after writing by the one-particle Hamiltonian $-\log T$ of [R566](../Draft-R566/Fock.md), its operator norm is uniformly bounded by a constant $K$ since $T,T^{-1}$ are bounded. The full projector of rank $4q^2$ changes by at most $4K q |t|$ in Frobenius norm, by differentiating. Compression cannot increase the norm. This gives a fixed nonzero interval of unknown layer times after writing on which the same site decoder works. The bound concerns delay before an ideal readout. It does not pay for the duration of the decoder, guarantee arbitrarily long storage or identify layer time with spacetime time.

## 2. Does the unmodified stack meet this criterion?

Yes under [Cut §2](Cut.md). Use the original midpoint, and let $C$ be its restriction to the four spin and hand components at site A, so $r=4$. Conditional on the tuple, $C$ differs by $o(q)$ in Frobenius norm from the block-diagonal list $C(x_a-x_b)$ with $C(\theta)$ the corresponding principal block of $P(\theta)=1_{(1,\infty)}(T(\theta))$. This replacement changes $\Delta_q$ by $o(1)$ by contractivity of averaging.

The action $V\otimes\bar V$ on matrices splits into the identity line and the irreducible traceless space. Indeed an invariant subspace containing an off-diagonal entry contains one matrix unit by averaging with diagonal phase characters. Permutations give all off-diagonal units and rotations give the diagonal differences. A nonscalar diagonal matrix acquires an off-diagonal entry under a suitable rotation. Averaging therefore leaves just two scalar color blocks per pair of internal indices. The identity line has weight $q^{-2}$ and the other block is fixed by the color trace. By weak convergence of the angular differences to Haar measure,

```math
 \Delta_q\ \longrightarrow\
 \Delta_\infty=\int\mathrm{Tr}_4 C(\theta)^2\,d\theta-
 \mathrm{Tr}_4\left(\int C(\theta)\,d\theta\right)^2 >0 .
```

All integrals use normalized Haar measure. At zero angle the compression is $I_4/2$ by the two site parities on opposite hands. At the configuration of five fifth roots of unity with the fifth door equal to one, the diagonal hand matrix is $B=(5+b)I$. The upper-hand compression of $P$ is at most $(5+b)^{-1}I$ because $P\le T$ and the upper block of $T$ is $B^{-1}$. The uniform spectral gap makes the symbol continuous. These two values prove strict inequality without numerical quadrature.

This also gives an occupation variance balance for the same state. With $`\gamma=\int\mathrm{Tr}_4 C(\theta)(I-C(\theta))\,d\theta`$ from Cut and $`C_*=\int C(\theta)\,d\theta`$,

```math
 \gamma+\Delta_\infty=\mathrm{Tr}_4 C_*(I-C_*).
```

This identity partitions one-particle occupation variance, not von Neumann entropy. In the calibrated split of Cut §5 one has $C=I/2$, so the same kind of local writing is impossible even with maximal fluctuations.

## 3. Can the same doors write?

**In principle, with calibration.** Almost every tuple generates dense color control by words in the four relative doors and their inverses. With Haar probability one, powers of the first relative door are dense in its diagonal torus because nontrivial integer relations on its eigenangles are null sets. In that basis the next relative door has a column $v$ with no zero entry. Thus the closure also contains all phase rotations generated by $vv^\dagger$. Conjugate by the diagonal torus. The real spans of the sine and cosine Fourier coefficients give both Hermitian generators of every off-diagonal pair. Together with the diagonal these span all Hermitian matrices. The product formula for exponentials proves density. Absolute continuity at each finite $q$ suffices. A sufficiently small fixed operator error preserves the writing margin by §1. This prices neither finding the words nor implementing the site-selective exterior action.

**How short is too short?** Set $D=\sqrt{\beta/q}$. On the event $S=O(q^2/\beta)$ in [Decay §2](Decay.md), the four relative doors $V_j$ obey $`\|[V_j,V_k]\|_F/\sqrt q\le C'/D`$. Hence for every word $V$ of length $l=o(D)$, $`\|[V_j,V]\|_F/\sqrt q=o(1)`$ uniformly, by the product rule. Approximate $C(\theta)$ uniformly by a fixed trigonometric polynomial. Each character becomes a fixed word in the commuting approximants and its conjugate tensor factor. Thus

```math
 \sup_{|V|\le l} q^{-1}\|[C,S(V)]\|_F\longrightarrow0
```

by the product rule for commutators and Frobenius tensor norms. Replacing $C$ by its symbol costs $o(q)$ uniformly under conjugation. Take the angular approximation error to zero last. The mean occupation of any such code stays within $o(q)$ of $C$. The entropy argument in §1 rules out positive rate per $q^2$ with such short words. The [R567 filtered pulses](../Draft-R567/Pulse.md) at fixed exposure also have this vanishing contrast for any fixed number of pulses by [Cut §3](Cut.md), even though they can reveal order. The latter assertion uses small angular displacement of the filtered force.

**One macroscopic bit in order $D$ calls.** Put $F_j=D\nabla_j S$ for the five unfiltered score matrices from [Decay §4](Decay.md), $K_j=I_4\otimes(F_j\otimes I-I\otimes\bar F_j)$. Their operator norms are bounded with high probability. For some $c_0>0$,

```math
 q^{-2}\sum_j\|[C,K_j]\|_F^2\ \xrightarrow{\Pr}\ c_0 .
```

To compute the limit use the joint coupling in Decay §4, including the doors. Replacing the projector by the commuting symbol costs $o(1)$ by the uniform norm bounds. First approximate the cut by the same fixed trigonometric polynomial of the actual doors as above, so no choice of diagonalizer has to agree between the comparisons. For the Gaussian matrices in the common commuting frame, changes to the left and right index have disjoint off-diagonal support. Summing over the five score components, the expected squared entry for a change $a\to c$ is $3K(x_a-x_c)/q$, the trace of the Hessian in [Gauge §1](../Draft-R566/Gauge.md). Here $K(z)=25-|1+\sum_{j=1}^4 e^{iz_j}|^2$. The right-index contribution agrees after integration, giving

```math
 c_0=6\iint K(z)\|C(y+z)-C(y)\|_F^2\,dy\,dz>0 .
```

The empirical triples converge to the product of uniform measures. The integral is positive by nonconstancy and $K>0$ off zero. Conditional variance is $O(q^{-2})$ since only $O(q^2)$ independent unordered pairs occur, each with fourth moment $O(q^{-2})$ and coefficient $O(1/q)$ after summing the unaffected index. For an individual score replace $3K$ by its Hessian diagonal, positive almost everywhere by the derivative for a triple with the chosen index and two different remaining phases.

There is a quantitative relation between the cost signal and the capacity criterion. Set $z_i=e^{i\theta_i}$, $z_5=1$. Expanding $K$ in characters and integrating first over the base angle gives

```math
 c_0=12\left(20\Delta_\infty+\sum_{i\ne j}
 \left\|\int z_i\overline{z_j} C(\theta)\,d\theta\right\|_F^2\right)
 \ge240\Delta_\infty .
```

Here the constant coefficient is 20, and the other terms of $K$ each have coefficient minus one. Orthogonality of the characters gives the squared norms.

Consequently any one fixed score gives $`\|[C,K_j]\|_F/q`$ bounded below with high probability. Choose a sufficiently small fixed nonzero $u$. Taylor expansion of $e^{iu K_j}$ costs $O(u^2)$ in normalized Frobenius norm beyond the linear change since the generator is bounded. The identity and this pulse separate the occupation matrices by at least a fixed multiple of $q$. Test $d\Gamma(C_{\rm pulse}-C)$ at the midpoint of its two means to get exponentially small error by §1. [Pulse §§1 and 5](../Draft-R567/Pulse.md) apply with a single tangent insertion and no angular filter or enlarged rectangles. The score is a fixed real combination of conjugated elementary loop parts times $D$. Taking $q^2$ cycles makes the one-particle operator error $o(1)$ in $O(D)$ calls. For $\eta=O(\sqrt q/D)$ bounding the distances of the elementary loops from identity, the logarithm versus imaginary-part error, the product error and the rounding error together are $O(D\eta^3+D^2\eta^2/q^2+q^2\eta)=o(1)$. Only occupation contrast is required, so no small full-wedge norm error is needed. Conversely $o(D)$ calls cannot give that contrast with individual words. This is a matching cost for **macroscopic occupation separation**. The cost of writing the entire exponential code and the shortest cost for an arbitrary binary discriminator remain open.

## 4. Boundaries

The [checks](orbit.txt) compare the analytic symbol at coincidence and at the fifth roots, quadrature of the two contrast terms, finite phase lists and numerical score controls. The growth claims are analytical. The letter is a choice of reversible operation. Nothing here supplies the source of letters, chooses a preferred code or removes the work of making a new blank state. As [Fock §1](../Draft-R566/Fock.md) stresses, a scalar partition function alone does not force access to the modes and their controls.
