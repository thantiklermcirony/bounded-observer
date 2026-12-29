# An unpinned spin system that pays for the source locally

**Daniel John Murray · Bounded Observer · R382 · mathematical draft for review**

[Finite-sector checks](spin.py) · [Recorded output](spin.txt)

Can a small local drive produce a long-range inverse-Laplacian response in a closed finite quantum system, with the compensating change arising from a conserved quantity? In this model it can. One qubit per vertex suffices. No site needs to know the mean of the source.

The significant issue is the order of limits. A perturbation estimate growing with time can become useless by the time a long wave responds. Here **one fixed nonzero drive works at every even side length in three dimensions**, with explicit error bounds through an entire period of the longest axial mode. Its time average over the first half-period approximates the inverse-Laplacian reading. The instantaneous signal then falls again. A permanent record of the average would need an observer.

The proof uses an exchange Hamiltonian, a specific correlated initial state and a local source attached to a chosen spin density. It does not explain why these would describe the actual universe, or why this density would couple to all energy. Its oscillation frequency scales as squared wave number. This system does not give a relativistic wave law.

## 1. Setup and statement

Let $B$ be the positive weighted Laplacian of a finite connected undirected graph on an even number $N$ of sites. All node volumes are one. On one spin-$`1/2`$ per site, let $Z_i$ have eigenvalues $+1,-1$, let $P_{ij}$ swap sites, and set $K_{ij}=1-P_{ij}$. In units with $\hbar=1$ take

```math
 H_0=\sum_{i<j}q_{ij}K_{ij},\qquad H=H_0-gZ_o .
```

Each edge is counted once. The real coupling $g$ is constant during the experiment. For a local physical source, attach one further qubit at $o$ and replace $Z_o$ in the coupling by $Z_{\rm source}Z_o$. Preparing the source in a $+1$ or $-1$ eigenstate selects the sign without further external input. No conditioning on the final state of that qubit is required.

Use the sector $Q=\sum_i Z_i=0$, invariant under both Hamiltonians. The initial state $\Omega$ is the equal-amplitude Dicke state on all strings with exactly $N/2$ spins of each sign. It is the unique zero-energy state of $H_0$ in this sector, since the bond swaps generate all permutations. The local drive $Z_o$ there equals $\sum_i f_i Z_i$ with $f_i=\delta_{io}-1/N$. An added uniform drive has exactly zero effect. The density sum is conserved in each experimental realization. There is no pinning, external bath or repeated injection of spins. Preparing this correlated state and starting a clock are assumptions.

For any real eigenvector $Bw=\lambda w$, $\lambda>0$, $\max_i|w_i|\le1$, define

```math
 Z_w=\sum_i w_i Z_i,\quad
 G=\max_i (B^+)_{ii},\quad
 \alpha=\tfrac12\max_i\sum_j q_{ij}(w_i-w_j)^2,\quad c_N=N/(N-1).
```

Here $B^+$ is the inverse on the complement of constants and zero on constants. Write $\tau=\lambda t$ and $S(\tau)=\lambda\langle Z_w(t)\rangle/(2g)$. For $g\ne0$ the exact many-body expectation satisfies

```math
\begin{aligned}
 |S(\tau)-c_N w_o(1-\cos\tau)|&\le {\cal E}(\tau),\\
 {\cal E}(\tau)&=\tfrac{128}3 |g|G\sqrt{\alpha/\lambda}\,\tau^{3/2}
    +\tfrac{32}3|g|\sqrt{G/(\lambda N)}\,\tau^{3/2}\\
 &\quad+128g^2 G\tau\left(\sqrt{\tau/(\lambda N)}+\sqrt G\right)^2 .
\end{aligned}
```

The right side is useful when it is small. It is not a uniform estimate for arbitrarily late times.

### Example with no adjustment of coupling as the box grows

Take a unit-weight cubic torus of even side $L\ge4$, $N=L^3$, and $w_i=\cos(2\pi(i_x-o_x)/L)$. Then $\lambda=4\sin^2(\pi/L)$, $\lambda N\ge16L$, $w_o=1$ and $\alpha\le\lambda$. Also $G\le3/4+\pi^2/(48L)<1$. Indeed the centered reciprocal grid gives eigenvalues at least $16|m|^2/L^2$, and at most $24j^2+2$ labels have $\max |m_a|=j$. Sum their reciprocal bounds and divide by $L^3$. Thus for **$g=1/1024$** in bond units,

| Observation | Exact reference | Maximum absolute discrepancy in $S$ |
|---|---:|---:|
| At $\tau=\pi/2$ | $c_N$ | 0.085 |
| At $\tau=\pi$ | $2c_N$ | 0.240 |
| At $\tau=2\pi$ | 0 | 0.679 |
| Mean over $0\le\tau\le\pi$ | $c_N$ | 0.120 |

The mean bound follows because every power of $\tau$ in the error is at least one. Dividing the mean by $c_N$ therefore estimates a unit normalized gain to within 12% at every size. The observation window $\pi/\lambda$ grows as $L^2$. One can estimate the mean by choosing one uniform time independently on each preparation. The ordinate is the unnormalized spatial contrast multiplied by $\lambda/(2g)$. A single-site expectation need not stay large.

The two predictions $S(\pi)>1.75$ and $|S(2\pi)|<0.70$ are disjoint at a fixed finite drive. This distinguishes the example from the monotone relaxations of R381 for the same positive mode. It does not test all plausible alternatives.

## 2. Linear kernel and compensation

For a general small drive $-g\sum_j h_j(s)Z_j$, exact differentiation at zero gives

```math
 \left.\frac{1}{2}\frac{d}{dg}\langle Z_i(t)\rangle\right|_{g=0}
 = c_N\int_0^t [\sin(B(t-s))h(s)]_i\,ds .
```

In fact $Z_i\Omega$ have Gram matrix $c_N(I-\mathbf1\mathbf1^\top/N)$ by permutation symmetry and $Q\Omega=0$. The identity $H_0 Z_i\Omega=\sum_j q_{ij}(Z_i-Z_j)\Omega$ follows directly from a swap acting on the Dicke vector. The propagator on these columns thus acts by $e^{-itB}$. Insert it in the first differentiated time integral and take twice the real part. For constant $h$ the result is $c_N B^+(1-\cos(Bt))h$. Its infinite-time mean at first order has Laplacian $c_N(h-\bar h\mathbf1)$. Only the derivative is taken to infinite time here. The finite-amplitude theorem above uses finite windows and a single fixed source.

The same one-site statistics do not ensure the effect. The maximally mixed state **in the very same zero-charge sector** has the same individual marginals as $\Omega$. It commutes with the full driven Hamiltonian and has zero response at all times. The energy and correlations of preparation matter.

## 3. Uniform estimates on the driven state

Expectations below are in the state $\psi=e^{-itH}\Omega$. Put $e_{ij}=\langle K_{ij}\rangle$ for all pairs, even those not joined by a bond, and $E=\langle H_0\rangle$. Introduce the following analysis operators, which require no all-to-all physical couplings,

```math
 D=N^{-1}\sum_{i<j}K_{ij},\quad D_i=N^{-1}\sum_{j\ne i}K_{ij},\qquad d=\langle D\rangle,\quad d_i=\langle D_i\rangle .
```

For any site-covariant operator family $A_i$ satisfying $P_{ij}A_iP_{ij}=A_j$ and $`\|A_i\|\le a`$, the difference of the two means has magnitude at most $2a\sqrt{2e_{ij}}$. Subtract expectations in $\psi$ and $P_{ij}\psi$ and use $K_{ij}^2=2K_{ij}$. For any site vector $v$,

```math
 |v_o-\bar v|\le \sqrt{G\sum_{i<j}q_{ij}|v_i-v_j|^2}
```

by Cauchy applied with $B^{+1/2}$ and $B^{1/2}$. The same holds at any site.

Conservation of energy gives $E=g\langle Z_o\rangle$ since the initial energy is zero. Applying the previous estimates to $Z_i$ of mean sum zero gives $E\le |g|\sqrt{8GE}$, hence $E\le8g^2G$ for every time. The operator $D$ commutes with every swap. The family $[Z_i,D]$ is site covariant, has norm at most two by the explicit pair sum and adds to zero. Consequently $|\dot d|\le4|g|\sqrt{2GE}\le16g^2G$. Since $D\Omega=0$, $d\le16g^2Gt$.

For $`r_i=\sqrt{d_i}=\|D_i^{1/2}\psi\|`$, covariance and $`\|D_i\|\le2`$ give $|r_i-r_j|\le2\sqrt{e_{ij}}$. Its mean is at most $\sqrt{2d/N}$. Applying the graph bound again yields

$$
 d_i\le(\sqrt{2d/N}+2\sqrt{GE})^2
     \le32g^2G(\sqrt{t/N}+\sqrt G)^2.
$$

These estimates never divide by the spectral gap of the many-body Hamiltonian.

## 4. A closing equation with a controlled remainder

On the sector $Q=0$ define

$$
 \beta_i=\tfrac12(Z_i+[Z_i,D])
 =\frac{1}{2N}\sum_{j\ne i}(Z_i-Z_j)K_{ij},\qquad
 \beta_w=\sum_i w_i\beta_i .
$$

Then $\beta_i+\beta_i^\dagger=Z_i$, $\beta_i\Omega=0$ and $`\|\beta_i\psi\|\le\sqrt{2d_i}`$ by Cauchy. Covariance gives the exact decomposition

```math
 [\beta_w,H_0]=\lambda\beta_w+
   \sum_{i<j}q_{ij}(w_i-w_j)R_{ij},\qquad
 R_{ij}=-(\beta_i-\beta_j)(1+P_{ij}).
```

The image of $R_{ij}$ is antisymmetric under the swap. Since $(\beta_i-\beta_j)(1+P_{ij})=(1-P_{ij})(\beta_i-\beta_j)$, projection of the bra onto that antisymmetric space gives

$$
 |\langle R_{ij}\rangle|\le 2\sqrt{e_{ij}}(\sqrt{d_i}+\sqrt{d_j}).
$$

By Cauchy and $\sum_i d_i=2d$, the modulus of the weighted remainder is at most $4\sqrt{2E\alpha d}\le64g^2 G\sqrt{\alpha t}$.

For the drive, use $(1-Z_iZ_j)K_{ij}=2K_{ij}$ and $\sum_i w_i=0$ to obtain

$$
 [\beta_w,Z_o]= w_o I+\frac{Z_o Z_w}{N}-
       \frac2N\sum_{j\ne o}(w_o-w_j)K_{oj}.
$$

The last term in expectation is at most $4d_o$ in magnitude. For $i\ne o$ put $v_i=\langle Z_o Z_i\rangle$. Their mean over those $N-1$ sites is $-1/(N-1)$. For $i,j\ne o$ the covariance estimate gives $|v_i-v_j|\le2\sqrt{2e_{ij}}$. By the pairwise formula for variance,

$$
 \left|\sum_{i\ne o} w_i(v_i-\bar v)\right|^2
 \le (N-1)\sum_{i\ne o}|v_i-\bar v|^2
 \le 8Nd .
$$

Thus $|\langle[\beta_w,Z_o]\rangle-c_N w_o|\le4\sqrt{d/N}+4d_o$, rounding $\sqrt8$ up to four.

Write the exchange and drive errors bounded above as $R$ and $T$, respectively. Then $b(t)=\langle\beta_w\rangle$ obeys $i\dot b=\lambda b-g c_N w_o+R-gT$. Integrate with the unit-modulus propagator from $b(0)=0$. The main real part is $g c_N w_o(1-\cos\lambda t)/\lambda$. The integrated exchange error is at most $`(128/3)g^2G\sqrt\alpha\,t^{3/2}`$. In the drive error integrate the square root of $d$ and use the terminal bound on $d_o$ throughout. Multiplying by $\lambda/|g|$ yields the asserted estimate, since $\Re b=\langle Z_w\rangle/2$.

## 5. Readout costs and failure conditions

Measure each $Z_i$ once at the chosen time and use the signed sum $Z_w$. These observables commute. There are no discarded outcomes. This measurement can disturb the future, so the two-time comparison uses separate preparations. A reader needs a common time unit, spatial labels, storage and a way of collecting the records. Times here specify when to sample, not how quickly a remote observer can gather them.

For a variance bound, pair the terms in $\beta_w$ to get $`\|\beta_w\psi\|\le\sqrt{2d\sum_i w_i^2}`$ by Cauchy. Also $[\beta_w,\beta_w^\dagger]=[\beta_w,Z_w]$ is the sum over $`i<j`$ of $(w_i-w_j)^2(1-Z_i Z_j)P_{ij}/N$, with norm at most $2\sum_i w_i^2$. Hence $\langle Z_w^2\rangle\le 8(d+1)\sum_i w_i^2$. For the axial cosine the dimensionless estimator has variance at most

$$
 V(\tau)=\lambda^2 N/g^2+16\lambda N G\tau.
$$

For independent preparations the probability of absolute sample-mean error at least $\delta$ is at most $V(\tau)/(n\delta^2)$ after $n$ runs. This sufficient count can be very large. With $L=64$, the bound at the first predicted peak time is about 25.5 million for the variance alone. A local-only alternative draws one uniform site and multiplies its weighted sign by $N$ before rescaling. Its variance bound is $(\lambda N/(2g))^2$. The signal in expectation is a much weaker requirement than an inexpensive experiment.

## 6. Relation to earlier work and checks

The spin exchange and exclusion-process representation have substantial precedents. See [Mendonça on the spin representation](https://arxiv.org/abs/1207.4106) and [Caputo, Liggett and Richthammer on graph interchange](https://arxiv.org/abs/0906.1238). These references give background. The retarded finite-drive estimates here are derived above. No claim of priority is made.

The programme's R355 field calculation already obtained a one-spin-per-site linear kernel with a different Hamiltonian and gave late-time estimates under a separation assumption. Here the driven observable itself is conserved in total, the state is a fixed-charge many-body ground state, and the error control holds at nonzero size-independent drive through times of order the inverse soft eigenvalue without pinning. R381 asks how an observer could distinguish mechanisms with identical stationary readings. The present oscillation gives one such distinction.

Run the accompanying Python program with NumPy. It constructs the full zero-charge sectors on a small cube, ring and irregular graph. It tests the operator identities, linear kernel, conservation, bounds and readout against direct many-body evolution for 72 combinations of graph, drive and time. Larger rows through side 128 evaluate the analytic error bounds from the graph spectrum only. The general proof, choice of preparation and physical interpretation remain subject to independent review. There are no laboratory measurements.
