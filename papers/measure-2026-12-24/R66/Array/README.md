# How much can one receiver learn from a finite array?

**R66 · Preparation, interrogation and return**  
[Gravitating array](../Patch/README.md) · [General causal bound](../Causal/README.md) · [Checks](check.py) · [Results](results.txt)

Compare readers under the **same** small local phase mechanism. The number of cells, how long they have been preparing, and whether their records can travel back are separate resources. Assume the shape interaction of [Patch](../Patch/README.md). Use the classical metric sourced by mean stress, the same mark and a common $g$ at all active sites. Require zero local mean $J_i$ while writing. The quantum gates use only their prescribed address and slot. Neither the final register nor a gate can separately query strain, clock duration, message frequency, or another field for the unknown label.

Each cell is used once. Before return the unitary is
$$
 e^{i\theta(K+\Delta_K)J_{\rm tot}},\qquad J_{\rm tot}=\sum_{i=1}^N J_i,\qquad
 \theta=g m R\epsilon^4/(\hbar\lambda),\qquad |\Delta_K|\le26000\epsilon^2 .
$$
For lower bounds, give the receiver every accessible cell, all flags and any purification. Law-independent processing cannot improve on access to the complete input to the processing. The gates can have different travel times in the three spacetimes. They implement the same circuit within common conservative clock windows. Reading those times would be a different channel.

## 1. A sharp threshold with coherent preparation

Let $p_j$ be the distribution of $J_{\rm tot}$ on any pure preparation or a purification. Its characteristic function at the phase difference is the overlap. Asymptotically perfect three-way discrimination requires every pair overlap to vanish, by applying the proposed measurement to each binary subproblem and Cauchy–Schwarz on each outcome. If $N\theta$ stays bounded, replacing the three angles by $-\theta,0,\theta$ changes the overlaps by $o(1)$.

Put $X=\cos(\theta J_{\rm tot})$. The first two Fourier moments must vanish, so $\mathbb E X\to0$ and $\mathbb E X^2\to1/2$. On a subsequence with $N\theta\le b<2\pi/3$, $l=\cos b>-1/2$ and $l\le X\le1$. The pointwise inequality $X^2\le(1+l)X-l$ then gives a contradiction. Thus
$$
                         \liminf N\theta\ \ge\ 2\pi/3. \tag{1}
$$
An equal superposition with all labels equal achieves the critical value, with error tending to zero. For a continuous gain dial $0\le\theta\le\theta_{\max}$, the condition $\liminf N\theta_{\max}\ge2\pi/3$ suffices. Clip $2\pi/(3N)$ to the allowed interval. This achievability assumes the return and preparation fit the specified cube. Compare [Causal §3](../Causal/README.md) for a different cost using nonnegative energy.

A useful bound at the other end follows from $`1-|\mathbb E e^{itJ}|^2\le t^2\mathrm{Var}\, J`$ by comparing independent copies. The excess of average success over $1/3$ is at most the average trace distance from the flat output. For purified states the distances are bounded by $`(1+52000\epsilon^2)\theta\,\mathrm{sd}\,J_{\rm tot}`$. If $N\theta\to0$ even unrestricted initial entanglement cannot help. Zero total pressure uncertainty removes the phase signal exactly.

**Numerical comparison at fixed resources.** Take exactly [the calibrated cube](../Patch/README.md) with $N=512^3$, $\epsilon=2^{-12}$ and $\theta=2\pi/(3N)$. Give each law prior probability $1/3$. The flat term has distance zero from itself. Thus the upper bound on success for a product preparation, even granting a joint measurement, is
$
 \frac13+\frac23(1+52000\epsilon^2)\theta\sqrt N <0.333455
$
because the independent variances add and each is at most one. With independent equal weights on the three levels replace $\sqrt N$ by $\sqrt{2N/3}$, giving less than $0.333433$. The identical-label superposition succeeds with probability above $0.99999297$ in the ideal protocol, uniformly in the allowed bias. The factor-of-order-one change in success is a consequence of **how the same sites are prepared**. The comparison fixes the phase, interaction, available cells and readout channel. It does not optimize other interactions or account for additional stress fluctuations in the geometry.

## 2. A sharp threshold with limited preparation

Suppose the input starts in a product across cells, with any local ancillas, and is prepared by $P$ layers of disjoint nearest-neighbor gates in a cubic array of $N=L^3$ cells. Allow local randomness with independent sources. Include common prearranged deterministic schedules, but no shared random or quantum state bypassing the preparation depth. At the end of preparation, measuring all commuting $J_i$ would give a classical dependency graph. Connect two sites if their backward supports can meet. Any two sets with no connecting edge have independent measurement results by disjoint input cones. Its maximum closed neighborhood size is at most
$$
 B=\min(N,(4P+1)^3).
$$
Use the worst-case support radius for other gate schedules. Let $B\theta_{\max}\to0$. Then for cubes with enough time for collection the **necessary and sufficient** condition for vanishing error within the preparation budget, up to fixed layer factors in the schedule, is
$$
                         NB\theta_{\max}^2\longrightarrow\infty. \tag{2}
$$

**Why a bounded product cannot suffice.** Small variance alone would only exclude very small values of $NB\theta^2$. To handle every bounded value, including a large one, take $|t|B\le1/100$ and put $Z_i=\exp(itJ_i)-1$. Then $|Z_i|\le |t|$ and $|\mathbb E Z_i|\le t^2/2$ by zero mean. For a set $S$ define $F(S)=\mathbb E\prod_{i\in S}(1+Z_i)$, $F(\varnothing)=1$. Group the expansion by the connected component $A$ of a chosen $i$ among selected factors. The rest has no edge to $A$, so

```math
 F(S)=F(S\setminus\{i\})+
 \sum_{i\in A\subset S\ {\rm connected}}
   \mathbb E\prod_{v\in A}Z_v\, F(S\setminus N[A]).
```

Here the sum includes $A=S$ if connected and $N[A]$ includes $A$. A rooted connected set of $r$ sites has a spanning ordered tree. Encode a depth-first tour by $r-1$ up and $r-1$ down symbols, and a neighbor index for each new vertex. Thus there are at most $(4B)^{r-1}$ such sets.

Inductively each one-site ratio $`F(S)/F(S\setminus\{i\})`$ differs from one by at most $10Bt^2$. Indeed the deleted-neighborhood ratio in a term of size $r$ is at most
$(1-10Bt^2)^{-rB}\le\exp(20B^2 t^2r)\le1.01^r$.
The singleton contributes at most $1.01t^2/2$ and the rest at most

```math
 \sum_{r\ge2}(4B)^{r-1}|t|^r\,1.01^r
   =\frac{4B t^2\,1.01^2}{1-4.04B|t|}<5Bt^2 .
```

This closes the induction including nonvanishing. Multiplication of the ratios gives
$$
              |F(\text{all})|\ge \exp(-20NBt^2).
$$
The flat and one curved trial have phase separation at most $(1+52000\epsilon^2)\theta_{\max}$. Along a bounded subsequence of (2) the overlap cannot vanish. This argument permits overlapping preparation cones and an arbitrary final measurement.

**An attaining family.** Tile a fixed fraction of the cube with subcubes of side $b=\min(L,1+\lfloor P/3\rfloor)$, each with $M=b^3$ sites. Thus $M$ is within fixed factors of $B$. From a blank product, put an independent superposition of all $+1$ and all $-1$ on each subcube via the three sweeps in [Patch §5](../Patch/README.md). Use local root preparation as part of the input. Reverse the sweeps after writing and read the quadrature with mean $\sin(2M\theta(K+\Delta_K))$ (choose the sign of the Pauli measurement accordingly). The approximately $N/M$ resulting signs are independent conditional on the law and bias. At small $M\theta$, thresholds $\pm M\theta$ on their mean have a gap at least $M\theta/2$ from each ideal class. Chebyshev bounds the error by $4/(\lfloor L/b\rfloor^3 M^2\theta^2)$. Use the maximum gain. Equation (2) makes the error vanish uniformly.

The classical signed count can be collected in $O(L)$ extra layers. Group neighboring subcubes in octets, padding to a dyadic side at most twice as large or omitting empty children. At scale $r$ route at most eight $O(\log(r+2))$-bit words per parent by rectilinear paths in the parent. Serialize the eight routes, pipeline bits, and add locally by carries. Different parents at a scale are disjoint. This costs $O(r+\log(r+2))$ steps at that scale and the dyadic sum is $O(L)$. One may pad virtually by clipping each rectangular subdivision to the occupied cube and choosing the inside corner as parent. This bound assumes ordinary digital processing and $O(\log(N+2))$ workspace per active counting station with blank scratch and an output site. Local dilations can retain all discarded bits in additional storage. These are extra resources. The finite single-block example needs no distributed tally. For the asymptotic tally take the cube a sufficiently small fixed fraction of the horizon to cover the constants.

If $B\theta_{\max}\to0$ fails while $N/B\to\infty$, many subcubes can each be given a fixed small phase whenever $B\theta_{\max}$ is bounded below. This also gives vanishing error by the same averaging argument after reducing the gain. For a bounded number of large subcubes there can be a finite coherent crossover. Equation (1) gives the exact unrestricted threshold, without claiming the same optimal constant at every preparation depth.

## 3. Convert the resources to the expanding experiment

At fixed $\lambda$ every receiver has a bounded cone by [Patch §6](../Patch/README.md). For fixed $m,\hbar,g_{\max}$ a cube filling a small fixed fraction of the cone has
$$
 N\asymp \frac{1}{m\lambda},\qquad
 N\theta_{\max}\asymp\frac{\epsilon^4}{\hbar\lambda^2},\qquad
 N B\theta_{\max}^2\asymp\frac{m B\epsilon^8}{\hbar^2\lambda^3}.
$$
The constants include the pulse integral and the geometric fraction of the cone. The first relation is for $\lambda\to0$. A larger ambient universe at fixed clock and density cannot substitute for a growing cone.

| Preparation | Cost for vanishing error with fixed $m,\hbar$ and a tunable drive |
|---|---|
| Independent sites, with a local preparation of bounded depth | $\lambda=o(\epsilon^{8/3})$ |
| Depth such that $B\asymp\lambda^{-s}$, $`0<s<1`$ | $\lambda=o(\epsilon^{8/(3+s)})$ |
| Full coherent sweeps | $\lambda$ of order $\epsilon^2$ suffices with a sufficiently small prefactor. The sharp constant at specified $N$ is (1). |

For the first two rows the small-block condition is automatic whenever the candidate product $NB\theta_{\max}^2$ stays bounded, since $B/N\to0$. In the sufficient direction one may cap $M\theta$ at a small constant so that either averaging bound applies. Equivalently the clock duration grows faster than $\epsilon^{-8/(3+s)}$ in the first two rows. The laws use different preparations on exactly the same mean background. This locates an assumption about the observer that materially changes the result.

**A second price, visible in the stress.** If the prepared pure state is to be almost perfectly distinguishable from its neighbor then $`\theta\mathrm{sd}\,J_{\rm tot}\ge1-o(1)`$. Therefore at any interior point of the pulse where $w\ne0$ the rms of the cube-averaged internal pressure difference in matter-density units satisfies

```math
 \mathrm{sd}\,\bar\Pi=
   \frac{2g|w|}{N}\mathrm{sd}\,J_{\rm tot}
   \ \ge\ (1-o(1))\frac{2|w|\hbar\lambda}{Nm R\epsilon^4}.
```

With $N\asymp1/(m\lambda)$ this cannot tend to zero if $\lambda$ is a fixed positive multiple of $\epsilon^2$. This is a warning for the expectation source. It does not prove that its predicted phase is wrong. A theory with dynamical metric fluctuations would have to control that stress or show how it can be removed without losing the result.

The [checks](check.py) test the overlap argument, the three possible preparations, the small-phase estimates, and edge schedules. The [Lean statements](Array.lean) give the algebra behind the threshold. No measurement here alone selects the hyperbolic law.
