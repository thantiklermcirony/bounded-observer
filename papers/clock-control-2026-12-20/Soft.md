# Can bounded local probes be as quiet as the wave?

[Illustrated guide](Two-Meters.pdf) · [Joint test](Pair.md) · [Two devices](Quiet.md) · [Finite sampling](Sampled.md) · [Local checks](QuietSpace.md) · [Filtered pulses](Curl.md) · [Integer calculation](Soft.py) · [Transcript](Soft.txt)

A weak pulse spreads out. At one chosen detector many of the responses arrive with opposite signs. Imagine reversing the corresponding inputs so that all the small replies add. Could the detector keep its reading within bounds simply by saturating at larger input?

Ordinarily it could. **At the minimum idle variance the wave fixes much more than the first derivative.** In a sufficiently large region it fixes how the evolving detector acts on states produced by local kicks. Split the inputs into widely spaced groups. Within one group the detector must then act like a sum of separate local replies. Each contribution has a limited range of frequencies as a function of kick strength. The resulting slope would eventually exceed what the bounded detector can deliver.

This rules out even highly entangled, gapless preparations under the assumptions below. Only **one** component of the transverse traceless wave is needed. We never assume its trace and gradient identities on the device. We do need a strictly local tick, uniformly bounded matched probes and the **minimum** idle noise. The [finite register construction](Quiet.md) reproduces the response with extra noise.

## 1. What is tested

Use a periodic cube of $V=L^3$ cells. Distances are in the maximum norm. Let $X_x$ be the Hermitian probe for component 11 at cell $x$, used both for a kick $\exp(i\lambda X_x)$ and for readout. Take any stationary state $\rho$ of a unitary tick on any finite matrix space. One can work within a physical sector. Assume the following uniform bounds.

* After scalar shifts, $`\|X_x\|\le B`$. Take $B>0$ throughout. At $B=0$ every response vanishes.
* $X_x(t)$ in the Heisenberg picture has assigned radius at most $r+b t$ for integer $t\ge0$. Operators assigned to disjoint regions commute. The radii $r,b$ are nonnegative integers.

No translation symmetry, tensor factorization, bound on dimension, preparation circuit, energy gap or local pass tests are required. Write $\bar X_x=X_x-\langle X_x\rangle I$ and measure

$$
 R_n(d)=V^{-1}\sum_x i\langle[X_{x+d}(n),X_x]\rangle,\qquad
 I_L=V^{-1}\sum_x\langle\bar X_x^2\rangle .
$$

It suffices to keep the even part $R_n^+(d)=(R_n(d)+R_n(-d))/2$. The idle number $I_L$ averages the variances after centering at each site.

The benchmark is fixed by the [calibrated wave](Quiet.md). For momenta $k$ in the periodic grid put

$$
 m_i=2-2\cos k_i,\quad \ell=\sum_i m_i,\quad c=1-\ell/8,\quad
 \theta=\arccos c,\quad a=(m_2+m_3)^2/8 .
$$

The double spatial difference of a unit 11 setting is a rank one tensor with trace of magnitude $m_2+m_3$. Trace reversal in its quadratic pairing leaves half the squared trace. The factor $1/4$ in the impulse gives $a$. Thus the required response and minimum mean variance are

```math
 \sum_d R_n^+(d)\cos(k\cdot d)=a(k)\frac{\sin(n\theta)}{\sin\theta},
 \qquad I_{*,L}=\frac1V\sum_k v(k),\qquad v(k)=\frac{a(k)}{2\sin\theta(k)}.
```

Both targets vanish at zero momentum. Write $`I_*=\int v(k)\,dk`$ with normalized Haar measure on the three-torus. The function $v$ is continuous at the origin.

**Result.** Suppose the response agrees at all positive lags and $`I_L=I_{*,L}`$. For each positive $n$ such that

$$
 L>4(2r+n\max(1,b)+b+2)
$$

we must have

$$
 \boxed{\displaystyle\sum_d |R_n^+(d)|\le 2B^2(4r+2b+1)^3.} \tag{1}
$$

The wave violates (1) for sufficiently large $n$. Moreover **no sequence** with these fixed local bounds and $L\to\infty$ can converge to the wave at every fixed displacement and lag while $`\limsup I_L\le I_*`$. This second conclusion allows an arbitrary fixed initial interval of missing lags.

These are restrictions on implementing a specified wave law in cell units. A match at long wavelengths alone is a different question.

### A finite instance

Set $r=0$, $b=2$, $B=7/5$ and $L=593$. Then the right side of (1) is 490. At tick 72 the target gives **555.3057169929** to ten decimal places. [Soft.py](Soft.py) evaluates the comparison in integers, checks an independent axial recurrence, and finds the first crossing of this bound at tick 66. The contradiction uses the idle condition as well as the response constraints. A single late impulse alone would not establish it. With the finite sampling test in section 2 the latest required lag is at most 397. Indeed at a nonzero momentum $\min(\theta,\pi-\theta)\ge\sin(\pi/593)>\pi/594$, so the integer in that test is at most 198.

The idle variance by itself fits the norm budget. Indeed for $u=m_2+m_3$ one has $\ell(16-\ell)\ge6u$ by checking the endpoints of $[u,u+4]$. Thus $v\le u^{3/2}/(2\sqrt 6)$. The grid means of $u$ and $u^2$ are 4 and 20, giving $`I_{*,L}\le\sqrt{80/24}<B^2`$.

## 2. Silence selects one time direction

Represent a probe insertion by $\phi_x(t)=\bar X_x(t)\sqrt\rho$ in the space of matrices with the Hilbert–Schmidt inner product. Write $\Omega=\sqrt\rho$. Time translation is a unitary on these vectors by stationarity. For each $k$ combine the probes with the two real patterns $\cos(k\cdot x)/\sqrt V$ and $\sin(k\cdot x)/\sqrt V$. Sum their positive time spectral measures to get $\mu_k$, using eigenphase $e^{i\nu}$ for Heisenberg translation.

By the commutator rule in [Sampled](Sampled.md), the sine moment at $n$ is half the cosine transform of $R_n^+$. The average of the masses over $k$ is $I_L$ by Parseval. For $0<\theta<\pi$ the required sine moments give

```math
 \mu_k(\{\theta\})-\mu_k(\{-\theta\})=v(k).
```

To see this, multiply each moment by $2\sin(n\theta)$ and take the Cesàro mean over positive $n$. All other phase contributions vanish, including the endpoints. A fixed number of missing early lags does not affect this step.

Positivity requires mass at least $v(k)$ for each $k$. Equality of the **one mean** $`I_L=I_{*,L}`$ leaves no extra mass anywhere. Each of the real patterns therefore creates only phase $\theta$, or the zero vector. For a finite box one can instead use the at most seven selected lags per nonzero mode in [Sampled, section 2](Sampled.md). Their variance bounds have the same equality case. Equality then supplies every omitted cosine-transform response.

Use a hat for the spatial Fourier transform of the vector array. The two real patterns imply

$$
 \widehat\phi(k,t)=e^{it\theta(k)}\widehat\phi(k,0).
 \tag{2}
$$

Consequently let $C=I/4+\sum_i(T_i+T_i^{-1})/8$ be the spatial stencil with multiplier $c$, and $P_{-1}=0,\ P_0=1,\ P_{j+1}=2CP_j-P_{j-1}$. The local operator

```math
 D_{x,n}=\big[P_{n-1}(C)\bar X(1)-P_{n-2}(C)\bar X(0)\big]_x
```

has $D_{x,n}\Omega=\bar X_x(n)\Omega$. So far this is an equality only on the idle state.

## 3. A local equality survives nearby insertions

**Lemma.** Suppose $A$ is supported in a cube of radius $W$, $A\Omega=0$ and $L>4(W+r+b+1)$. Then $A\phi_y(0)=0$ for every $y$.

Place the cube centre at the origin. Both $A\phi_y(0)$ and $A\phi_y(1)$ vanish when $y$ is farther than $M=W+r+b$, since the distant operator commutes through $A$. Apply any scalar linear functional to the two arrays, then transform in $y$. Their transforms $f,g$ are Laurent polynomials of coordinate radius at most $M$ in $z_i=e^{ik_i}$. Equation (2) gives $g=e^{i\theta} f$ on the grid. Hence

$$
 (g-c f)^2=(c^2-1)f^2 .
 \tag{3}
$$

The difference has coordinate radius at most $2(M+1)$. The size condition prevents aliasing, so (3) holds as a polynomial identity after clearing negative powers.

Fix $z_1,z_3$ on their unit circles. In the complex variable $z_2$ the equation $c=-1$ reads

$$
 z_2+z_2^{-1}=m_1+m_3-14\in[-14,-6].
$$

Its two nonzero roots are simple. At either one the right side of (3) would have odd vanishing order for any nonzero polynomial $f$, while the left side is a square. Thus $f$ vanishes identically for every choice of the two transverse variables. The scalar functional was arbitrary, proving the lemma.

In words, two consecutive spatial patterns with only the selected time phase cannot both have finite support unless they vanish. The square root in the phase makes this precise.

Now let $A=\bar X_x(n)-D_{x,n}$ and $W=r+n\max(1,b)+1$. All probes $X_y$ within displacement $n+1$ of $x$ fit in this same cube. If $AP\Omega=0$ for any word $P$ in these probes, applying the lemma to $AP$ gives $AP X_y\Omega=0$, including the scalar part. Induction and the convergent exponential series give

$$
 X_x(n)K\Omega=(D_{x,n}+\langle X_x\rangle I)K\Omega
 \tag{4}
$$

for every product $K$ of kicks there. The observed linear response and idle equality forced (4). No law for finite pulses was imposed.

## 4. Adding weak replies without allowing collective saturation

For a fixed output $x$, take all inputs in the cube of displacement $n+1$. Split them into $J=(4r+2b+1)^3$ classes by taking the lifted coordinates modulo $4r+2b+1$. The box condition keeps this cube within a single chart with pairwise distances unwrapped. Within each class the kicks commute, and a single radius $r+b$ term can meet at most one kick.

Choose one class, signs $s_y=\pm1$, and put

$$
 K(\lambda)=\prod_y \exp(i\lambda s_y X_y),\qquad
 F(\lambda)=\langle K(\lambda)^\dagger X_x(n)K(\lambda)\rangle .
$$

For every real $\lambda$, $|F|\le B$. Replace the readout using (4). Each term in $D_{x,n}$ contains just one probe at time zero or one. All but at most one kick cancel around it. The frequencies in $F$ as a function of $\lambda$ therefore have magnitudes at most $2B$, the maximum eigenvalue difference of a **single** input.

For completeness the needed derivative bound follows from the absolutely convergent Fourier series of the odd triangular wave of period four. Integrating each sine coefficient gives, on $|u|\le1$,

$$
 u=\sum_{j\ge0} w_j\sin((2j+1)\pi u/2),\quad
 w_j=\frac{8(-1)^j}{\pi^2(2j+1)^2},\qquad \sum_j|w_j|=1 .
$$

The last identity follows at $u=1$. On each exponential frequency use $u=\omega/(2B)$ and sum, obtaining

```math
 F'(0)=B\sum_{j\ge0} w_j\,[F(h_j)-F(-h_j)],\qquad
 h_j=(2j+1)\pi/(4B).
 \tag{5}
```

Thus $|F'(0)|\le 2B^2$. Choose each sign to align its individual derivative. Sum over classes, average over $x$, then symmetrize and take the triangle inequality. The target has support in the displacement cube because its multiplier is $aP_{n-1}(c)$, of radius at most $n+1$. This proves (1).

## 5. The wave exceeds every fixed bound

Sum the target over coordinates one and three. The resulting axial kernel has absolute sum at most the full absolute sum. For the unwrapped stencil its Fourier polynomial on $0\le k\le\pi$ is

$$
 H_n(k)=A(k)\sin(n\theta(k)),\quad s=\sin(k/2),\quad
 A=\frac{2s^3}{\sqrt{1-s^2/4}},\qquad \theta=2\arcsin(s/2).
$$

Use the even extension and write $h_{n,j}$ for the Fourier coefficients. No coefficient aliases in the boxes in (1), since the degree is at most $n+1$.

The coefficients go to zero uniformly in $j$. Here is a bound with constants. We have

$$
 \theta''=-\frac{3s}{16(1-s^2/4)^{3/2}},\quad
 A/|\theta''|\le8,\quad A_{\max}=4/\sqrt3 .
$$

For either phase $p(k)=\theta(k)\pm jk/n$ its derivative is monotone. On $|p'|\le\delta$, the integral of $A$ is at most $8\int|p''|\le16\delta$ over that part. Each of at most two remaining intervals contributes at most $4 A_{\max}/(n\delta)$ to the magnitude of the integral of $A e^{inp}$. Integrate by parts using $1/(inp')$. The two endpoints, the variation of the increasing amplitude and the variation of $1/p'$ give the four terms. Taking $\delta=n^{-1/2}$ and using the cosine coefficient integral gives

$$
 \max_j |h_{n,j}|\le\frac{16+32/\sqrt3}{\pi\sqrt n}<\frac{11}{\sqrt n}.
$$

The same estimate for $A^2$ gains at most a factor $A_{\max}$. Parseval, $\sin^2 z=(1-\cos(2z))/2$ and $`\pi^{-1}\int_0^\pi A^2\,dk\ge 5/4`$ from $A^2\ge4s^6$ yield

$$
 \sum_j |h_{n,j}|^2\ge 5/8-10/\sqrt n,\qquad
 \sum_j|h_{n,j}|\ge\frac{5\sqrt n}{176}\quad(n\ge1024).
$$

The last step divides the squared sum by the largest coefficient. Thus even this single slice eventually violates (1). In particular at fixed radii, exact implementations on growing boxes would require probe norm budgets growing at least as $L^{1/4}$. This is a necessary resource bound only.

## 6. What survives finite precision?

A strict consequence is available without estimating an experimental tolerance. Fix $B,r,b$ and a fixed minimum lag. For some finite set of displacements and lags at or above that minimum, some $\epsilon>0$ and all sufficiently large boxes, agreement to within $\epsilon$ on that set implies $`I_L>I_*+\epsilon`$ in the stated calibration. The proof gives no useful numerical value of $\epsilon$.

**Proof.** If this failed, exhaust the countably many entries by finite sets with errors tending to zero and choose a contradicting sequence of increasing boxes. Average each state's moments over the choice of spatial origin. Keep both the original fields and their site-centred versions as labels. At each fixed word length the norms are uniformly bounded. A diagonal subsequence makes all moments of words in integer space and time converge.

The limit is a positive normalized functional on words. Give words the inner product $\langle P,Q\rangle=\lim\langle P^\dagger Q\rangle$, quotient by zero norm and complete. The identity word gives the unit vector $\Omega$. Left multiplication by each field is bounded by its original norm bound, since the inequality holds on every finite box before taking the limit. All required local commutations persist. The differences $X_x(t)-\bar X_x(t)$ are central and time independent. Spatial and time translations of labels give commuting unitaries, by origin averaging and stationarity.

Let $\mu$ be the joint spectral measure of $\bar X_0\Omega$ for these translations. Its mass is $`\lim I_L\le I_*`$. Symmetrize in $k\leftrightarrow-k$ to get $\mu_e$. By the commutator convention, integration of $\cos(k\cdot d)\sin(n\nu)$ against $\mu_e$ gives half the limiting even response. These moments match those of

```math
 d\mu_*=v(k)\,dk\,\delta_{\theta(k)}(d\nu).
```

To include missing early lags, subtract $`\mu_*`$ from $\mu_e$, then take the part odd in time phase $\nu$. All but finitely many temporal Fourier coefficients vanish as measures in $k$, since all spatial cosines were tested and the measure is spatially even. By Fourier uniqueness this odd difference is a finite sum of spatial measures times trigonometric polynomial densities in $\nu$. Such a sum gives zero mass to every subset of either graph $\nu=\pm\theta(k)$.

Restrict to the positive graph $0<\nu=\theta(k)<\pi$. The preceding equality says that $\mu_e$ there equals $`\mu_*`$ plus the reflection of any mass on the negative graph. Therefore $\mu_e$ has at least the target mass on the positive graph alone. Its total mass bound forces equality and no other mass. By positivity and evenness of $\theta$, the unsymmetrized $\mu$ must also be supported on the same positive graph.

This restores the content of (2) on the infinite lattice. More explicitly, time translation of $\bar X_0\Omega$ equals the spatial spectral multiplier $e^{i\theta(k)}$ acting on that vector. In the local lemma the two arrays paired against any vector $\psi$ are Fourier coefficients of the spatial measure

$$
 \langle A^\dagger\psi,E_{\rm space}(dk)\bar X_0\Omega\rangle
$$

and of that measure times $e^{i\theta(k)}$. Both arrays have finite support, so both measures have trigonometric polynomial densities, by Fourier uniqueness. Equation (3) and the simple-root argument apply without any wrap condition. The word induction and (4) follow as before, with the central scalar field replacing the site mean.

Finally (5) remains valid. For a fixed $n$ and fixed kick group apply (5) in each finite box to the expectation with the **replacement** readout $D_{x,n}+X_x-\bar X_x$. Its terms still meet at most one kick, and its norm is bounded uniformly in box size by a finite constant depending on $n$. The values and the derivative at zero converge by the bounded exponential series and convergence of moments. Absolute summability of the weights permits taking the limit in (5). Only in the limit use (4) to bound the resulting function by $B$. Thus (1) holds at every fixed $n$ in the limit, contradicting section 5. This proves the finite-precision statement.

## 7. Scope and next test

A fixed nonzero finite real pulse filter as in [Curl](Curl.md) multiplies both $a$ and $v$ by $|s_{\rm pulse}(e^{i\theta})|^2$. Use the same weights for kick and readout. For a filter of width $w$ ticks (last occupied tick minus first) this is a polynomial of degree at most $w$ in $c$. Enlarge the displacement cube and $W$ by $w$ and apply the argument to the effective probes with their own norm and radius bounds. The phase and the simple roots in (3) are unchanged. In section 5 the modified amplitude has bounded variation, bounded ratio to $|\theta''|$ and positive squared integral because a nonzero polynomial cannot vanish on a whole frequency interval. The divergence and limiting obstruction remain, with different constants.

This closes one possible escape from [the local-check bound](QuietSpace.md). Letting the local checks lose their gap cannot by itself buy *minimum* idle noise at the full wave response. The weaker question with **extra** idle noise and exact trace and gradient constraints remains separate. Other possibilities include growing calibrated probe ranges, growing norms, dynamics with small tails outside every exact cone, and agreement only over a restricted band. The proof gives no choice among them for nature. A useful next measurement is the excess variance required for a given finite set of calibrated pulse readings.

**Verification.** Run the linked Python file with Python 3. It uses the standard library and no data files. It evolves $8\cdot4^{n-1} R_n^+$ by integer shifts, folds spatial reflections and the interchange of axes 2 and 3, and checks the axial projection and fourth moment at every tick through 72. It verifies the finite numerical example. The operator and limit arguments above are mathematical derivations for review, without a Lean formalization.
