# How many arrangements must a good quantum record use?

**R600 · A lower bound on the size of each logical level's support**

[Channel and matching inverse-volume rate](Discrete.md) · [Reference test](../Draft-R598/Rate.md)

The three-dimensional code uses a huge superposition of integer arrangements. Could one replace it by a handful of carefully chosen words? For noise acting on all nonconstant modes, keeping a small list for just **one** of the logical alternatives can make the desired rate impossible.

## 1. Statement

Consider $N$ integer-valued sites with the Gaussian multiplier of [Discrete](Discrete.md), with covariance $K\ge\nu P$, $\nu>0$, where $P$ subtracts the spatial mean. No geometry, stationarity or upper spectral bound is needed. Exact uniform phase calibration requires that each basis input $n$ occupy words with total $n$. Arbitrary amplitudes, ancillary states and any recovery with no access to the environment are permitted. The result allows additional independent dephasing and diagonal phases.

Take fixed distinct levels $n,m$ with positive populations $p_n,p_m$. Suppose a list of at most $S$ different words carries probability at least $1-\epsilon$ for input $n$. For $R>0$ set
$$
 D=\max(1,SR),\qquad \eta=\epsilon+S e^{-\nu R/4},\qquad q=1-e^{-\nu/(8D)}.
$$
For $N\ge2|n-m|$ and $D\le N/2$ the reference loss satisfies

```math
 \boxed{\quad 1-F_e\ \ge\ p_np_m\,(\sqrt q-\sqrt\eta)_+^2 .\quad}
```

Here $R$ is a **squared** radius. An inverse-volume guarantee $1-F_e=O(1/N)$ at fixed populations therefore requires $\Omega(N/\log N)$ distinct words for **each** occupied level if at least two levels are occupied. The conclusion holds for a list missing only $O(1/N)$ mass as well.

## 2. Two views of the same environment

Factor out $\nu P$ and split it into two equal independent factors. For word $w$ use in each factor the positive square root of a normal density centered at $Pw$ with covariance $I/(2\nu)$. Each overlap is

```math
 \exp[-\nu\|P(w-w')\|^2/4] .
```

The product supplies precisely the required part of the kernel. Any positive remainder has a separate Gaussian representation. The following measurement is a proof about inaccessible information. The decoder never performs it.

Measure the first bank in position and find the nearest center among the listed words. Call the chosen word $v$. Retain all listed words whose centers are within squared distance $R$ of $Pv$. Given a listed true word $w$, the chance that a particular competitor at distance $d$ is at least as close as $w$ to the reading is at most $e^{-\nu d^2/4}$ by the Gaussian tail along the displacement. A union bound shows the true word is retained except with probability at most $S e^{-\nu R/4}$.

Let $T$ be the union of sites on which at least one retained word differs from $v$. Equal totals make the centered and original differences equal. Each differing site contributes at least one to the squared distance by integrality. Hence $|T|\le SR$. All the retained centers lie in

```math
 Pv+E,\qquad E=\{t:t_x=0\ \text{off}\ T,\ \sum_x t_x=0\}.
```

This holds even when $T$ is empty.

Conditional on the first reading, resolve the second bank into $E$ and $E^\perp$. Its wavefunction stays a product in these coordinates by isotropy. On $E^\perp$ test the rank-one projector onto the Gaussian centered at the corresponding component of $Pv$. Accept membership on this outcome. Every retained word passes with certainty, so the overall rejection probability for input $n$ is at most $\eta$. This is an ideal coherent projection. Reading noisy positions alone requires a separate bound.

## 3. A different total cannot fit

Consider any word $w'$ of total $m$ and any first-bank reading. Write $u=w'-v$ and $\Delta=m-n$. The squared distance from $Pw'$ to the displayed affine space is at least $1/(4D)$.

* If some $u_x\ne0$ outside $T$, then $`|(Pu)_x|\ge1-|\Delta|/N\ge1/2`$. The subspace cannot change that coordinate.
* Otherwise $T$ is nonempty and the components of $Pu$ on $T$ sum to $\Delta(1-|T|/N)$ of magnitude at least $1/2$. Allowed perturbations on $T$ sum to zero. Cauchy–Schwarz gives squared residual at least $1/(4|T|)$.

Squaring the second-bank overlap now bounds acceptance by $e^{-\nu/(8D)}$. Thus the rejection probability for $m$ is at least $q$, regardless of its number of arrangements or their weights. Both bounds hold for encoded superpositions, since tracing the orthogonal physical words leaves an environment mixture for each logical basis input.

The binary outcome affinity is at most $`1-\tfrac12(\sqrt q-\sqrt\eta)_+^2`$ by the squared distance of the two square-root probability vectors, keeping only the rejection coordinate. Projected residual vectors after any recovery have inner product in modulus bounded by this affinity. Insert the two environment effects into the overlap, then use Cauchy–Schwarz and contraction of the logical output projection. In the reference score retain this deficit for both ordered pairs $(n,m),(m,n)$ and bound all other overlaps by one. This proves the displayed inequality.

## 4. The support consequence

Take $R=(16/\nu)\log N$. For $S\le N$ the probability term $S e^{-\nu R/4}$ is at most $N^{-3}$. If $D>N/2$ the support conclusion already holds. Otherwise the finite bound implies
$$
 \sqrt{q}\le\sqrt{\eta}+\sqrt{(1-F_e)/(p_n p_m)} .
$$
For $1-F_e=O(1/N)$ and $\epsilon=O(1/N)$ this gives $q=O(1/N)$. But $q\ge\nu/(8D+\nu)$, so $D=\Omega(N)$. Larger lists need no argument.

A fixed finite list with vanishing omitted mass has a positive limiting loss floor by taking a sufficiently large **constant** $R$, since the Gaussian tail is exponential in $R$ and $q$ decreases only inversely. This explains why a small code optimal for a few optical readings in [Mix](../Draft-R599/Mix.md) need not protect against a spatial bank of modes. The argument leaves open whether exponential support is necessary, how many control gates are needed and whether nearly linear support is achievable.

This is a paper proof. The spectral lower envelope and exact integer calibration are essential hypotheses of the argument.
