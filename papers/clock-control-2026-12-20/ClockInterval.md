# Two stationary readers and the price of a sharp signal time

[Guide](Clocks-That-Weigh.pdf) · [Internal switches](Onboard.md) · [Pairwise test](SharedClock.md) · [Local clocks](LocalSignal.md) · [Calculation](ClockInterval.py) · [Output](ClockInterval.txt)

Can two readers of one unknown quantum phase attain the best two-reading contrast at **every allowed delay with one fixed device**? It depends on how the clock advances.

* **Continuous time with a finite apparatus.** Exact commutation on any open interval forces contrast at most $1/\sqrt2$. This is sharp. Such readers cannot then start transmitting to each other at any later time under the same evolution.
* **Discrete time with a finite apparatus.** A stationary construction attains the [pairwise ceiling](SharedClock.md) simultaneously at every tick from $-m$ to $m$, for aligned clocks. At the very next tick the two reader algebras cease to commute. Section 8 recovers a line of qubits with exactly one tick of travel time per link.
* **Continuous time with no spectral ceiling.** The same sharp onset is possible with a positive Hamiltonian, but at the best contrast each reader excites an infinite first energy moment. We determine the required weights. There are also devices of finite read energy arbitrarily close to optimum. The minimum cost diverges logarithmically with inverse contrast deficit, with a matching leading coefficient.

Section 9 gives a finite check. With both contrasts at least 81%, two kick responses of at most one percentage point at specified lags force a probability difference of at least 32.624 percentage points at one of two later tests.

The measured geometry here is the interval of relative delays with no possible disturbance between two specified local algebras. There are no assigned spatial coordinates or path lengths. We assume quantum mechanics, a common time evolution and an invariant phase code. We do not derive a spatial manifold or a material implementation. Joint measurability of each pair on the input alone is a weaker condition than the commutation used below.

## 1. What stays fixed

Use $\hbar=1$. A common time-independent Hamiltonian $H$ has orthogonal normalized code vectors $|0\rangle,|1\rangle$ at energies $E_0,E_0+\omega$, with $\omega>0$. Each reader has a binary observable $A$ or $B$ given by the difference of its two effects. Both are self-adjoint contractions. The code is prepared once per trial with no extra input label. Define
$$
 B(t)=e^{itH}B e^{-itH},\qquad
 \eta_A=|\langle1|A|0\rangle|,\qquad
 \eta_B=|\langle1|B|0\rangle|.
$$
These magnitudes are the peak-to-trough changes in the positive probabilities around the equator. Assume both at least $\eta$. Diagonal biases are allowed. Assume $[A,B(t)]=0$ on an interval of length $2a$. Simultaneous time translation then gives the same condition for any pair of reading times with that relative delay. We can absorb the midpoint into $B$ to use $|t|\le a$. Open endpoints extend by continuity.

The interesting short-interval case is

```math
 0<\theta=\omega a<\pi/2,\qquad
 k_*=\frac1{1+\sin\theta},\qquad \eta_*=\sqrt{k_*}.
```

The pairwise ceiling is $`\eta_*`$. At longer intervals the ceiling is already $1/\sqrt2$. A two-reader product with a freely chosen joint measurement at each delay does not specify a time evolution on the apparatus.

**One scalar necessary condition.** Set $L=H-E_0$, write $P_L$ for its spectral measure, and remove just the target transition,
$$
 x=(1-|1\rangle\langle1|)A|0\rangle,\qquad
 y=(1-|1\rangle\langle1|)B|0\rangle,\qquad
 d\nu=\langle x,P_L(d\lambda)y\rangle .
$$
With $k=\eta_A\eta_B$ and an unknown phase $\varphi$,
$$
 \frac{\langle0|[A,B(t)]|0\rangle}{2i}
 =k\sin(\omega t+\varphi)+\mathrm{Im}\int e^{it\lambda}d\nu(\lambda). \tag{1}
$$
By Cauchy–Schwarz on spectral partitions,

```math
 r=\|\nu\|_{\rm TV}\le\|x\|\|y\|
 \le\sqrt{(1-\eta_A^2)(1-\eta_B^2)}\le1-\eta^2.
```

Here the total variation is the integral against the absolute measure. Thus $k|\sin(\omega t+\varphi)|\le r$ throughout the interval. This already implies the pairwise ceiling. For $\eta>1/\sqrt2$ the whole angle interval must fit into a single component around a multiple of $\pi$ where $|\sin|\le r/k$. At equality $`\eta=\eta_*`$ its midpoint is that multiple. Relabel an outcome if necessary to have $\varphi=0$.

## 2. The finite continuous obstruction

For finite dimension the right side of (1) is real analytic, so it vanishes everywhere. Evaluate at a quadrature, where the sine has magnitude one. Then $k\le r$ and in fact
$$
 \boxed{\eta_A^2+\eta_B^2\le1.} \tag{2}
$$
Exactly the same argument works whenever $\int e^{c|\lambda|}d|\nu|<\infty$ for some $c>0$, by analytic continuation in a strip. In finite dimension every entry of the **operator** commutator is analytic. Hence if the local algebras commute on an open interval, they commute forever. For an exponential moment of just the code cross measure the conclusion concerns (2) alone.

For sharpness put two qubits at gap $\omega$ under their sum Hamiltonian. Encode $|0\rangle$ as $|00\rangle$ and $|1\rangle$ as $u|10\rangle+v|01\rangle$ for nonnegative $u,v$ with $u^2+v^2=1$. Reading Pauli $X$ on each qubit gives contrasts $u,v$ with commuting algebras for all times. In particular both can reach $1/\sqrt2$.

**Finite tolerances.** Analyticity does not turn a small measured number into zero. For example suppose the left side of (1) has magnitude at most $\varepsilon$ on $[-a,a]$. Let $q$ be the absolute mass outside $[-\Lambda,\Lambda]$ of the full cross measure, including the code atom. Put $R=a+\pi/(2\omega)$. For every integer $n\ge2$,
$$
 2\eta^2-1\le q+(\varepsilon+q)
 \frac{[(n-1)R/a]^{n-1}}{(n-1)!}+\frac{(\Lambda R)^n}{n!}. \tag{3}
$$
Take a nearest quadrature within $\pi/(2\omega)$ of the midpoint. Interpolate the band-limited imaginary part at $n$ equally spaced samples including both ends. Each numerator distance is at most $R$. With spacing $2a/(n-1)$ the denominator products are the spacing to power $n-1$ times $j!(n-1-j)!$. Summing absolute coefficients gives the stated multiplier as an upper bound. The full measure has absolute mass at most one, so the truncated $`n`$th derivative is bounded by $\Lambda^n$. The real interpolation remainder gives the last term. Restore the omitted tail and use $k-r\ge2\eta^2-1$. This estimate applies even if only the sampled commutators are known. The multiplier can be very large.

## 3. A quantitative cost for a continuous interval

Measure the mean absolute energy transfer of the two reader vectors **outside the chosen transition** by

```math
 {\cal E}=\tfrac12\big(\langle x,|L|x\rangle+\langle y,|L|y\rangle\big)
 \ \ge\int|\lambda|\,d|\nu| .
```

Forms may be infinite. The inequality follows from spectral Cauchy–Schwarz and the arithmetic mean bound. For arbitrary effects this is a property of their action on the code, without a specified measurement instrument. For a ground input and projective binary observables the energy increase of the nonselective Lüders measurement of $A$ is $(\omega\eta_A^2+\langle x,Lx\rangle)/2$. Indeed its output is the equal mixture of the input and its conjugate by $A$. This relates the diagnostic directly to an energy cost in that case.

For $`1/\sqrt2<\eta<\eta_*`$ put
$$
 g=1-\eta^2(1+\sin\theta),\qquad b=\omega\sqrt{2\eta^2-1},\qquad
 u=\sqrt{1+ba/g}.
$$
Then
$$
 \boxed{{\cal E}\ \ge\ \frac{4b}{\pi}
 \left[\log\frac{1+u}{2}+\frac1{1+u}-\frac12\right].} \tag{4}
$$
In particular the bound diverges as $`(2b_*/\pi)\log(1/g)+O(1)`$ at fixed $a,\omega$, where $`b_*=\omega k_*\cos\theta`$.

**Proof.** Choose the endpoint farther in angle from the central multiple of $\pi$. Reverse time and signs in the scalar equation if needed, so this endpoint is $a$, at angle $\Theta\in[\theta,\pi/2)$ from the multiple. On $[0,a]$ the residual, with a suitable sign, is
$$
 F(t)=\mathrm{Re}\int e^{it\lambda}\alpha(\lambda)d\rho(\lambda)
     =k\sin(\Theta-\omega(a-t)).
$$
Here $|\alpha|=1$, and $\rho$ is $|\nu|$ or its reflection. The actual deficit $g_0=r-F(a)$ lies in $[0,g]$. The slope towards the endpoint is at least $k\omega\cos\Theta\ge\omega\sqrt{k^2-r^2}\ge b$. Thus $r-F(a-h)\ge g_0+bh$ for $0\le h\le a$.

The vectors $\alpha e^{it\lambda}$ in $L^2(\rho)$ have squared distance $2(r-F(t))$ from the constant one. Their reverse triangle inequality yields
$$
 \int(1-\cos\lambda h)d\rho\ \ge\
 (\sqrt{g_0+bh}-\sqrt{g_0})^2\ \ge\ (\sqrt{g+bh}-\sqrt g)^2 .
$$
Integrate with weight $1/h^2$ from zero to $a$. Extending the left integral to infinity gives $(\pi/2)\int|\lambda|d\rho$ by the elementary cosine integral, equivalently Plancherel on an interval indicator. On the right substitute $s=\sqrt{1+bh/g}$ to obtain $2b\int_1^u s/(1+s)^2 ds$. This proves (4). At zero deficit the integrand on the right before substitution becomes $b/h$. At exact saturation this integral diverges.

**The same bound holds separately for each reader.** Write $F(t)=\mathrm{Re}\langle x,D_t y\rangle$ with $D_t$ a constant phase times the signed evolution used above. Replace $g_0$ by $`(\|x\|^2+\|y\|^2)/2-F(a)`$, still in $[0,g]$. Now apply the reverse triangle inequality to $x-D_{a-h}y$ and $x-D_a y$. The same cosine inequality follows with the spectral measure of $y$ in place of $\rho$. Moving $D_t$ to the other side gives the estimate for $x$. Hence neither reader can transfer the whole cost to the other.

## 4. Which high frequencies are forced?

At $`\eta=\eta_*`$ the endpoint conditions in (1) saturate the variation bound with opposite signs. For $\rho=|\nu|$, the phase of $e^{ia\lambda}d\nu/d\rho$ must be $-i$ and at $-a$ it must be $+i$, almost everywhere. Consequently $e^{2ia\lambda}=-1$. The only possible absolute frequencies are
$$
 \kappa_j=(j+\tfrac12)\pi/a,\qquad j=0,1,\ldots .
$$
The mass at each pair of signed frequencies is uniquely determined,

```math
 \boxed{\rho\{|\lambda|=\kappa_j\}=k_* w_j,\qquad
 w_j=\frac{2\omega\cos\theta}{a(\kappa_j^2-\omega^2)}.} \tag{5}
```

Indeed the phases reduce the cancellation condition to the sine series
$$
 \sin(\omega t)=\sum_{j\ge0}(-1)^j w_j\sin(\kappa_j t),\qquad |t|\le a . \tag{6}
$$
Integrating against the orthogonal sines on $[0,a]$ gives exactly (5). Conversely these sines are complete by even reflection at $a$ followed by odd reflection at zero. The coefficients are summable, so equality holds also at the endpoints and $\sum_j w_j=\sin\theta$. Equality in the total variation bound forces **both** residual vector spectral measures to equal $\rho$. In fact the absolute cross measure is dominated by their average, the total masses coincide, and equality in Cauchy–Schwarz on each spectral set gives equal masses there. Each reader therefore has an infinite first absolute moment.

**The onset is forced, too.** Once the absolute weights and endpoint phases are known, (1) is fixed at every delay. At $t=a+s$ with $`0<s\le a`$ the auxiliary sine series reflects to $a-s$, so (1) must equal $`2k_*\cos\theta\sin(\omega s)>0`$. This statement applies to every continuously saturating device, independent of the signs of its auxiliary energies.

## 5. One device that realizes the cancellation

Here is an operator construction, since cancellation of one matrix element alone would be insufficient. Use a one-particle mode $e_c$ of frequency $\omega$ and orthogonal auxiliaries $e_j$ of frequencies $\kappa_j$. Use the exterior-algebra Hilbert space with the sum-of-occupied-frequencies Hamiltonian $H=d\Gamma(h)$, vacuum $|0\rangle$ and one-excitation code state $|1\rangle=e_c$. Write $\gamma(v)=a^\dagger(v)+a(v)$ for the creation plus annihilation matrices satisfying the anticommutation relations, and $\Gamma=(-1)^{\rm number}$ for parity. Thus

```math
 \{\gamma(u),\gamma(v)\}=2\mathrm{Re}\langle u,v\rangle I,\qquad
 \Gamma\gamma(v)=-\gamma(v)\Gamma .
```

This is an abstract spin representation. We do not impose a fermionic parity superselection rule. Define real unit vectors

```math
 u=\sqrt{k_*}\left(e_c+\sum_j\sqrt{w_j}\,e_j\right),\qquad
 v=\sqrt{k_*}\left(e_c-\sum_j(-1)^j\sqrt{w_j}\,e_j\right).
```

Take the fixed observables
$$
 A=\gamma(u),\qquad B=i\Gamma\gamma(iv).
$$
Both square to one, $A|0\rangle=u$ and $B|0\rangle=v$. The code contrasts equal $`\eta_*`$. For every time,

```math
 [A,B(t)]=2i\Gamma\,\mathrm{Im}\langle u,e^{ith}v\rangle .
```

By (6) the full operators commute throughout the interval. Its onset is exactly the one required by section 4.

**Whole local algebras.** To give each reader a full qubit algebra, add two fresh orthogonal positive-frequency modes $e_A,e_B$ and a second generator at each side, $\gamma(e_A)$ and $i\Gamma\gamma(ie_B)$ respectively. Use parity on the enlarged space in both right generators. Each side now has two anticommuting involutions, generating a copy of the two by two matrix algebra. All added cross commutators vanish for all delays by orthogonality of invariant subspaces. Thus arbitrary operations confined to these two algebras cannot disturb one another in the interval. Just outside the interval a nonzero commutator allows a disturbance on some state. This constructs the reader algebras and their common Hamiltonian. It supplies no chain of intermediate material sites or short-range decomposition of the Hamiltonian.

## 6. Finite energy as close as desired

There is a way to suppress the high frequencies while keeping the **entire** interval free of disturbance. Start with (6) for the slightly longer half-width $a'=a+\delta$, with $\omega a'<\pi/2$. Use primes on its frequencies and weights. Let $p_\delta$ be a nonnegative even unit-integral kernel supported on $[-\delta,\delta]$, scaled from a fixed shape, with nonnegative Fourier transform $\chi_\delta$. For the cost estimate assume also $\chi_\delta(\lambda)=O((\delta|\lambda|)^{-2})$ at large argument. A triangular density gives $\chi_\delta(\lambda)=\mathrm{sinc}^2(\delta\lambda/2)$. Alternatively convolve a nonnegative smooth bump of integral one and half the width with its reflection.

Convolution of the cancellation identity preserves zero on $[-a,a]$. This specifies a **new autonomous reader**, with no timing randomization. In the construction of section 5 use squared mode amplitudes

```math
 \frac{\chi_\delta(\omega)}{Z},\qquad
 \frac{w'_j\chi_\delta(\kappa'_j)}{Z},\qquad
 Z=\chi_\delta(\omega)+\sum_j w'_j\chi_\delta(\kappa'_j) ,
```

with the same relative signs as before. The first number is the new squared contrast $k_\delta$. The triangular choice has finite first and second energy moments. A smooth compact choice gives every polynomial moment finite. For a positive kernel in the interior of its support the transition to a nonzero commutator starts immediately past $a$, because the unsmoothed response is zero inside and strictly positive just beyond $a'$.

At the enlarged endpoint, (6) gives an exact expression for the normalization,

```math
 \frac{1-k_\delta}{k_\delta}=
 \frac{\int p_\delta(s)\sin(\omega(a'-|s|))ds}{\chi_\delta(\omega)}
 =\sin\theta+\omega\cos\theta\,(\delta-\mathbb E|s|)+O(\delta^2).
```

The equality uses $`(-1)^j\sin(\kappa'_j(a'-|s|))=\cos(\kappa'_js)`$. For a triangular density $\mathbb E|s|=\delta/3$. The actual deficit $g_\delta=1-k_\delta(1+\sin\theta)$ is proportional to $\delta$ to first order.

The cost is

```math
 {\cal E}_\delta=\frac1Z\sum_j\kappa'_j w'_j\chi_\delta(\kappa'_j)
 =\frac{2b_*}{\pi}\log(1/g_\delta)+O(1).
```

To verify this, $`\kappa'_j w'_j`$ differs from $2\omega\cos(\omega a')/[\pi(j+1/2)]$ by a uniformly summable $O((j+1)^{-3})$. Through $`\kappa'_j\delta\le1`$ the filter differs from one by $`O((\kappa'_j\delta)^2)`$, changing the sum by a bounded amount. Beyond that range its $`O((\kappa'_j\delta)^{-2})`$ tail contributes another bounded amount. Finally $Z=1+\sin\theta+O(\delta)$. The leading coefficient thus matches (4). Finite mean energy alone permits contrasts beyond the finite-dimensional ceiling.

## 7. Discrete ticks with just finitely many modes

Take $m\ge1$, tick duration $\Delta=a/m$ and $x=\omega\Delta$. Require commutation for integer delays $-m,\ldots,m$ only. Align the phases at tick zero. Then the endpoint condition still requires $`\eta\le\eta_*`$. With an unknown offset the same ceiling holds if $(2m+1)x\le\pi$. Indeed the sampled angles modulo $\pi$ then have largest gap $\pi-2mx$, so their shortest covering arc has length $2mx$. For sparser samples one should use the actual angles.

Define

```math
 q_j=\frac{(j+1/2)\pi}{m},\qquad
 w^{(m)}_j=\frac{\sin x\cos(mx)}{m(\cos x-\cos q_j)},\qquad 0\le j<m .
```

They are strictly positive and satisfy

```math
 \sin(nx)=\sum_{j=0}^{m-1}(-1)^j w^{(m)}_j\sin(nq_j),
 \qquad |n|\le m . \tag{7}
```

For a proof take coordinates $n=1,\ldots,m$, with weight one except weight $1/2$ at the last, and set $f(0)=0$. The symmetric operator averaging the two neighbours uses $f(m-1)$ at the last coordinate. Its orthogonal eigenvectors $\sin(nq_j)$ have eigenvalues $\cos q_j$ and squared norm $m/2$. On $\sin(nx)$ it acts as $\cos x$ times the vector minus $\sin x\cos(mx)$ at the last coordinate. Projection proves (7). At $n=m$ the weights sum to $\sin\theta$.

Use section 5 with just these $m$ auxiliaries, frequencies $q_j/\Delta$ and weights $w_j^{(m)}$. Repeat the **same unitary** each tick. The apparatus has dimension $2^{m+1}$ before adding the two local-algebra generators. It attains the ceiling simultaneously at every allowed tick. At tick $m+1$ the residual equals its value at $m-1$, so the commutator has norm $`4k_*\cos\theta\sin x>0`$. Between ticks no commutation is promised.

**A necessary cost even for discrete devices.** At aligned saturation the two endpoints require $e^{2imq}=-1$ for the residual spectral phases $q$ of the one-step evolution, measured from the lower code phase. Up to signs and whole turns only the $m$ values $q_j$ occur. By uniqueness in (7), every one must occur with combined absolute cross weight $`k_*w_j^{(m)}`$. Thus at least $m+2$ distinct eigenphases are needed including the original two. For a Hamiltonian generating the step, any branch of the phase logarithm costs at least $q_j/\Delta$ in absolute energy transfer on that pair. Our construction reaches this minimum with

```math
 {\cal E}_m=k_*\sum_{j<m}\frac{q_j}{\Delta}w_j^{(m)}
 =\frac{2b_*}{\pi}\log m+O(1)
```

at fixed $a,\omega$. Indeed the ratio of the discrete to continuous weights at these same frequencies is
$$
 \frac{w_j^{(m)}}{w_j}
 =\frac{\mathrm{sinc}(x)}
 {\mathrm{sinc}((q_j+x)/2)\mathrm{sinc}((q_j-x)/2)}
 =1+O(q_j^2)
$$
uniformly, since both denominator arguments are in $[0,\pi/2]$. The correction to the weighted harmonic sum is bounded. As in section 4 the scalar commutator (1) is then fixed at **all** ticks for every aligned saturating device. In particular its value at tick $m+1$ is $`2k_*\cos\theta\sin x`$, so the first disturbance is unavoidable. On input $|0\rangle$ this quantity is half the initial slope in the mean of $B((m+1)\Delta)$ under a local kick $e^{isA}$.

## 8. A chain recovered from the tick dynamics

The finite construction has a stronger realization. There is a tensor decomposition into **$m+2$ qubits on a line** in which every single-site observable spreads by at most one neighbour per tick. The first and last sites carry the readers. Even the earliest disturbance times for every intermediate pair follow. The ordering comes from the time translates of one reader.

Work on the real vector space underlying the $m+1$ complex modes of (7), with real inner product $\mathrm{Re}\langle\cdot,\cdot\rangle$. Let $R=e^{i\Delta h}$, an orthogonal map on this real space. Then a tick takes $\gamma(w)$ to $\gamma(Rw)$. Form the nested spaces

```math
 K_j=\mathrm{span}_{\mathbb R}\{R^n u: -j\le n\le j\},\qquad 0\le j\le m .
```

They have dimensions $2j+1$. A real dependence, multiplied by $R^j$, would give a nonzero polynomial of degree at most $2j$ vanishing on all $m+1$ phases $e^{ix},e^{iq_0},\ldots,e^{iq_{m-1}}$. All components of $u$ are nonzero. The conjugate phases are another $m+1$ distinct roots, which is impossible. By (7), $iv$ is orthogonal to $K_m$, hence spans its complement.

Take successive real blocks $D_0=K_0$, $D_j=K_j\ominus K_{j-1}$ for $1\le j\le m$, and $`D_{m+1}=\mathbb R\,iv`$. Both $R$ and $R^{-1}$ send each block into that block and its neighbours. Indeed $R^{\pm1}K_j\subseteq K_{j+1}$, and orthogonality excludes blocks two or more steps earlier by moving $R$ to the other side of the inner product. To give the two end blocks two dimensions each, use **one** extra complex spectator mode of frequency $\pi/\Delta$ in place of the two extras in section 5. Put its first real axis at the left end and the other at the right. Each simply changes sign every tick. This leaves the read contrasts and transfers unchanged.

**Which part of this ordering is forced?** Even for an unknown aligned saturating device let $R_0=e^{i\Delta(H-E_0)}$, or the corresponding one-step evolution relative to the lower code phase. Put $U_n=R_0^n A|0\rangle$ and $V=iB|0\rangle$. Sections 4 and 7 force both reader vectors to have norm one, and the **real** inner products are

```math
 \begin{aligned}
 (U_s,U_t)_{\mathbb R}
 &= k_*\left[\cos((t-s)x)+\sum_j w_j^{(m)}\cos((t-s)q_j)\right],\\
 (U_s,V)_{\mathbb R}
 &= k_*\left[\sin(sx)-\sum_j(-1)^j w_j^{(m)}\sin(sq_j)\right].
 \end{aligned}
```

The first line uses the equal absolute spectral weights. The second is minus (1) at tick $-s$. Hence their real Gram matrix is identical to that of $R^n u,iv$ for every set of integer times. The real span has the same successive blocks and direction at the far end, up to an isometry intertwining the ticks. This applies to every sampling $\Delta=a/m$ of a continuously saturating model. It determines a structure on vectors reached from the code. An actual physical tensor product of sites does not follow from these inner products. We next exhibit one in the spin construction.

**From these real blocks to sites.** Choose an ordered orthonormal pair in each block. The corresponding anticommuting matrices can be written as the two Pauli matrices $X_j,Y_j$ preceded by the product of the earlier $Z$ matrices, one qubit per block. This is the finite Jordan–Wigner representation. To see the equivalence, the paired matrices define commuting signs $Z_j$ by multiplying each pair by $-i$. Each first matrix flips just its own sign. Their joint eigenspaces thus have equal dimension, one by dimension count. Fix phases by ordered flips to obtain the indicated strings. Total parity is the product of all the $Z$ matrices up to overall sign. Consequently the generators $i\Gamma\gamma(w)$ instead have their strings to the **right**.

The algebra of the sites through $j$ from the left is generated by ordinary $\gamma$ matrices from the blocks through $j$. The corresponding right algebra is generated by the parity-multiplied matrices from the right. Either algebra grows by at most one block in a step, using the block property of $R$ and invariance of parity. Intersect the two support bounds for an individual site. Its image is supported on that site and its two neighbours. This proves a statement about **arbitrary local operations**, beyond the two selected margins. In particular $A$ acts only at site zero and $B$ only at site $m+1$.

**Every separation is read from the first possible disturbance.** Let $\alpha$ be one Heisenberg step. If $`i<j`$, then $\alpha^{j-i}$ of the algebra at $i$ must fail to commute with some observable at $j$. Otherwise its support ends at $j-1$ or earlier. Images of all sites strictly left of $i$ already end there by the propagation bound. Thus the whole left block through $i$ would map inside the block through $j-1$. Apply this to a left-end observable after $i$ steps. After $m+1$ total steps it could not reach the right end, contradicting the nonzero endpoint commutator of section 7 at delay $-(m+1)$. The other endpoint sign proves the reverse direction. Thus the first possible influence time is exactly $|j-i|$ ticks between distinct sites in either direction. A nonzero commutator permits a local unitary perturbation changing an expectation on some preparation.

We have recovered a path distance for **one** reversible dynamics and a specified choice of accessible algebras. We used no spatial inner product. The real vector inner product above is that of the quantum mode space. This does not prove a unique decomposition from timing data. Locality holds for the repeated step, with no such claim for its continuous Hamiltonian interpolation.

## 9. Two early delays fix a sharp lower bound at double the delay

Let $f(t)$ denote (1). Set $T=2\pi/\omega$ and $a=T/12$. Suppose both contrasts are at least 0.81 and
$$
 |f(-a)|,\ |f(a)|\le\varepsilon=0.01 .
$$
With $K=0.81^2$, $R=1-K$, $s=K/2-\varepsilon$, the **best possible guarantee** is

```math
 \boxed{\max\{|f(-2a)|,|f(2a)|\}\ge
 K\frac{\sqrt3}{2}-2s\sqrt{1-(s/R)^2}=0.3262434398\ldots .} \tag{8}
```

There is no condition on $f(0)$, the phase offset, any intermediate delay or the spectral bandwidth.

**Proof.** Put $c=\sqrt3/2$. The two endpoint angles both satisfy $`|\sin|\le(R+\varepsilon)/K<c`$. The gap between adjacent allowed components is greater than $\pi/3$, so the endpoints belong to the same one. Relabel a reader to center that component at zero. Put $X=k\cos\varphi$, $Y=k\sin\varphi$. Then $X^2+Y^2\ge K^2$ and
$$
 X\ge K\cos(\arcsin((R+\varepsilon)/K)-\pi/6)
 =c\sqrt{K^2-(R+\varepsilon)^2}+(R+\varepsilon)/2>0.655 .
$$

Write $d\nu=(u+iv)d\rho$, $\rho=|\nu|$ with mass at most $R$, and $q=a\lambda$. Let $`A=|\int u\sin q\,d\rho|`$ and $`B=|\int v\cos q\,d\rho|`$. These are the magnitudes of the residual odd and even parts at the endpoints. If $d=|f(a)+f(-a)|/2$ then $0\le d\le\varepsilon$ and the magnitude of the odd part of $f$ is at most $\varepsilon-d$. Hence
$$
 A\ge X/2-\varepsilon+d>0.3175,\qquad B+d\ge c|Y|.
$$
Let $`I=\int\sin^2 q\,d\rho`$. Cauchy–Schwarz gives
$$
 A^2\le I\int u^2d\rho,\qquad B^2\le(R-I)\int v^2d\rho.
$$
Thus $I/R\ge A^2/R^2>5/6$, so $5(R-I)\le I$. Since $u^2+v^2=1$, we have $IR\ge A^2+5B^2$. This uses the same allowance for both parts of the residual.

In particular $IR\ge s^2+2Y^2$. To see this, $A^2\ge(X/2-\varepsilon)^2+0.6d$ and $0.6d+5B^2\ge4(d+B)^2\ge3Y^2$ because $d\le0.01$. For $`X<K`$ the loss from replacing $K$ by $X$ in the first square is at most $(K^2-X^2)/4\le Y^2/4$. For $X\ge K$ there is no loss.

At double delay the odd residual is bounded by

```math
 \left|2\int u\sin q\cos q\,d\rho\right|\le 2\sqrt{I(R-I)}.
```

Set $J=s^2/R$, so $I\ge J+2Y^2/R$ and $J>5R/6$. The function $g(t)=\sqrt{t(R-t)}$ obeys $g(J)-g(I)\ge2(I-J)/3$ by taking the difference of squares, since $I+J-R\ge2R/3$ and $g(I)+g(J)\le R$. This more than covers any loss $c(K-X)\le Y^2$ in the odd code contribution, using $K+X>1$. Therefore the maximum in (8) is at least the absolute odd part, which is at least $cX-2g(I)\ge cK-2g(J)$.

**Attainment.** Use the two-mode version of section 5 with one auxiliary frequency $\lambda=\arcsin(s/R)/a$ and vectors $u=\sqrt K e_c+\sqrt R e_1$, $v=\sqrt K e_c-\sqrt R e_1$, where $e_1$ denotes the auxiliary mode. The four-dimensional spin model gives $f(t)=K\sin(\omega t)-R\sin(\lambda t)$. Both endpoint magnitudes are exactly 0.01, and both later magnitudes are the right side of (8). This construction realizes the bound for the two specified kick tests. It has no open interval of exact commutation.

**How to read $f$.** For projective binary readers with coherent local kicks available, compare the two operations $\exp(\pm i\pi A/4)$ on the lower code state. The difference of positive probabilities at the later $B$ reading is exactly $f(t)$ by expanding the unitaries using $A^2=1$. For negative delays interchange the earlier and later readers, using stationarity of $|0\rangle$ and reversing the sign. The ordering prescription assumes a shared zero of physical time. Each contrast can be lower bounded by two probabilities on controlled equatorial states separated by a phase of $\pi$. The kick trials start on the lower code state, not on those equatorial states.

Thus two small probability differences and two contrasts constrain a later **probability difference** in at least one direction. To reject the model one needs simultaneous lower bounds on both contrasts and upper bounds on both early and both late absolute responses. A single large response is consistent with many other explanations. [TwoDelays.lean](TwoDelays.lean) checks the real inequalities after the spectral reduction. No such observations are claimed.

**One finite sampling plan.** Fix the calibration phases in advance on separate trials. Use six independent pairs of binary settings, two contrast checks and four signed kick comparisons. With $n$ independent shots per setting, the difference of the two sample proportions in each pair has two-sided error probability at most $2e^{-n t^2}$ outside radius $t$, by the bounded independent sum inequality. Thus $t=\sqrt{\log(12/0.05)/n}$ covers all six differences with at least 95% confidence. For $n=250{,}000$ the radius is below 0.00469. A sufficient rejection pattern uses both measured contrasts above 0.81469, both early magnitudes below 0.00531 and both late magnitudes below 0.32155. These are sampling margins only. Changes in the prepared code, uncalibrated kicks, resets or a drift in the period require separate controls.

### 9.1. What the two readers must already share

Assume an actual split into two laboratories and that the lower code state is pure on the full pair, with the readers acting on opposite factors at zero delay. Let $p_{\max}$ be the largest **squared** Schmidt coefficient of this state. Above the $1/\sqrt2$ contrast threshold there is a sharp resource bound,
$$
 C=2\eta^2-1,\qquad
 p_{\max}\le \frac{1+\sqrt{1-C^2}}2 . \tag{9}
$$
At $\eta=0.81$ at least 0.02499 of the weight lies outside any one product vector. The entanglement entropy is at least 0.1686 bits. The **same two qubits** can attain (8) and (9).

**Proof.** In $|0\rangle$ the absolute connected correlation $|\langle AB\rangle-\langle A\rangle\langle B\rangle|$ is at least $C$. Indeed the centred vectors $(A-\langle A\rangle)|0\rangle$ and $(B-\langle B\rangle)|0\rangle$ have norm at most one and both have overlap of magnitude at least $\eta$ with $|1\rangle$. The remaining inner product has magnitude at most $1-\eta^2$.

Let $p_{ij}$ be the four probabilities of a simultaneous binary read on this state and put $M_{ij}=\sqrt{p_{ij}}$. For any normalized product vector, insert both local resolutions of the identity into its overlap with the state. Apply Cauchy–Schwarz to each pair of positive effects. The absolute overlap is bounded by $u^T M v$, where $u,v$ are the unit vectors of square roots of the local probabilities on the two factors of the product vector. Consequently $`p_{\max}\le\|M\|_{\rm op}^2`$. The absolute connected correlation is $4|p_{00}p_{11}-p_{01}p_{10}|$. Since $\sqrt{p_{00}p_{11}}+\sqrt{p_{01}p_{10}}\le1/2$, it is at most $2|\det M|$. The squared singular values sum to one and their product is at least $C^2/4$. This proves (9). The two-entry distribution given by the bound and its complement majorizes the Schmidt probabilities, giving the binary entropy lower bound.

This argument uses purity on the two laboratories, access on opposite factors and a common transition to a single orthogonal state. A large correlation in the bits by itself is compatible with classical shared randomness.

**A local two-qubit implementation.** Use the same $K,R,\lambda$ as in the equality example for (8). Set $\omega=1$ and choose $0\le\alpha\le\pi/4$ with $\sin(2\alpha)=2K-1$. In physical qubit notation the energy eigenvectors are

```math
 \begin{array}{c|l}
 0 & \cos\alpha\,|00\rangle+\sin\alpha\,|11\rangle\\
 1 & (|10\rangle+|01\rangle)/\sqrt2\\
 \lambda & (|10\rangle-|01\rangle)/\sqrt2\\
 1+\lambda & \sin\alpha\,|00\rangle-\cos\alpha\,|11\rangle .
 \end{array}
```

Take $A=X_1$ and $B=X_2$ as local Pauli flips. Their matrices in this energy basis are exactly those in [Onboard](Onboard.md) with the corresponding values of $\eta$ and $R$. Both contrasts are $(\cos\alpha+\sin\alpha)/\sqrt2=\sqrt K$. The vacuum has squared Schmidt weights $\cos^2\alpha,\sin^2\alpha$. This attains (9). The two amplitudes on the auxiliary excitation have opposite signs, giving precisely (8) at equality.

Writing $E=1+\lambda$, a single Hamiltonian for both delays is
$$
 H=\frac{E}{2}I-\frac{E\cos(2\alpha)}4(Z_1+Z_2)
  +\frac{1-\lambda-E\sin(2\alpha)}4 X_1X_2
  +\frac{1-\lambda+E\sin(2\alpha)}4 Y_1Y_2 .
$$
To implement a discrete test, use the same gate $U=e^{-iaH}$ once and twice. Change to the energy basis, apply the four diagonal phases, then undo the basis change. Use a local quarter turn of either sign on the first qubit and read the other qubit along $X$, then swap roles. Implementing each delay with independently fitted transformations would drop the common evolution assumption. A gate implementation tests the specified samples. It cannot certify the continuous evolution between them. The [calculation](ClockInterval.py) checks both the generator and the repeated step in the physical qubit basis.

### 9.2. Twelve circuits to reproduce the comparison

[Generator and local check](DelayCircuit.py) · [Expected probabilities](DelayCircuit.txt)

The included OpenQASM 3 files implement the gate test above. Use the same physical pair throughout. Qubit zero is the left factor in the displayed kets. The binary outcome **zero** is the positive read after the final basis change. Subtract the frequency of zero in the minus circuit from that in the plus circuit for each row.

| Setting | Plus | Minus | Ideal difference |
| --- | --- | --- | ---: |
| Contrast at first reader | [Plus](contrast_0_plus.qasm) | [Minus](contrast_0_minus.qasm) | 0.810000 |
| Contrast at second reader | [Plus](contrast_1_plus.qasm) | [Minus](contrast_1_minus.qasm) | 0.810000 |
| First to second after one step | [Plus](from_0_to_1_steps_1_plus.qasm) | [Minus](from_0_to_1_steps_1_minus.qasm) | 0.010000 |
| Second to first after one step | [Plus](from_1_to_0_steps_1_plus.qasm) | [Minus](from_1_to_0_steps_1_minus.qasm) | 0.010000 |
| First to second after two steps | [Plus](from_0_to_1_steps_2_plus.qasm) | [Minus](from_0_to_1_steps_2_minus.qasm) | 0.326243 |
| Second to first after two steps | [Plus](from_1_to_0_steps_2_plus.qasm) | [Minus](from_1_to_0_steps_2_minus.qasm) | 0.326243 |

Run `python -B DelayCircuit.py` in this directory to check the preparation, both powers of the unitary on every energy eigenvector and the output probabilities. To regenerate all twelve files choose a new output folder with `python -B DelayCircuit.py --write exported`. The study verifier compares that export byte for byte with the included circuits. No connection to a quantum service is required.

These settings target equality. The true values lie on the acceptance boundaries of the early conditions, so finite sampling at this point is a poor way to certify those conditions strictly. Use this example to check the implementation. A test seeking a statistically decisive failure would need clearance from the thresholds and independent validation of the code, operations and timing. Retain all raw outcomes and the actual circuit schedule. Interleave the settings across repeated blocks and check for drift, memory of earlier circuits, loss, compilation changes to the repeated step and unwanted paths for the sign. A match to a programmed two-qubit model is a test of that model and its implementation. It cannot establish the microscopic origin of spacetime.

## 10. What one interval tells us

At $2a=T/6$ with $T=2\pi/\omega$, the aligned pairwise ceiling is $\sqrt{2/3}$, about 0.8165. A finite stationary continuous apparatus with exact causal commutation cannot exceed 0.7072. A finite step apparatus can reach 0.8165 to the displayed precision. Resolving the ticks more and more finely while maintaining this exact performance requires more spectral phases and an unbounded read-energy scale. The contrast alone cannot distinguish a discrete world from a continuous one with high-frequency modes.

[ClockInterval.py](ClockInterval.py) checks the finite sums, applies the two reader products to every basis state in a small spin example, tests the recovered chain, and compares the finite-energy construction with the analytic lower bound. These are model calculations. The timing interval must be supplied by commutation or by an independent physical argument. Jointly reported bits alone cannot certify the local algebras, a unique propagation law or a spatial distance.
