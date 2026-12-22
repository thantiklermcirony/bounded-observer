[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Network/Silence.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much energy spectrum does an exactly delayed observation require?

[Chapter guide](README.md) · [Interactive test](../../collection/Clock-Network/index.html) · [Rational arithmetic](../../collection/Clock-Network/silence.py) · [Results](../../collection/Clock-Network/silence.txt) · [Finite patch obstruction](Patches.md)

A receiver has one binary effect. A sender makes one of two preparations. Can the difference in the receiver's probabilities be **exactly zero** for an initial interval and then become appreciable? There is a distinction between bounding the mean energy and cutting off all high energies. It is visible without assuming any spatial geometry.

### Results in brief

* A common time-independent Hamiltonian with a hard spectral ceiling on the two preparations cannot produce such an onset. We bound the early contrast that must occur, or, if the early contrast is exactly zero, how much weight must lie outside any proposed band.
* A continuum field can give exact delay at finite mean energy. We calculate an example with peak contrast $e^{-1/2}$ and compact support in time.
* There is a sharp boundary in a family of high-energy tail conditions. For $H\ge0$ in fixed units and
$$
 W_p(E)=E/\log^p(e+E),\qquad p\ge0,
$$
if both input states have finite expectation of $\exp(c W_p(H))$ for some $c>0$ and $p\le1$, exact delayed onset is impossible. For **every** $p>1$ there are strictly delayed examples with this finite expectation for some $c>0$, hence with every polynomial energy moment finite.

The boundary is an existence statement across models. Having a sufficiently long tail does not force locality or produce a signal. It concerns ideal, exact silence over a continuum of times. Finite measurements constrain a tail only with error bars. It neither proves that physical space is infinite nor singles out a gravitational dynamics.

## 1. Operational assumptions

Let $\rho_+,\rho_-$ be density operators including any instruments and clocks. For a fixed self-adjoint generator $H$ and fixed effect $0\le E_B\le I$ set
$$
 F(t)=\mathrm{tr}\big[(\rho_+-\rho_-)e^{itH} E_B e^{-itH}\big].
$$
We compare fresh preparations. No measurement update at earlier times is imposed. A finite autonomous instrument can be part of $H$ and $E_B$ can simply read its memory. Only the **difference** of probabilities matters. A detector may click on the vacuum. This distinction underlies the discussion of the two-atom problem by [Hegerfeldt](https://arxiv.org/abs/quant-ph/9707016) and [Buchholz and Yngvason](https://arxiv.org/abs/hep-th/9403027).

Time is a continuous additive evolution parameter with $\hbar=1$. There is no spatial metric in the bounds of §§2–3. If an external agent switches the generator, the readout varies arbitrarily with time, or only discrete ticks are fundamental, the assumptions have changed. A band on the detector alone is insufficient. The spectral restriction must control the two joint preparations under the actual generator. Pre-existing sender–receiver correlations are allowed by the inequalities. Interpreting a contrast as communication additionally requires physically local preparation choices.

## 2. A quantitative test using finitely many times

Suppose both preparations are supported on one spectral interval of width $\Omega$. Project the effect to that interval, subtract $I/2$ in the expectation difference and subtract the spectral midpoint from $H$. The effect norm is now at most $1/2$ and the generator norm at most $\Omega/2$. Each commutator costs at most $\Omega$. Since the trace distance in trace norm is at most two,
$$
 |F^{(n)}(t)|\le\Omega^n .
$$
This holds even in an infinite-dimensional band. Let $A>0$ be the end of the early window and $T>A$ the later reading. Set $z=2T/A-1>1$. Use the $m+1$ times $t_j=A[1+\cos(j\pi/m)]/2$, $0\le j\le m$, $m\ge1$. If $|F(t_j)|\le\epsilon$ and $|F(T)|\ge C>0$, then
$$
 \boxed{C\le T_m(z)\epsilon+R_m,\qquad
 R_m=\frac{(\Omega A)^{m+1}(z^2-1)U_{m-1}(z)}{4^m(m+1)!}.}
$$
Here $T_m,U_m$ are the two kinds of Chebyshev polynomial. At the extrapolation point all Lagrange numerators are positive. The denominator signs alternate as $(-1)^j$. Since $T_m(\cos(j\pi/m))=(-1)^j$, the sum of absolute interpolation weights is $T_m(z)$. The product of monic node differences in scaled coordinates is $(z^2-1)U_{m-1}(z)/2^{m-1}$ by its roots and leading coefficient. Multiplying by $(A/2)^{m+1}$ and the derivative bound in the ordinary real interpolation remainder proves the inequality. The remainder tends to zero for fixed finite $\Omega,A,T$. Thus exact silence on the whole interval rules out every hard band if a later contrast exists.

**Tail alternative.** Let $p$ be the larger outside probability of the two preparations relative to any chosen band. Project and normalize each state. The trace distance to the projected state is at most $\sqrt p$ by projecting a purification. If a projected state has zero weight, the bound below is trivial. The two contrasts differ by at most $2\sqrt p$ at every time, giving

```math
 \boxed{p\ge\left[\frac{(C-T_m(z)\epsilon-R_m)_+}{2(1+T_m(z))}\right]^2.}
```

This provides a finite-data inequality after confidence allowances on the sampled contrasts. The band interval and test times must be specified independently of any selective reporting.

For $T=2A$ and $C=0.6$ the [integer calculation](../../collection/Clock-Network/silence.txt) searches the first 192 degrees for a strong bound. The following are strict, rounded-down lower limits. The middle column assumes a hard band. The last assumes exact early silence.

| $\Omega A$ | Sample times | Largest early absolute contrast exceeds | Outside probability exceeds |
|---:|---:|---:|---:|
| 1 | 3 | 0.0058822 | $7.7159\cdot10^{-6}$ |
| 2 | 7 | $1.3072\cdot10^{-5}$ | $4.2722\cdot10^{-11}$ |
| 4 | 15 | $1.4333\cdot10^{-11}$ | $5.1365\cdot10^{-23}$ |
| 8 | 30 | $2.9743\cdot10^{-23}$ | $2.2117\cdot10^{-46}$ |

The rapid loss of sensitivity matters. Testing strict silence at a large proposed bandwidth can require precision far beyond any available apparatus. No data in this table were measured.

## 3. How quickly may the high-energy tail fall?

Assume $H\ge0$ and all energy moments finite. Write $\rho=(\rho_++\rho_-)/2$ and $`m_n=(\mathrm{tr}\,\rho H^{2n})^{1/2}`$, so $m_0=1$. Unless all energy is zero these numbers are positive. They are logarithmically convex by Cauchy–Schwarz. We use a finite-order version of the derivative argument of Bang, as presented by [Rainer and Schindl, theorem 1](https://www.mat.univie.ac.at/~armin/publ/borelQA.pdf#page=4).

In a purification, differentiate the expectation by putting $j$ powers of $H$ on one vector and $n-j$ on the other. The centered effect has norm at most $1/2$. Summing the two states using Cauchy–Schwarz gives at most $m_jm_{n-j}\le m_n$ before the binomial coefficient. Consequently $|F^{(n)}|\le M_n=2^nm_n$. Finite moments justify the strong derivatives of the two purified vectors without any domain requirement on $E_B$ beyond boundedness.

Suppose $F=0$ through an open interval ending at $A$ and $|F(T)|\ge C>0$. Put $q_0=\lceil\log(1/C)\rceil$. For every $N>q_0$,
$$
 \boxed{\sum_{n=q_0+1}^N\frac{m_{n-1}}{m_n}\le2e(T-A).}
$$
Only moments through order $2N$ are needed for that finite conclusion.

To see this put $\mu_n=M_n/M_{n-1}$, a nondecreasing sequence. On $[A,T]$ define the continuous envelope
$$
 B_N(t)=\max_{0\le j\le N}\frac{|F^{(j)}(t)|}{e^j M_j}.
$$
At $A$ it vanishes. At $T$ it reaches at least $e^{-q_0}$. If $B_N(t)=e^{-q}$ for integer $1\le q\le N$, then for any forward step $h$ inside the interval,

```math
 B_N(t+h)\le e^{-q}\exp(e\,\mu_q h).
```

For $`j<q`$, Taylor-expand $F^{(j)}$ through order $q-j-1$. Each derivative at $t$ is bounded by $e^{-q}e^{j+i}M_{j+i}$, with $M_{j+i}/M_j\le\mu_q^i$. The order $q-j$ remainder uses $M_q=e^{-q}e^q M_q$. For $j\ge q$ the global bound already gives $e^{-j}\le e^{-q}$. This proves the envelope inequality. The first crossings from $e^{-q}$ to $e^{-(q-1)}$ require at least $1/(e\mu_q)$ of time each. Sum those disjoint intervals to obtain the result.

It follows that $\sum_{n\ge1}m_n^{-1/n}$ must converge. Indeed let $b_j=m_{j-1}/m_j$. By arithmetic-geometric means on $j b_j$ and $n!\ge(n/e)^n$,
$$
 m_n^{-1/n}=(b_1\cdots b_n)^{1/n}
 \le\frac e{n^2}\sum_{j=1}^n j b_j .
$$
Sum in the other order and use $\sum_{n\ge j}n^{-2}\le2/j$.

Now assume $`\mathrm{tr}\,\rho\,\exp(cW_1(H))=D<\infty`$ for some $c>0$. With $u=E/\log(e+E)$ one has $E\le2u\log(e+u)$, since $\log x\le\sqrt x$ for $x\ge e$ implies $e+u\ge\sqrt{e+E}$. For $u\le n$ this bounds $E$ by $2n\log(e+n)$. For $u>n$ it bounds it by the same expression times $(u/n)^2$, using that $\log(e+u)/u$ decreases. Maximizing $E^{2n}e^{-cu}$ by this estimate gives

```math
 m_n^{1/n}\le D^{1/(2n)}\,2n\log(e+n)\max(1,(4/(ce))^2).
```

Its reciprocal series diverges. This contradicts a delayed onset. For $0\le p\le1$, $W_p\ge W_1$, which proves the stated necessary half. The scale in the logarithm is fixed by the energy unit. Changing that unit only changes constants at high energies.

The consequence is about **populated** energies, even if each detector holds only one bit. A generator with an unbounded spectrum on an unused sector is not sufficient. Conversely, an exact vanishing interval for the difference is compatible with positive energy and with a nonzero baseline click rate.

## 4. An exact example at finite mean energy

For the converse choose a free real massless field in three spatial dimensions, canonical normalization $[\varphi(0,\mathbf x),\Pi(0,\mathbf y)]=i\delta(\mathbf x-\mathbf y)$ and unit light speed. This example uses spatial geometry. Let $u$ be a real radial nonnegative density supported on the ball of radius $a$ with integral one and finite squared integral. Use $\Phi_A,\Phi_B$ for equal-time field smearings of $u$ about two centres separated by $D>2a$. Start in either $e^{\pm is\Phi_A}|0\rangle$ and take the fixed receiver effect $(I+\sin(b\Phi_B))/2$. Both preparation and reading are local algebra operations on the stated regions, with instantaneous preparation at time zero. No dynamical model of that preparation device is assumed.

Writing $K(r)$ for the radial autocorrelation of $u$, the future commutator and vacuum variance are

```math
 J(t)=-i[\Phi_A,\Phi_B(t)]
 =\frac1{2D}\int_{|t-D|}^{2a}r K(r)\,dr,\qquad
 V=\langle\Phi_B^2\rangle_0=\frac1\pi\int_0^{2a}K(r)\,dr .
```

The first integral is zero when its lower limit exceeds the upper limit. For the first formula integrate the kernel $\delta(t-r)/(4\pi r)$ over directions of the separation of two samples from the translated balls. The variance uses the equal-time vacuum covariance $1/(4\pi^2r^2)$, or equivalently the Fourier integral with weight $1/(2k)$. The Weyl shift adds $\pm sJ(t)$ to the receiver field. Therefore
$$
 F(t)=e^{-b^2 V/2}\sin(sbJ(t)),\qquad
 \langle H\rangle=\frac{s^2}{2}\int u^2 .
$$
The energy follows by the classical momentum shift or by integrating $k$ against the coherent occupation measure.

For a uniform ball, its overlap volume gives $K(r)=3[1-3r/(4a)+r^3/(16a^3)]/(4\pi a^3)$ on $[0,2a]$. Then $V=9/(16\pi^2a^2)$ and $J(D)=3/(20\pi aD)$. Choose $D=4a,\ b=4\pi a/3,\ s=5\pi D/2$. At either sign the mean excess energy is $75\pi/(2a)$. For $x=|t-D|/a\le2$,

```math
 F(t)=e^{-1/2}\sin\!\left(\frac\pi2[1-5x^2/4+5x^3/8-x^5/32]\right).
```

It is zero on $[0,2a]$, peaks at $4a$ and vanishes again from $6a$ onward. The individual probabilities are $(1\pm F)/2$. This realizes exactly the timing ratio used in §2. The discontinuity of the uniform density at its edge limits the high moments. The next construction shows that an edge discontinuity is unnecessary.

## 5. A family arbitrarily close to the tail boundary

Fix any $p>1$. Choose independent isotropic random vectors uniform on balls of radii
$$
 a_j=\frac{\kappa}{j\log^p(e+j)},\qquad j\ge1,\qquad
 \sum_j a_j=a .
$$
The sum of vectors converges absolutely. Its distribution is a compact radial probability density $u$ since already the first vector has a bounded density. Its Fourier transform is the product of the single-ball transforms
$$
 g(a_j k),\quad g(v)=3(\sin v-v\cos v)/v^3,\quad k=|\mathbf k|.
$$
Each factor has modulus at most one and at most $1/2$ for $v\ge4$. For large $k$, put $n=\lfloor c_0 k/\log^p(e+k)\rfloor$ with $`0<c_0\le\min(1,\kappa/4)`$. Every $j\le n$ then has $a_j k\ge4$. Thus

```math
 |\widehat u(k)|\le2^{-n}\le 2\exp[-c_0(\log 2)\,W_p(k)].
```

This makes the density smooth by Fourier inversion. Its autocorrelation is continuous and strictly positive near zero. Consequently §4 still gives a nonzero peak and exact initial silence. One may set $b=1/\sqrt V$ and $s=\pi/(2bJ(D))$ for the same peak value.

It remains to check the distribution of **total energy**, since a bound on the energy of one mode would not suffice. Expanding a coherent state in particle number gives a Poisson distribution of independently drawn mode energies with finite intensity

```math
 d\lambda(\mathbf k)=\frac{s^2|\widehat u(k)|^2}{2(2\pi)^3 k}\,d^3k.
```

Since $W_p(E)/E$ decreases, $W_p$ is subadditive on nonnegative sums. For $`0<c<2c_0\log 2`$,

```math
 \langle e^{cW_p(H)}\rangle
 \le \exp\left(\int(e^{cW_p(k)}-1)\,d\lambda(\mathbf k)\right)<\infty .
```

The equality on the right for the product of the separate weights follows by summing the Poisson series. The low end is integrable in three dimensions and the high end follows from the Fourier bound. All ordinary energy moments are finite. This supplies the sufficient half for **every** $p>1$. The threshold refers to existence across the stated weight family. The argument combines a classical quasianalyticity estimate with explicit field states. It is not a claim that the general theory of quasianalyticity is new.

## 6. What this means for a bounded observer

Exact causal delay, nonzero later information, continuous autonomous time and a hard cap on the populated joint spectrum cannot all hold together. A finite observer in a field with high-frequency tails can still have an arbitrarily small finite output alphabet. An effective finite model can also reproduce finite-resolution data without exact early silence. A discrete-tick dynamics has a different interpolation problem. These alternatives explain why the [finite path](Unknown.md), the [finite spatial patches](Patches.md) and a strictly local continuum must be judged against different tests.

The result does not force a particular dispersion relation, the number of spatial dimensions or the Einstein equations. It identifies a constraint on any proposed replacement that demands the same exact timing condition.

### Mathematical context

The compact-support versus Fourier-decay boundary belongs to the classical Ingham and Paley–Wiener literature. See [Bhowmik, Ray and Sen](https://arxiv.org/abs/1605.09616) for higher-dimensional analogues. Here the relevant probabilistic bound is on the **total Hamiltonian of a preparation**. The derivation above supplies a finite measurement inequality, the moment argument for a general pair of states and an explicit many-mode example. The proof uses established mechanisms. Priority for the combination has not been assessed.
