# From a velocity record to a missing spectral line

**Daniel John Murray · The Bounded Observer · R199 · Massless spectral windows**

[Guide](README.md) · [Recoil estimates](Recoil.md) · [Finite calculations](window.py) · [Results](window.txt) · [Formal reductions](Window.lean)

A perfectly sharp line can disappear while the field still distinguishes two motions. We can establish both statements for the same energy window. This also shows why the logarithmic inverse response in R198 needs to be reconsidered once the full photon space is allowed.

**Model and scope.** Take precisely the spinless Pauli–Fierz fiber of [Recoil, section 1](Recoil.md) with zero photon mass from the outset, constant $g\ne0$ below a fixed cutoff and bare particle mass one. Write $E=E_0(P)$, $K=H_0(P)-E$, $V=P-P_f+eA$. Fix almost any $P$ inside the unit ball, with $v=\nabla E_0(P)$ and $0<|v|<1$. Define the spectral projection $Q_\eta=\mathbf1_{[0,\eta]}(K)$. This is a nonzero subspace for every $\eta>0$, by the definition of the spectral infimum.

For a shell $`S=\{\rho\le |k|\le R\}`$ inside the cutoff let $h_v$ be the coherent amplitude in [Recoil](Recoil.md). Define

```math
 B=8\pi |g|^2\left(\frac{\mathrm{atanh}|v|}{|v|}-1\right)>0,\qquad
 \|h_v\|_S^2=B\log(R/\rho).
```

Here are two estimates. Their proof follows. For each fixed $`0<a<1`$, at almost every such momentum and all sufficiently small $R$, $\eta/\rho$,

```math
 \sup_{\xi\in Q_\eta\mathcal H,\ \|\xi\|=1}
 \sum_\epsilon\int_S\|(a_\epsilon(k)-h_v(k,\epsilon))\xi\|^2\,d^3k
 \ \le C_P\left(R^a+\frac{\eta}{\rho}\right). \tag{1}
```

For the field vacuum $\Omega$ in this fiber,

$$
 F(\eta)=\langle\Omega,Q_\eta\Omega\rangle\le C_{P,\theta}\eta^\theta
 \qquad\text{for every }0<\theta<\min(B,1/2). \tag{2}
$$

If $`0<B<1/2`$ one can also take $\theta=B$. The constants need not be small or uniform in momentum. These are upper estimates. They do not give the exact edge exponent. Absence of charged ground states with nonzero energy derivative has substantial prior work, including [Hasler and Herbst](https://arxiv.org/abs/math-ph/0702096). See [Hasler and Siebert](https://arxiv.org/abs/2207.09559) for the spinless fiber estimates and coherent renormalization, and [Chen and Fröhlich](https://arxiv.org/abs/math-ph/0601009) for earlier coherent infrared results. The purpose of the estimates here is to connect the same record to a quantitative test of R198. No priority claim is made.

## 1 · Uniform control on a whole low-energy space

Let $W=V-v$ and define the nonnegative tangent error

$$
 t(y)=E+y\cdot v+|y|^2/2-E_0(P+y).
$$

Use the convexity argument of [Recoil, section 3](Recoil.md) with $m=0$. For any fixed $a<1$ it gives $t(y)\le C_P|y|^{1+a}$ at almost every $P$, uniformly in small directions. Indeed the six vertex sums at dyadic radius $s$ have momentum integrals $O(s^2)$. Dividing by $s^{1+a}$ leaves a summable sequence $O(s^{1-a})$. Convexity controls every direction inside each octahedron. A countable sequence of $a$ increasing to one suffices for (2).

Put $r=|k|$, $u=k/r$ and $D=H_0(P-k)+r-E$. From the same two-shift identity as in Recoil,

$$
 2D\ge K+B_r,\qquad B_r=2r(1-u\cdot v+r/2)-t(-2ru)\ge c_P r
$$

for small $r$, with $c_P>0$. For a bounded real vector $b$, let $d_r=\max(t(rb),t(-rb))$. Both $K+d_r\pm r b\cdot W$ are positive forms. Thus

$$
 |\langle\phi,r b\cdot W\xi\rangle|^2
 \le \langle\phi,(K+d_r)\phi\rangle\langle\xi,(K+d_r)\xi\rangle .
$$

For example, take the half difference of the two forms, apply Cauchy–Schwarz to each and then to the two summands. Since $d_r\le B_r$ for small $r$, insert $\phi=D^{-1}\zeta$, $`\|\zeta\|=1`$ and $\xi\in Q_\eta\mathcal H$ normalized. This gives

```math
 \|rD^{-1} b\cdot W\xi\|^2\le 4(\eta+d_r)/B_r .
```

## 2 · Absorbing the unknown lower-energy vector

Write $c=\epsilon\cdot v/(1-u\cdot v)$, $b=\epsilon+cu$, $h_v=-g r^{-3/2}c$ and $O(k)=a_\epsilon(k)-h_v$. The exact identity needed here is

$$
 O(k)\xi=D^{-1}O(k)K\xi-
 g r^{-1/2}D^{-1}(b\cdot W-cr/2)\xi. \tag{3}
$$

To check the signs, commute the annihilator through the Hamiltonian. One has $D a_\epsilon(k)\xi=a_\epsilon(k)K\xi-g r^{-1/2}\epsilon\cdot V\xi$ by transversality, and $D-K=r(1-u\cdot V)+r^2/2$. Subtract the displacement. The term containing $K\xi$ must be kept.

**Domain detail.** Work first weakly on a shell with $\rho>0$. On finite photon test sequences the adjoint identity follows by commuting a smeared creation operator through the kinetic square and field energy. Pair that identity with $\xi$ in the bounded spectral subspace, so that both $\xi$ and $K\xi$ are in the field energy form domain. The shell annihilation maps for these vectors lie in the direct-integral Hilbert space since the number there is at most $H_f/\rho$. The source lies there too by $V^2/2\le H_0(P)$. Use the common finite-photon core of the fibers as in [Hasler and Siebert, sections 4–5](https://arxiv.org/pdf/2207.09559#page=13). A countable graph-dense core and scalar shell test functions give the weak identity for almost every $k$ against the core. Closed self-adjointness and the positive lower bound on $D$ then give (3). This is the weak pull-through argument of [Hasler and Herbst, lemma 7](https://arxiv.org/pdf/math-ph/0702096#page=9) with the extra spectral remainder retained.

Let $L$ be the square root of the left side of (1). It is finite at each fixed shell by the field energy bound. The norm of the first term in (3), taken in state and shell variables, is at most $2\eta L/(c_P\rho)$ because $K\xi$ is still in **the same spectral subspace** and has norm at most $\eta$. For the second term the previous estimate gives squared norm at most

```math
 C_P\int_\rho^R(\eta/r+r^a+r^2)\,\frac{dr}{r}
 \le C'_P(\eta/\rho+R^a).
```

When $2\eta/(c_P\rho)\le1/2$, move the first bound to the left to obtain (1). This avoids assuming a normalizable massless ground state or a gap to the next excitation.

## 3 · Consequences for a bounded observer

For any unit vector in the subspace the shell differs from the coherent state by trace distance at most $L$ by the displacement argument of [Recoil, section 4](Recoil.md). The calculation therefore applies to the **unregulated** charge conditional on a narrow energy window. It covers mixtures supported in that window. It does not guarantee that any particular input prepares the window with appreciable probability.

A simple direction test distinguishes opposite nonzero velocities. Count photons in one hemisphere along $v$. Its mean under the two ideal records is respectively $a_+ T$ and $a_- T$, with $T=\log(R/\rho)$ and $a_+>a_->0$ by pointwise comparison of the angular factors. The best equal-prior decision from that count compares it to $(a_+-a_-)T/\log(a_+/a_-)$. A counter saturating at the ceiling suffices. The average error is bounded by

$$
 \tfrac12\exp[-(\sqrt{a_+}-\sqrt{a_-})^2 T/2]+(L_++L_-)/2.
$$

Indeed $\min(p_n,q_n)\le\sqrt{p_n q_n}$ for the two probabilities, and the sum of the square roots of the Poisson products is the displayed exponential. The final term bounds the change of the decision probabilities. This uses number measurements in the specified sector. The memory cost of the saturated counter grows as $O(\log(1+T))$ bits for fixed velocities.

With the power choices below, the shell energy tends to zero. The number expectation is at most $(\sqrt{B T}+L)^2$ by the triangle inequality, so the shell energy is bounded by $R(\sqrt{BT}+L)^2$. Distinguishability can increase as that energy decreases. The wavelengths and resolution time needed to access that sector grow, and preparation and readout costs have not been included. This gives no device for free or instantaneous measurement.

## 4 · Spectral weight and inverse response

Let $P_h$ project onto the coherent shell state tensored with the identity outside. Then $`\|(1-P_h)\xi\|\le L`$ while $`\|P_h\Omega\|=\exp[-BT/2]`$. Taking the supremum over the spectral subspace gives

$$
 \sqrt{F(\eta)}\le(\rho/R)^{B/2}+L .
$$

Choose model energy units once and put $z=B/[1+B(1+1/a)]$, $R=\eta^{z/a}$ and $\rho=\eta^{1-z}$. The inequality $`0<z/a<1-z<1`$ ensures $\eta\ll\rho\ll R$. All three terms $(\rho/R)^B$, $R^a$ and $\eta/\rho$ equal $\eta^z$. This already gives a positive power for every moving charge. A ground vector in the Fock representation would have vacuum probability tending to one on every shrinking shell, by finite-particle approximation. In contrast the bound on the norm of the shell vacuum projection applied to *any* unit vector in the window is at most $(\rho/R)^{B/2}+L$, by the same projection argument. This excludes that vector.

**A sharper estimate using disjoint bands.** Fix a sufficiently small $R_0$ and take $r_j=2^{-j}R_0$. Choose $N$ with $r_N$ between $C\eta$ and $2C\eta$ for a sufficiently large fixed $C$. On the individual bands $[r_{j+1},r_j]$, $`0\le j<N`$, (1) gives

$$
 L_j\le C_P 2^{-m_j/2},\qquad m_j=\min(aj,N-j).
$$

For a fixed unit vector in the energy window, let $q_A$ denote the norm after projecting to vacuum in all bands of a subset $A$. Split the original vector with the coherent projection in band $j\in A$ and its complement. The norm of the product of that coherent projection with the vacuum projection in the same band is $2^{-B/2}$. The other bands commute with both projections. Therefore

```math
 q_A\le 2^{-B/2} q_{A\setminus\{j\}}+L_j .
```

Only the original vector needs to belong to the window. Order the eliminations by decreasing $m_j$. If a band is removed at step $k$ starting at zero, then $k\ge N-(1+1/a)m_j-O(1)$ by counting indices with strictly larger $m_j$. Each error is multiplied by $2^{-kB/2}$. Since $m_j\le aN/(1+a)$, every term is bounded by a constant times $2^{-N\min(B,a/(1+a))/2}$. The last vacuum term is $2^{-NB/2}$. Summing at most $N+1$ terms and squaring proves (2) for $a$ sufficiently close to one, absorbing the logarithmic factor by strict inequality of the exponents.

If $`B<a/(1+a)`$, the individual errors are bounded by a constant times

$$
 2^{-NB/2}2^{-m_j[1-B(1+1/a)]/2}.
$$

Only a bounded number of indices, depending on $a$, lie in each unit interval of $m_j$ because each of the two linear pieces has nonzero slope. The remaining sum is geometric. This gives $F(\eta)\le C_P\eta^B$ for $B<1/2$ by choosing $a$ sufficiently close to one. A matching lower bound has not been obtained.

For the vacuum return $G(E+i\eta)=\langle\Omega,(i\eta-K)^{-1}\Omega\rangle$, split the spectrum at $\eta$, then into intervals $[2^j\eta,2^{j+1}\eta]$ up to fixed energy and a final tail. The modulus is bounded by $F(\eta)/\eta$ plus a geometric sum with ratio $2^{\theta-1}$ times $O(\eta^{\theta-1})$ and a bounded tail. Thus

```math
 |G(E+i\eta)|\le C\eta^{\theta-1},\qquad
 |1/G(E+i\eta)|\ge c\,\eta^{1-\theta}.
```

In the tuned R198 single-channel calculation the **whole magnitude** of the inverse at a moving edge was $O(\eta\log(1/\eta))$. It cannot obey that law here for this input, since $\eta^\theta\log(1/\eta)\to0$. This does **not** exclude a vanishing inverse with a slower rate. The estimate is one-sided. A different prepared input, particularly a field already dressed in the infrared, needs separate analysis. A magnitude estimate alone does not separate real and imaginary parts.

## 5 · Exactly soluble control with many modes

For comparison take independent oscillators of energy $x$ with a linear source whose squared coupling density is $`B x e^{-x/\Lambda}\,dx`$ for $B>0$. This is a prescribed source. The coefficient $B$ can be chosen to equal the preceding angular integral, but the model discards dynamical recoil. The independent boson method is standard, for example [the independent boson absorption calculation, equation 14](https://arxiv.org/pdf/cond-mat/0401444#page=7). Here are the conventions and derivation.

The oscillator displacement shifts the infimum below the bare constant by $B\Lambda$. After removing that phase the vacuum return in time is

$$
 A(t)=\exp\left[-B\int_0^\infty(1-e^{-ixt})e^{-x/\Lambda}\frac{dx}{x}\right]
 =(1+i\Lambda t)^{-B}.
$$

First impose a positive lower cutoff, displace each mode and sum its Poisson weights. The integral converges as the cutoff is removed since $|1-e^{-ixt}|\le |xt|$. Differentiate in $t$ and integrate back from zero. Equivalently the vacuum spectral distribution of excess energy is gamma with density $x^{B-1}e^{-x/\Lambda}/[\Gamma(B)\Lambda^B]$. There is no atom. The vacuum inverse behaves differently on either side of $B=1$.

* For $`0<B<1`$, scaling $x=\eta y$ in the resolvent integral gives $|1/G|\asymp\eta^{1-B}$. The scaled integral is absolutely convergent and has nonzero imaginary part.
* At $B=1$, the real part of $G$ is $-\log(\Lambda/\eta)/\Lambda+O(1)$ by integration up to fixed energy. Its imaginary part stays bounded. The inverse still vanishes.
* For $B>1$, dominated convergence gives $1/G\to-(B-1)\Lambda$. A charge-like directional factor alone cannot force a zero of the inverse.

[The replay](window.py) checks these cases independently and tests (3) on three-dimensional spectral subspaces of a four-oscillator truncation. Two modes are monitored, one is much softer, and a fourth carries hard recoil. It retains the finite cutoff commutator error and tests the residual as an operator on the whole window. Neither computation substitutes for a lower bound on the actual massless spectral weight. Determining that weight, or a different detector functional with controlled preparation probability, is an open problem.
