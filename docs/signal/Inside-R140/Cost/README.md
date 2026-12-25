[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R140/Cost/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# When can a finite source imitate the critical wave?

[Source and observables](../Pair/README.md) · [Algebra verified in Lean](../../../../papers/signal-2026-12-25/Inside-R140/Cost/PairCost.lean) · [Dependency log](../../../../papers/signal-2026-12-25/Inside-R140/Cost/PairCost-log.txt) · [Spatial kernel](../Transport/README.md)

This is a convergence theorem for a family of regulated models. The order of limits matters. The source must grow with the observation. A fixed multiple of the expected output is insufficient to match its full probability law with vanishing error.

## 1. Remove the invisible pump tag

Suppress path indices and write $B^\dagger=B_s^\dagger$. Let $G_0$ denote the free part. Identify each daughter state with $k$ quanta of $r$ with its copy carrying pump label $N-k$. This is an isometry for $0\le k\le N$ at either seed charge of Pair. In daughter coordinates the exact skew generator is

```math
G_N=G_0+B^\dagger f_N(K)-f_N(K) B,\qquad
f_N(k)=\sqrt{(1-k/N)_+}.
```

Extend by free evolution above the cutoff. The generator $G_\infty$ has the same form with $f=1$. For fixed spatial basis it generates the usual finite-mode squeezing unitary. Equivalently integrate the finite linear Heisenberg equations and lift their canonical transformation. Below, all needed vacuum and single-seed vectors have finite moments of every order on compact times. One can differentiate first on finite particle cutoffs and remove the cutoffs in the integrated identity using these moments.

Restoring the tags then discarding the source dephases different total $K$. Statistics of any event commuting with $K$ are unchanged. A count-coherent daughter state with accessible absolute phase cannot be inferred from the identification.

## 2. A quantitative bound for vacuum

Let $`\gamma=\sqrt2\|V\|_{\rm HS}`$ be the norm of the pair tensor including both paths. On sector $(k,k)$ the norm of $B^\dagger$ is at most $\gamma(k+1)$. Indeed append its two-particle tensor, project symmetrically in each species and multiply by $\sqrt{k+1}$ for each creation. The adjoint bound on $B$ is $\gamma k$. The inequality $0\le1-f_N(k)\le k/N$ holds also above cutoff. Each raising image is orthogonal to other raising images from distinct sectors, and likewise for lowering. The triangle inequality for the two directions and Duhamel's formula give

```math
e(T)=\|\psi_N(T)-\psi_\infty(T)\|
\le\frac{2\gamma}{N}\int_0^T
\sqrt{\mathbb E_{\infty,t}[K^2(K+1)^2]}\,dt .
```

In the ideal vacuum model $K$ is a sum of independent geometric counts with total mean $`m(t)=2\|\beta_t\|_{\rm HS}^2`$, where $\beta_t$ is **one** path's off-diagonal block. See [Transport §5](../Transport/README.md). Its factorial moment of order $j$ is at most $j!m^j$, by expanding the generating function $\prod_i(1-\lambda_i z)^{-1}$ at zero for $\mathbb E(1+z)^K$. Bound the polynomial under the expectation by $(K+1)(K+2)(K+3)(K+4)$ and expand in falling factorials. This yields

```math
\boxed{\displaystyle e(T)\le \frac{2\sqrt{24}\,\gamma}{N}
\int_0^T (1+m(t))^2\,dt.}
```

Total variation of any one count measurement is at most $e(T)$ by the pure-state trace distance bound. Dephasing cannot increase it. For the mean, expand $K$ in the ideal vector plus the difference vector, split the latter at $N$ and use the ideal tail above $N$. This gives

$$
|\mathbb E_N K-m|\le
2e\sqrt{2m^2+m}+Ne^2+(2m^2+m)/N.
$$

With a single $a$ seed the creation norm is at most $\gamma(k+2)$. The same estimate with $K+2$ in the integrand gives $O_T(1/N)$ norm convergence at fixed cutoff. The needed moments are finite because the evolved number polynomials are finite polynomials in initial modes with coefficients continuous in time. For the spectator amplitude of Pair the error from $r_f(\psi_{0,N}-\psi_{0,\infty})$ tends to zero by the same split, bounded in squared norm by $Ne^2+(2m^2+m)/N$. Also $f_N(K)\to I$ strongly. Hence $\beta_N$ converges to the ideal matrix element $\langle1_g|U_\infty^\dagger r_f U_\infty|0\rangle$, the conjugating coefficient, with conjugations fixed by the mode convention. This proves operational recovery at fixed duration and basis.

## 3. Take the wave limit in a specified order

At fixed $T$, first take $N$ large with the basis fixed. In a periodic box of length greater than $4T/3$, truncate both free Fourier bases by the same projection $P$. Use projected multiplication, so its norm stays bounded by $`\|v\|_\infty`$, $`v(X)=\mathrm{sech}\,X/(2\sqrt3)`$. Write $U_r,U_a$ for free translations. The first off-diagonal term

```math
B_1(t)=\int_0^t U_r(t-s)v U_a(s)\,ds
```

has squared Hilbert–Schmidt norm $`3t\|v\|_2^2/4`$ by changing the insertion time to the incoming position. Relative speed is $4/3$, with no repeated wrap. The projected term is $PB_1P$. For later terms use the exact Volterra equation

```math
\beta_t=B_1(t)+\int_{0\le z\le s\le t}
 U_r(t-s)v U_a(s-z)v^\dagger\beta_z\,dz\,ds .
```

The projected equation has the same form. Strong convergence of uniformly bounded projected factors on a Hilbert–Schmidt input gives convergence in that norm by finite-rank approximation. Iterate, dominated by $`\sup_{t\le T}\|B_1(t)\|_{\rm HS}\|v\|_\infty^{2j}T^{2j}/(2j)!`$. Convergence is uniform on compact times by continuity of translations on fixed vectors and of $B_1$ in Hilbert–Schmidt norm. To enlarge the box, first truncate $v$ to compact support. Once the edges are farther than $2T$ from that support no path involving it can wrap into a different image in the line comparison. The omitted tails cost arbitrarily little, by the first bound in $L^2$ and the same iteration with the remaining factors bounded in supremum norm. This gives the line kernel; the vacuum count law follows by convergence of the summable modal means.

The norm $\gamma$ diverges if the projection is simply removed. This proof supplies no cutoff-independent finite-$`N`$ Hamiltonian on the line.

## 4. The square-root timescale is a real obstruction

Let $T$ grow after the ideal line limit. [Transport](../Transport/README.md) gives $m(T)\sim T^2/(4\pi^2)$. One geometric mode on one path already has mean $\lambda_0\sim T^2/\pi^4$. The exact finite source cannot emit more than $N$ pairs. Thus for $N/T^2\to b<\infty$, total variation distance between **the two count laws** satisfies

$$
\liminf d_{\rm TV}\ \ge\
\lim\left(\frac{\lambda_0}{1+\lambda_0}\right)^{N+1}
=\exp(-\pi^4 b)>0 .
$$

Indeed either of the two independent leading modes can overflow, and the sum of both has an even stronger tail. Summing the geometric convolution gives the lower bound $(1+\pi^4 b)e^{-\pi^4 b}$. At $N$ asymptotic to the total ideal mean this last number is about **29.4%**. The ideal source has too much probability above the entire budget, even when the mean looks affordable. For $N/T^2\to0$ the distance tends to one. This tests the whole count distribution. It says less about matching a single sign or a weak derivative.

Conversely select box and cutoff at each $T$ so the desired count errors relative to the ideal line are arbitrarily small and the regulated ideal mean is bounded by $C(1+t)^2$ up to $T$. This is possible by the preceding fixed-time argument and Transport. Then $N/(\gamma T^7)\to\infty$ suffices for $e=o(T^{-2})$, enough for the [total tie constant](../Window/README.md). For mean control the displayed bound also needs control of $Ne^2$, e.g. choose $N$ still larger than $\gamma^2(1+T)^{10}$ by a diverging factor. These are loose sufficient conditions. The actual finite-source transition between these scales is unresolved.

If one identifies a single source with all of the R139 classical energy $16\alpha$ and carrier $\Omega=\sqrt{8-\alpha^2}$, then $N$ would be of order $16\alpha/(\hbar\Omega)$. The growing-reservoir construction cannot hold as $\alpha\to0$ with fixed positive $\hbar$. The relative path design is an added physical assumption. We have no uniform quantum approximation from the nonlinear three-field theory to this apparatus.

**Proof status.** Lean checks the charge identity, sign inference and scalar inequalities used above. The operator, probability and limiting arguments are written proofs. The scripts provide separate checks.
