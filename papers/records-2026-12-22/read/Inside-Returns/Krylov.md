[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Returns/Krylov.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# One fixed random update can expose the full scheduled space

[Scheduled theorem](../Inside-Branches/Rank.md) · [Equilibrium pulses](Modes.md) · [Collision device](Device.md) · [Exact calculation](../../collection/Inside-Returns/krylov.py) · [Certificates](../../collection/Inside-Returns/krylov.txt)

**Eight signs, one readout, no choice of schedule.** At each tick redraw a uniformly random site. On an eight-site path the endpoint has eight independent future-mean functions. Arrange the same number of sites as three arms of lengths 1, 2 and 4 meeting at a junction. The number rises to **128 at every choice of readout site**. Here even the averaged dynamics expose everything the earlier calculation reached by choosing sites deliberately. A symmetric star shows why this conclusion needs a graph-specific proof.

## 1. The experiment and the ranks

Take the zero-field ferromagnetic Ising model with $v=\tanh J=4/5$, realized by comparison sizes 2 and 4. Let $\pi$ be its equilibrium law and let $P_i$ replace the sign at $i$ by a sample from its conditional law, acting backwards on functions. Use only

```math
P=\frac1n\sum_i P_i,\qquad f=\sigma_r,\qquad
\mathcal K=\mathrm{span}\{f,Pf,P^2 f,\ldots\}.
```

The independent site choices are unobserved. Given starting law $\nu$, the mean at time $t$ is $\nu(P^t f)$. We ask how many independent linear functions of the starting distribution occur as the time varies.

| Graph and readout | All schedules | Fixed uniform rule $D=\dim\mathcal K$ | Last Hankel lag | Determinant modulo 1,000,003 |
|---|---:|---:|---:|---:|
| Eight-site path, endpoint | 8 | 8 | 14 | 628699 |
| Symmetric three-arm star, centre | 8 | 4 | 6 | 24025 |
| Eight-site tree with arms 1, 2, 4 | 128 | 128 | 254 | 349303 |
| Nine-site tree with arms 1, 2, 5 plus edge 1–4 | 255 | 255 | 508 | 564295 |
| Ten-site tree with arms 1, 2, 6 | 512 | 512 | 1022 | 112491 |

Arm lengths count edges. Label the junction 0 and number the remaining vertices consecutively along each arm, outwards, in the order displayed. The extra edge joins the tip of the first arm to the first site of the third. The last three table determinants use the junction. The [transcript](../../collection/Inside-Returns/krylov.txt) also checks **every** readout on the eight-site branching tree and nine-site graph, with the same full ranks.

Every averaged power expands into scheduled words. The earlier [scheduled space](../Inside-Branches/Rank.md) thus supplies an upper bound. On a path the conditional mean is linear in neighbouring signs, giving dimension at most $n$. More generally global sign reversal preserves oddness. Every nonempty scheduled word has an outermost conditional expectation and omits at least that one site. For $n>1$ the initial single sign also omits a site. Thus only products of odd numbers of signs on **proper** subsets can occur, giving at most $2^{n-1}-(n\bmod 2)$ directions. On the symmetric star, averaging also preserves permutations of the three leaves. The odd products have just four orbits, represented by the centre, a leaf, all leaves and the centre with two leaves. This gives the sharper upper bound four for that root.

## 2. One autocorrelation sequence certifies the lower bound

In $L^2(\pi)$ each $P_i$ is an orthogonal projection, so $P$ is self-adjoint with spectrum in $[0,1]$. Form the stationary autocorrelations and their Hankel matrix

```math
h_t=E_\pi[\sigma_r(0)\sigma_r(t)]=\langle f,P^t f\rangle_\pi,\qquad
H_{ij}=h_{i+j}=\langle P^i f,P^j f\rangle_\pi,\quad 0\le i,j<D .
```

A nonzero determinant proves that the first $D$ functions are independent. It requires lags through $2D-2$. There is no fit of decay constants.

Here $e^{2J}=9$. The equilibrium weights are proportional to $`9^{\#\text{aligned edges}}`$. In configuration $x$, the probability of choosing $i$ **and** flipping it is $1/[n(1+9^{s_i})]$ with $s_i=x_i\sum_{j\sim i}x_j$. The script enumerates configurations, normalizes the equilibrium weights, verifies detailed balance and iterates this exact rule over the prime field. All denominators used are invertible there. Elimination with modular pivots gives the displayed nonzero residues. A rational determinant equal to zero could not have such a residue. The real upper and lower bounds consequently agree. A zero residue alone would have been inconclusive.

For each full example, any scheduled root prediction is a linear combination of the first $D$ uniform-time predictions, as functions of the starting configuration. Thus an exact linear summary of arbitrary initial laws for **all future times** has to retain $D$ directions. The same local dimension bound holds for continuous summaries by the open family of perturbed laws in [Rank, section 5](../Inside-Branches/Rank.md). One realized configuration still fits in $n$ bits. A single time, a restricted family of preparations or a single noisy trajectory is a different task.

## 3. Cost of coherent compression

The [six-bit collision](../Inside-Branches/Supply.md) uses $Q=(1-C)I+CP$ with $C=2993/5000$. Any common nonzero activation in this formula leaves the span unchanged, since $P$ and $Q$ are affine functions of one another. For the [signed return experiment](Device.md) let $b_t=\langle f,T_t(Q)f\rangle_\pi$, where $T_t(\cos\theta)=\cos(t\theta)$. These are the root pulse amplitudes in symmetric coordinates. Their appropriate Gram matrix is

$$
M_{ij}=\frac{b_{i+j}+b_{|i-j|}}2,\qquad
\det M=2^{(D-1)(D-2)} C^{D(D-1)}\det H .
$$

The product identity for cosines gives the first formula. The change from powers of $P$ to $T_j(Q)$ is triangular with diagonal $1$ at zero and $2^{j-1} C^j$ for $j\ge1$. Squaring its determinant gives the second formula. The script independently generates these amplitudes by recurrence. Thus any Hermitian contraction reproducing this one pulse through lag $2D-2$ needs dimension at least $D$. Restricting to the cyclic space attains it for every lag.

**A unitary return requires twice as many directions.** There are exactly $D$ distinct eigenvalues seen by $f$, since the spectral projections of $f$ span its cyclic space by polynomial interpolation. None is one. The random heat bath can reach every configuration and $f$ is orthogonal to constants. The corresponding $Q$ eigenvalues therefore lie in $[0,1)$. Each produces two distinct phases $e^{\pm i\theta}$ of equal positive weight. The Gram matrix $`(b_{|i-j|})_{0\le i,j<2D}`$ factors through the Vandermonde matrix of those $2D$ distinct phases and is nonsingular. A unitary whose same-state return equals these signed amplitudes through lag $2D-1$ needs at least $2D$ dimensions. The diagonal phase realization attains this. The script also checks this larger determinant modulo the prime through the nine-site example. These dimensions describe the accessible linear space, excluding the additional circuitry of a physical implementation.

## 4. Why this is an exact result and a difficult measurement

Even ideal real autocorrelation matrices can be very poorly conditioned. For $j=D-1\ge1$, the polynomial $2^{1-2j}T_j(2x-1)$ is monic and bounded by $2^{1-2j}$ on $[0,1]$. Its coefficient vector has norm at least one. Applying the Rayleigh quotient to $H$ therefore gives $\lambda_{\min}(H)\le 2^{2-4j}$, whereas $H_{00}=1$. At $D=128$ the condition number is at least $2^{506}$. The certificates use exact model arithmetic. They do not establish that an experiment can resolve every mode or that noisy predictions require this many coordinates.

Run `python krylov.py` with NumPy. The verifier uses signed 64-bit integers with reduction between products. Even the longest unreduced weighted inner product is bounded by $1024p^2<2^{63}$ at the stated prime $p$. The examples settle the possibility of saturation under one uniform rule. They give no claim that every branching graph saturates it.
