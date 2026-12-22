[All studies](../../ORDER.md) · [Original source](../../collection/Locality/Thermal.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How far must one thermal update reach?

[Earlier population equation](../Collective/Negentropy.md) · [Finite checks](../../collection/Locality/thermal.py) · [Results](../../collection/Locality/thermal.txt)

**One pair of readings can come from an equilibrium chain with strictly local interactions. Reproducing the same equation as an exact update for every initial condition makes a much stronger demand.** With the old choice of 450 spins, even the conditional mean requires at least one output capable of consulting 449 of them in the worst case when starting without a summary. A third observation can expose the difference between a pair drawn from equilibrium and a sequence of scheduled updates.

We separate three questions. How much of a fresh input must be available? What can a local equilibrium state encode? Does continuous thermal evolution of that state reproduce the required sequence? The constructions below use only the specified graph and its neighbours. No geometry of the ambient space is required.

## 1. The prescribed update

Take two blocks of $N$ spins $`s_i,t_i\in\{-1,1\}`$ with means $x,y$. Fix $A>0$. The candidate one-step law redraws the second block independently given the first, with each new spin of mean $f(x)=\tanh(Ax)$. Thus

$$
\mathbb E[y\mid s]=f(x),\qquad N\mathrm{Var}(y\mid s)=1-f(x)^2 .
$$

A thermal construction starts from the dimensionless energy

$$
\beta E(s,t)=-\frac{A}{N}\left(\sum_i s_i\right)\left(\sum_j t_j\right).
$$

Its equilibrium weight $e^{-\beta E}$ factors over $t_j$ at fixed $s$, giving exactly the required update. Summing over $t$ gives the earlier count weight $\binom{N}{N(1+x)/2}[2\cosh(Ax)]^N$. Resampling one entire block conditional on the other preserves the joint Gibbs measure. For two pairs with the same retained block the forward flux equals the marginal probability of that block times the product of the two conditional probabilities, symmetric under reversal. One may also refresh each target spin in turn while the source remains fixed. The targets are conditionally independent.

The alternating schedule gives the [reversible count chain](../Collective/Negentropy.md#3-when-the-same-law-describes-an-interacting-population) when we read the most recently refreshed block. This does not imply reversibility of a composite sweep on both labelled blocks. The preparation, inverse temperature, schedule and access to the whole source are physical inputs.

## 2. An exact lower bound on access to fresh information

**Claim.** Let an algorithm generate any collection of output spins. For each output, after fixing all random choices independently of the input, assume it can be evaluated by reading at most $d$ source spins along every path. Reads may be adaptive. Random choices can be shared across outputs. There is no other input-dependent state. If the conditional mean of their average is $\tanh(Ax)$ for **every** input configuration, then

$$
d\ge 2\lceil N/2\rceil-1 .
$$

The condition is a bound on total dependence along a decision path, including any work used to prepare summaries. A system that starts with a record of the count already available falls outside this bound.

**Proof.** For fixed randomness each leaf of a decision tree contributes its output times a product of factors $(1\pm s_i)/2$. Repeated queries can be removed. The resulting function is multilinear of degree at most $d$ on the cube. Averages over randomness and outputs have the same bound. Average also over permutations of the source. A product of $k$ distinct spins averages to

$$
\binom Nk^{-1}\sum_{j=0}^k(-1)^{k-j}\binom{n_+}j\binom{N-n_+}{k-j},
$$

a polynomial of degree at most $k$ in the plus count $n_+$. Thus a degree-$`d`$ polynomial in $x$ must agree with $f$ on the grid. Take its odd part by subtracting the value at $-x$ and dividing by two. On positive grid sites, dividing by $x$ now gives a polynomial in $u=x^2$ of degree at most $\lfloor(d-1)/2\rfloor$ which interpolates

$$
g(u)=\tanh(A\sqrt u)/\sqrt u .
$$

There are $m=\lceil N/2\rceil$ distinct positive sites. We next show that the divided difference of order $m-1$ is strictly nonzero, forcing degree at least $m-1$. A constant starting polynomial already fails since $f(1)\ne f(-1)$.

For an elementary proof factor the even polynomial

$$
C_l(z)=\tfrac12[(1+z/(2l))^{2l}+(1-z/(2l))^{2l}]
=\prod_{j=0}^{l-1}(1+z^2/b_{lj}^2),\quad
b_{lj}=2l\tan((2j+1)\pi/(4l)).
$$

The roots follow by taking the $2l$-th roots of $-1$ in the ratio of the two binomials. The constant term is one. As $l$ tends to infinity, $C_l(z)$ and its derivative tend to $\cosh z$ and $\sinh z$ at every real $z$. Therefore

```math
g(u)=\lim_{l\to\infty}\frac{C_l'(A\sqrt u)}{\sqrt u\, C_l(A\sqrt u)}
=\lim_{l\to\infty}\sum_{j=0}^{l-1}\frac{2A}{b_{lj}^2+A^2u}.
```

On any fixed distinct $u_1,\dots,u_m$, each summand has divided difference
$2A(-A^2)^{m-1}/\prod_i(b_{lj}^2+A^2u_i)$, by the recursive definition. All have the same sign. The first summand alone has nonzero limiting magnitude since $b_{l0}\to\pi/2$. The divided difference is a finite linear combination of function values, so it commutes with this limit. This proves the claim. Interpolation on the $m$ sites also gives an odd polynomial of degree $2m-1$. That establishes the exact polynomial degree, without guaranteeing a sampling algorithm of the same depth.

**If the conditional variance also matches** and the outputs are independent given $s$, write $f_j=\mathbb E[t_j\mid s]$ and $\bar f=N^{-1}\sum_j f_j$. Then

$$
1-\bar f^2-N\mathrm{Var}(y\mid s)=N^{-1}\sum_j(f_j-\bar f)^2 .
$$

Zero discrepancy forces every $f_j=f(x)$. In that case every output needs the polynomial degree above, and flipping any input alone changes each output probability. In a fixed pairwise heat bath with fields $h_j+\sum_i J_{ji}s_i$, injectivity of the hyperbolic tangent gives $h_j=0,\ J_{ji}=A/N$ by comparing opposite inputs and single flips. Correlated outputs can defeat this last inference by adding covariances.

**Finite tolerance.** For a depth-$`d`$ approximation take $m'=\lfloor(d+1)/2\rfloor+1$ distinct positive grid sites $x_i$ and $w_i=1/[x_i\prod_{j\ne i}(x_i^2-x_j^2)]$. The weighted sum annihilates the odd part of any degree-$`d`$ polynomial by interpolation. Thus the maximum absolute error on all configurations is at least

$$
\frac{|\sum_i w_i\tanh(Ax_i)|}{\sum_i|w_i|}.
$$

At $N=450,A=1.05$ the [computed examples](../../collection/Locality/thermal.txt) give lower bounds around 0.06048 at depth one, 0.00462 at depth three and 0.000323 at depth five. They use evenly spaced positive sites rounded to the grid. These numerical certificates are only lower bounds. The exact 449-input requirement cannot be read as a comparable requirement for a noisy experiment.

## 3. Local equilibrium with the smallest possible separator

Can strictly local interactions reproduce the exact joint distribution of the two visible blocks in equilibrium? Yes, with additional memory. To measure that memory, suppose a discrete separator $Z$ makes the two blocks conditionally independent. The matrix of their joint probabilities is then a sum of at most $|\mathcal Z|$ outer products.

Grouping visible spins by their two plus counts $i,j$ gives a matrix proportional to

$$
\binom Ni\binom Nj K_{ij},\qquad K_{ij}=\exp[A(2i-N)(2j-N)/N].
$$

After removing positive row and column factors the entries are $(e^{4Ai/N})^j$. The $N+1$ bases are distinct, so this Vandermonde matrix has full rank. **Every such separator needs at least $N+1$ possible values.** This requires at least nine fixed-width bits at $N=450$. It concerns exact distributions with a classical discrete separator. It gives no such bound on approximate factorizations or quantum mediators.

Here is a construction attaining that size. Along each block put a counter after each spin in a chain. Each counter takes $q=N+1$ values. Read inward from a fixed initial counter zero at the outer edge. If the spin encodes $b=0,1$ for minus and plus, assign the local weight

$$
T_b=(1-\epsilon)P_b+\epsilon U,
$$

where $P_b$ adds $b$ modulo $q$ to a row-indexed counter and every entry of $U$ is $1/q$. This is a weight on three consecutive variables, the preceding counter, spin and next counter. Here $\epsilon$ is a model parameter. Every entry is positive. Summing over the interior counters, a block with count $i$ produces row $i$ of

$$
T=rI+(1-r)U,\qquad r=(1-\epsilon)^N,
$$

since the uniform matrix absorbs every shift. Connect just the two innermost counters by the weight $B=T^{-1}K T^{-\top}$. Marginalizing both terminal counters now yields $T B T^\top=K$ exactly, configuration by configuration.

All weights are strictly positive for $\epsilon=e^{-2AN}/(16N)$. Indeed $T^{-1}=I+\delta(I-U)$ with $\delta=(1-r)/r\le e^{-2AN}/15$ by $r\ge1-N\epsilon$. Each row of $I-U$ has absolute sum at most two. Therefore each entry of $B-K$ has magnitude at most $`(4\delta+4\delta^2)e^{AN}<e^{-AN}`$, less than the smallest entry of $K$.

Taking negative logarithms produces **finite** dimensionless energies on triples and one central pair. The last counter on either side separates the visible blocks. Local single-variable heat-bath refreshes preserve this Gibbs law by the flux calculation in §1. At positive rates for every variable they connect all configurations because the weights are positive. One can also hold one visible block fixed and let everything else equilibrate to obtain its exact limiting conditional law.

The cost is real. These coefficients depend on $N$ and $A$. Our explicit sufficient noise is exponentially small and the energy contrasts grow with size. At $N=450$ direct floating-point evaluation of that noise can underflow. The construction uses no zero weights at finite $N$ mathematically. It provides neither uniform energy bounds nor a fast sampling time. It moves the global count into correlations built during preparation.

## 4. A third reading exposes the missing clock

Consider a finite classical system at full-support equilibrium, with a continuous-time generator $Q$ reversible in that measure. Let $R$ be a measure-preserving reflection exchanging the two blocks, $R^2=I$, with $RQ=QR$. Both the direct energy and the counter construction satisfy these conditions with mirror-matched heat-bath rates. Read the left count, then the right, then the left at equal intervals $\tau$. Reads are passive. The observed counts are allowed to vary independently in the state space.

In the frame that reflects the system after each interval the observable is always the left count. The one-step operator is $K=R\exp(\tau Q)$, self-adjoint in the equilibrium inner product. Let $\Pi$ be orthogonal projection onto functions of the left count, which is conditional expectation given that count. The observed one- and two-step conditional operators are $P_1=\Pi K\Pi$ and $P_2=\Pi K^2\Pi$ on that subspace. Thus

$$
P_2-P_1^2=\Pi K(I-\Pi)K\Pi \succeq 0 .
$$

Its quadratic form on a count function $g$ is exactly $`\|(I-\Pi)K g\|^2`$. **The defect cannot vanish identically at any finite interval.** If it did, the count subspace would be invariant under $K$ and therefore under every polynomial of $K$. Since $\exp(\tau Q)$ has strictly positive eigenvalues and commutes with $R$, the matrix sign of $K$ is exactly $R$. On this finite spectrum the sign function agrees with an interpolating polynomial. Invariance under $R$ would make the right count a function of the left, impossible under full support.

This gives an observable test. Estimate the conditional transition table between neighbours and the table across two intervals. Square the first table and compare. In the scheduled redraw chain the tables agree after squaring. In this symmetric continuous equilibrium model they necessarily differ for some count statistic. The discrepancy may be extremely small. The [calculation](../../collection/Locality/thermal.py) diagonalizes a three-spin-per-side example with unit refresh rates and checks the positive factorization. At $A=1.05$ and $\tau=1$ the largest eigenvalue of the discrepancy in equilibrium coordinates is about 0.08614.

The distinction concerns the stated alternating readout and reversible continuous evolution. A programmed clock, driven dynamics, altered measurement or loss of mirror symmetry changes the hypotheses. Exact equilibrium correlations can be realized with local interactions. The sequence of those correlations requires separate physical work to justify.

