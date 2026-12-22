[All studies](../../ORDER.md) · [Original source](../../collection/Material-Signal/Quantum.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A field can remember a sign that almost nobody can read

[Chapter guide](README.md) · [Einstein background](Einstein.md) · [Classical memory](Memory.md) · [Rational checks](../../collection/Material-Signal/quantum.py) · [Results](../../collection/Material-Signal/quantum.txt)

Does a disturbance get written into a second field without sending anything ahead of light? How reliably can a finite observer read it?

* **On this chapter's expanding background**, quantizing the two signal fields at first order leaves the late signed mean intact. But the specified initial state also leaves a common quantum fluctuation. Even many observers cannot average it away on one preparation. In the normalization $\hbar=1$ and for $|\lambda|\le1$, the limiting equal-prior accuracy from that common reading is below **50.000012%** using [Resolution §4](Resolution.md). Even changing the noise state, 99% accuracy from that reading requires an enormous initial momentum cost, quantified in §4.
* **In a separate flat-spacetime design**, the same type of positive local coupling can reliably transmit a sign. The single-bit error is below **0.004%** during a finite interval, including fluctuations produced by switching. The receiver reads the second field after the direct wave has passed. The amplitude and apparatus are much larger, the switch is prescribed and there is no gravitational backreaction in this example.

Both models have continuous spatial coordinates and no frequency cutoff. Both require a shared sign calibration as in [Memory §5](Memory.md). The numbers are theoretical. Neither calculation supplies a quantized metric, a model of how the devices were made or data on an actual receiver.

## 1. What is local and what is quantized?

For two real scalar fields $A,B$ in three space dimensions use the positive potential $`b\,\chi(A-B)^2/2`$. The sum $(A+B)/\sqrt2$ and difference $(A-B)/\sqrt2$ diagonalize the equations. Only the difference sees the added squared mass $2b\chi$. Both are exact linear equations for a given $\chi$ and metric.

Quantize the Cauchy data by canonical commutation relations. The real symmetric potential preserves the symplectic form. Commutators of the evolved fields have causal support. For instance iterate the retarded wave equation on a finite interval. Each term contains a chain of causal propagations joined by multiplications at the **same spacetime point**. Smooth bounded potential gives convergence on compact time intervals by the ordered integral estimate. Equivalently the principal operator is normally hyperbolic. Spacelike observables commute for every state. A Weyl kick in the source region leaves the entire distribution of each reading outside its future cone unchanged.

The switch is a function in the wave equation. There is no shared finite matrix connecting distant points in the interaction density. In the flat example it is external. In the expanding example it is set by the **background values** of the clock and rulers. The probe field is $B$. The final bit is an observable on the local algebra, with an optional instrument in §7. Coupling one quantum field locally to a probe field has established precedents, including the compact quadratic example of [Fewster and Verch](https://arxiv.org/abs/1810.06512).

## 2. The expanding solution and the surviving signal

Use the period-16 background, profiles and units of [Einstein §§1–4](Einstein.md). Let $V=16^3$, $H=1/5$, $h=H/\sqrt2$, $b=1/500$, and

```math
 a^2=\sinh(\mathrm{arsinh}\,1+2h\eta),\quad W=a''/a=h^2(1-a^{-4}),\quad
 T(\eta)=\int_0^\eta a^{-2}ds,\quad T_*=\log(1+\sqrt2)/(2h).
```

Here $\chi=c(T)w(x)$ with $w=1$ within $1/8$ of $y=(4,0,0)$ and zero beyond $1/4$. The pulse $c$ is supported between readings 2.10 and 2.23 and equals one from 2.13 to 2.20. The source $0\le f\le1$ equals one on the ball of radius $1/2$ about zero and vanishes outside radius one.

At background $A=B=0$ the first variations of their stress and forces on $T,X$ vanish. Metric and label variations multiply zero signal fields in the linearized equations. The signal variations are invariant under infinitesimal coordinate changes because their background values vanish identically. Thus these two fields are a decoupled sector of the quadratic action. Beyond that order, changes in energy, geometry and switching must be included again.

Prepare signs by translating the initial velocity of $A$ by $\pm\lambda f$, with zero field translation and no translation of $B$. This is the Weyl operation $\exp(\pm i\lambda A(f)/\hbar)$ at $a=1$. Both preparations start from the same noise state. For centered fluctuations the mean follows the classical first variation exactly. Write $U=a(A-B)$, so
$$
 (\partial_\eta^2-\Delta)U=(W-2ba^2\chi)U.
$$
The post-switch spatial average $`\bar B=V^{-1}\int B\,dx`$ solves $(a^2\bar B')'=0$. Its **limiting operator** is

```math
 Z=\bar B(0)+T_*\bar B'(0)
 +\frac bV\int_0^\infty (T_*-T(s))a^3(s)c(T(s))U(s,w)\,ds,
 \qquad U(s,w)=\int w(x)U(s,x)\,dx .
```

This integrates the average equation $(a^2\bar B')'=(b/V)a^3 cU(s,w)$. The spatial average is a calculation of the limit. Section 3 shows how it appears in late local readings.

Write $\langle Z\rangle=\pm\lambda R$. Here is a direct enclosure for $R$. The [interval checks](../../collection/Material-Signal/quantum.py) use positive series for the hyperbolic functions and the logarithm via twice the inverse hyperbolic tangent.

1. The switch lies in $3.5<\eta<4.5$, where $`3<a^2<2.1^2`$, $0\le W-2ba^2\chi<0.020$ and $`3.11<T_*<3.2`$. Indeed $(1-1/9)/50>2b(2.1)^2$. On $[3.95,4.05]$, $a>1.8$ and $c=1$. Before the switch $W\ge0$.
2. Write $S_t=\sin(t\sqrt{-\Delta})/\sqrt{-\Delta}$. Its spherical kernel is positive with integral $t$. There are no interfering torus images here. Retarded iteration bounds the positive normalized mean $\langle U\rangle/\lambda$ from below by $S_\eta f$. For $|x-y|\le1/8$ and $3.95\le\eta\le4.05$ this is at least $[1/4-(7/40)^2]/(4\cdot33/8)>0.013$ by the spherical cap of the inner source ball.
3. The upper profile $S_\eta\mathbf1_{|x|\le1}$ is bounded by one. For $\eta>1$ its positive values are $[1-(r-\eta)^2]/(4r)$ with $r=|x|$. For $\eta\le1$ use the total kernel mass $\eta$. The retarded integral operator costs at most $0.020(4.5)^2/2<0.21$ in supremum norm. Thus $`\|\langle U\rangle/\lambda\|_\infty<1.3`$. During the switch $S_\eta f\le0.1$ because a contributing radius satisfies $r\ge2.5$. Hence the normalized mean there is below $0.1+0.21(1.3)<0.38$.
4. For the lower bound integrate over the inner ball and central tenth of a time unit. For the upper bound use the entire switch, $`T_*-T<1.1`$ there and the outer ball. This gives

```math
 2.7\cdot10^{-11}<R<1.3\cdot10^{-7}.
```

The [classical analysis](Memory.md) also treats response beyond this linear sector.

The independent upper bound in [Resolution §4](Resolution.md) sharpens this to $R<10^{-8}$. Its $C_B$ is $R$ here and its limiting $M$ is our $Z$. Its $K=0$ example uses different nonzero-mode initial data. The next calculation uses a smooth past continuation and propagation of short-distance singularities as an independent check on the compact-operator derivation there.

## 3. A shared fluctuation and a local one

**Incoming state.** Use independent equal Gaussian states for the two rescaled fields $aA,aB$, with conjugate momentum their conformal derivative. The time-dependent canonical change follows by integrating a boundary term. Use normalized torus modes $V^{-1/2}e^{i\mathbf k\cdot x}$, $\mathbf k\in(2\pi/16)\mathbb Z^3$. Each zero mode starts at launch with uncorrelated coordinate and momentum of variance $\hbar/2$ each. For $k=|\mathbf k|>0$ use positive frequency modes $e^{-ik\eta}/\sqrt{2k}$ in an auxiliary static past through $\eta=-1$, then evolve by $u_k''+(k^2-\tilde W)u_k=0$. Set $\tilde W$ equal to $W$ multiplied by a smooth step from zero to one on $[-1,0]$ and equal to $W$ thereafter. This continuation defines initial data only. The zero mode can be assigned separately since it changes the two-point function by smooth terms.

These are Hadamard data, meaning that the short-distance singularities are the local vacuum ones. In the auxiliary past this follows from the flat torus vacuum singularity, unaffected by the choice of the single zero mode. The smooth wave potential propagates this property. In the free future the switched and unswitched covariances therefore differ by smooth kernels. This uses the propagation and microlocal characterization of Hadamard form for linear wave systems, see [Sahlmann and Verch](https://arxiv.org/abs/math-ph/0008029). On the common future region the commutators agree and the difference of two-point functions is symmetric, so its allowed wavefront set and the transposed one have empty intersection.

**A numerical bound without a frequency truncation.** For $k>0$ one has $k>3/8$ and
$$
 J_k=|u_k'|^2+(k^2-\tilde W)|u_k|^2,\qquad J_k'=-\tilde W' |u_k|^2 .
$$
On $[-1,0]$ the absolute variation of $\tilde W$ is below $0.08$ since $W$ increases from greater than $-0.04$ to zero. Thus $J_k(0)<3k$ by $0.08/[(3/8)^2-0.04]<1$. Free flat propagation of these launch data to any $0\le\eta\le4.5$ costs squared mode amplitude at most $J_k(0)/k^2<8$. For the zero mode use $(1+\eta^2)/2<13$. For any spatial test $v$, the free flat difference has vacuum standard deviation at most $`\sqrt{26\hbar}\|v\|_2`$. Reinserting $W-2ba^2\chi$ in the retarded equation costs the same factor below 0.21 as in §2 since $`\|S_t\|_{2\to2}\le t`$. Equivalently iterate backwards on test functions and sum their norms. This bounds the standard deviation of $U(\eta,v)$ by $`7\sqrt\hbar\|v\|_2`$.

Let $Z_0$ be the first two terms of $Z$ and $\Delta Z=Z-Z_0$. Since $`\|w\|_2\le\sqrt{\pi/48}<0.26`$,

```math
 \mathrm{sd}(\Delta Z)<10^{-5}\sqrt\hbar,\qquad
 Z_0=\frac{(1-HT_*)q+T_*p}{\sqrt V},\qquad
 0.034\sqrt\hbar < \mathrm{sd}(Z) <0.038\sqrt\hbar .
```

Here $q,p$ are the initial normalized zero coordinate of $aB$ and its derivative. The last bound uses the triangle inequality in both directions. No assumption of independent added noise is required.

**What a local observer sees.** Once the switch is off, every nonzero momentum again has the free rescaled equation. Its energy $J_k$ is nonincreasing and controls the mode and derivative because $k^2-W>0$. The unscaled field has a further factor $1/a$. For any fixed smooth comoving smear of integral one, the reading of $B$ tends in mean square to $Z$. For the free part this follows by summing the energy bounds against rapidly decaying smearing coefficients. For the switch correction the smooth Cauchy covariance kernels on the compact torus have rapidly decreasing double Fourier coefficients. Propagation of these coefficients is bounded up to powers of $k$ by the same energy estimates. Their nonzero-mode contributions therefore decay uniformly, including the mixed terms with the constant mode. The same argument applies to the smooth classical mean.

A fixed comoving smear grows in physical size. Take instead a fixed smooth real physical aperture $u$ of compact support and integral one. Smear with the periodized $a^3u(a(x-y))$ in comoving coordinates. At late times the smooth corrections have the same limit as before, but the high frequencies of the free vacuum now matter. Uniformly for $\eta\ge0$ one has $J_k/k=1+O(k^{-2})$ at large $k$ by the finite total variation of $\tilde W$. The conserved Wronskian gives $|u_k'||u_k|\ge1/2$, hence $2k|u_k|^2=1+O(k^{-1})$ by solving the resulting quadratic inequality. The nonzero-mode variance tends to

```math
 \lim_{\eta\to\infty}\frac{\hbar}{Va^2}
 \sum_{\mathbf k\ne0}|\widehat u(\mathbf k/a)|^2|u_k(\eta)|^2
 =\frac{\hbar}{2(2\pi)^3}\int\frac{|\widehat u(\mathbf p)|^2}{|\mathbf p|}\,d^3p
 =v_u .
```

This is a Riemann sum with Fourier exponential $e^{-i\mathbf p\cdot x}$. Modes with $`0<k/a<\delta`$ cost at most a constant times $\delta^2$ by lattice shell counting. Above a large radius the rapid decay is uniform. For different fixed comoving centres a nonconstant factor $e^{i\mathbf k\cdot(y-y')}$ makes the cross sum tend to zero. After smooth truncation to an annulus, shift the lattice by one step along a direction with phase different from one. The difference of the smooth weights costs $O(1/a)$ in the normalized sum.

Thus a finite set of distinct observers at equal late time has the limiting **joint distribution**
$$
 Y_j=Z+N_j,\qquad N_j\sim{\cal N}(0,v_{u_j}),
$$
with independent local noises independent of the common Gaussian $Z$. This follows from the covariance limit for commuting Gaussian readings. For equal apertures and $n$ observers the average has variance $`\mathrm{Var}\,Z+v_u/n`$. Sending $n$ to infinity **after** this limit leaves the shared fluctuation. Collecting results from separated observers would require actual communication. Even granting that communication for free cannot improve on direct access to $Z$ in this statistical model.

## 4. The cost of reading the surviving sign

For equal prior odds the best success from $Z$ in the stated Gaussian state is $`\Phi(|\lambda R|/\mathrm{sd}\,Z)`$, with $\Phi$ the standard normal cumulative distribution. Using $\Phi(x)\le1/2+x/\sqrt{2\pi}$ for $x\ge0$, this is below **0.5000016** at $\hbar=1$ and $|\lambda|\le1$. The calculation addresses the limiting record, not every earlier observable or repeated independent preparations.

Can changing the preparation remove the bound? Keep the same two opposite signal translations but allow any common initial state, including correlations and squeezing. Let $\Pi=p-Hq$ be the normalized physical zero-mode velocity of $B$ at launch. Then
$$
 [Z,\Pi]=i\hbar C,\qquad C>0.0156.
$$
The $Z_0$ coefficient is exactly $1/\sqrt V=1/64$. For the correction use the commutator inequality $|\langle[\Delta Z,\Pi]\rangle|\le2\mathrm{sd}(\Delta Z)\mathrm{sd}(\Pi)$ in the reference state above, where $`\mathrm{sd}\,\Pi<\sqrt\hbar`$. The commutator is a number by linearity, so this determines a bound independent of the state subsequently tested.

The two laws of $Z$ differ only by a shift $2\lambda R$. This shift could equally be made by the unitary generated by $\Pi$ with parameter $2\lambda R/C$. For a purification the norm change is at most $2|\lambda| R\sqrt{\langle\Pi^2\rangle}/(\hbar C)$ by the spectral theorem. Total variation distance of the resulting readings is no larger. The preparation of the sign on $A$ does not change $\Pi$. Thus **any decision based solely on $Z$** satisfies
$$
 P_{\rm correct}\le\frac12+
 \frac{|\lambda|R}{\hbar C}\sqrt{2E_\Pi},\qquad E_\Pi=\tfrac12\langle\Pi^2\rangle .
$$
Achieving 99% requires $`E_\Pi>1.7\cdot10^9\,\hbar^2/\lambda^2`$. As a scale comparison, allowing that single initial momentum as much as the entire $12288$ classical launch energy of [Einstein §2](Einstein.md) still gives $P_{\rm correct}<0.5014$ at $\hbar=1$, $|\lambda|\le1$. This is a comparison of normalized scales. It does not identify an independently adjustable quantum budget in the gravitational constraints. A huge squeezed preparation would itself change the background. The $\hbar$ dependence matters, and no measured correspondence between these units and a physical apparatus has been supplied.

**Combining the two estimates.** The sharper upper bound from [Resolution §4](Resolution.md) applies unchanged to these signal translations. It uses $3.75<\eta<4.25$ on the switch and $S_\eta f\le1/15$ there. Each source copy contributes at most $h^2/6$ to the first correction from $W$, by the two-cone formula in [Memory §3](Memory.md). At most one copy contributes at any point up to this time. The remaining iterates multiply the bound by at most $\cosh(4.25h)$. Thus $R<10^{-8}$ independently of the initial noise state. Substitution gives **$E_\Pi>2.9\cdot10^{11}\hbar^2/\lambda^2$ for 99% success**, and $P_{\rm correct}<0.500101$ for $E_\Pi\le12288$, $\hbar=1$ and $|\lambda|\le1$. For the reference Gaussian state at those units and amplitudes $P_{\rm correct}<0.50000012$.

## 5. A flat-space counterexample to a general noise prohibition

Here is a separate finite-duration design in Minkowski space with $c=\hbar=1$. Start from two massless vacua with the same quadratic coupling, now $g=1/4$ in place of $b$. Translate the velocity of $A$ by $\pm\lambda u$ with $\lambda=2250$ and $u=3\mathbf1_{|x|\le1}/(4\pi)$. Read $B$ using this density translated to $y=(12,0,0)$. This discontinuous smearing is a limit of smooth densities with finite vacuum variance and finite kick energy.

Set $\chi=h(t)w(x)$ in this example. Take $w$ smooth between zero and one, equal to one within radius 9 of $y$ and zero outside radius 10. Centre at $9.5$ the convolution of a height-one box of width $4/5$, a normalized uniform density of width $3/16$ and a normalized even smooth unimodal bump of width $1/80$. For example rescale $\exp[-1/(1-s^2)]$ on $|s|<1$, zero elsewhere. The resulting $h$ is supported in $[9,10]$, with $0\le h\le1$, $\int h=H_1=4/5$, $\int|h'|=2$, $\sup|h'|\le16/3$ and $\int|h''|\le64/3$. Differentiate the two box factors to check the bounds. The pulse is symmetric and unimodal.

**Strict onset and a plateau.** Every reading in the receiver ball at $0\le t<10$ is independent of the choice of sign by finite propagation. This includes the active switch. Now consider $16\le t\le17$. Its backward cone intersects the switch within radius $1+17-9=9$ of $y$. The local readings, including their covariance, agree exactly with those for a spatially uniform coefficient $h$. The actual action is compact in spacetime. This uniform comparison cannot be used for the total energy.

For $a,b>0$ in this paragraph, convolution of two free sine kernels gives

```math
 (S_aS_b)(r)=\frac{\mathbf1_{|a-b|<r<a+b}}{8\pi r},
```

by angular integration over two spheres. Iterate the retarded equation of $A-B$ and then that of $B$. For ordered interaction times $`9<s_1<\cdots<s_n<10`$ the first and last free propagators are $S_{s_1},S_{t-s_n}$. Intermediate propagators have total range $\Delta=s_n-s_1<1$. They commute as spatial convolutions in the uniform comparison. Source and receiver points have separations in $[10,14]$. Even allowing intermediate shifts, the lower cutoff $|s_1+s_n-t|\le4$ is inactive and the upper cutoff $t-\Delta$ is above $14+\Delta$. Hence the two exterior kernels give $1/(8\pi r)$ throughout the needed region. Other shells multiply this by $\prod_{i=1}^{n-1}(s_{i+1}-s_i)$ by the spherical mean identity for the harmonic Coulomb kernel away from zero. Averaging over the two balls gives the same kernel at distance 12.

Summing the absolutely convergent Volterra series gives an exactly constant signed mean on the interval:

```math
 \langle B(t,u_y)\rangle=\pm\frac{\lambda g}{8\pi\cdot12}\int_9^{10} h(s)q(s)\,ds,\qquad
 q''=-2ghq,\quad q(9)=1,\quad q'(9)=0 .
```

Up to a hypothetical first zero, $q\le1$ and $q\ge1-g>0$ by integration. Thus there is no zero. Writing $G(v)=\int_9^v h(s)ds$,

```math
 \int h q\ge H_1-2g\int_9^{10}G(v)(H_1-G(v))\,dv
 \ge H_1-2gH_1^2/4=0.72.
```

The magnitude exceeds $4/3$. The direct free wave has already passed by $t>14$. The second field carries the record. This shows a finite read window, with no assertion of permanent retention in flat space.

**Exact covariance including particle creation.** The uniform comparison gives a mode $q_k(t)$ for the normalized difference field,
$$
 q_k(t)=e^{-ikt}-2g\int_9^t\frac{\sin k(t-s)}{k}h(s)q_k(s)ds.
$$
Over the switch $\sup|q_k|\le1/(1-g)=4/3$. Through $t=17$ then $|q_k-e^{-ikt}|\le\alpha\min(8,1/k)$, $\alpha=2gH_1/(1-g)=8/15$. The sum channel is free and independent, giving

```math
 V_B=\frac1{8\pi^2}\int_0^\infty k|\widehat u(k)|^2[1+|q_k(t)|^2]\,dk .
```

Use $\int k|\widehat u|^2=9/4$ from the equal-time ball integral in [Silence §4](../Clock-Network/Silence.md) and $\int|\widehat u|^2=3\pi/5$ by one-dimensional Parseval on the marginal $`3(1-s^2)_+/4`$. Split the integral for $k\min(8,1/k)^2$ at $1/8,1$ and use $|\widehat u|\le1$. This yields

```math
 \frac9{32\pi^2}\le V_B\le
 \frac{9/4+\alpha\,3\pi/5+(\alpha^2/2)(1/2+\log 8+3\pi/5)}{4\pi^2}<0.099 .
```

## 6. Energy of the compact quantum switch

**Classical displacement.** The incoming excess energy is $E_0=3\lambda^2/(8\pi)<605000$. During switching the classical energy including the potential changes at rate $g h'\int w M^2$ with $M$ denoting the mean of $(A-B)/\sqrt2$. For $s>1$, $`S_su=3[1-(r-s)^2]_+/(16\pi r)`$ has squared norm $3/(20\pi)$. The fraction of any shell centred at zero inside the switch ball of radius 10 is at most $(1-\sqrt{44}/12)/2<9/40$ by the cosine law. The retarded equation for $\sqrt w M$ costs at most $g$ in the time supremum of spatial $L^2$ norms over the unit window since the forcing involves $2g\sqrt w S_{t-s}\sqrt w$ with operator norm at most $2g(t-s)$. Each sign of $h'$ has integrated magnitude one. Consequently the absolute energy change never exceeds

```math
 g(1-g)^{-2}(\lambda^2/2)(9/40)\,3/(20\pi)=E_0/50 .
```

**Quantum fluctuations.** A finite local covariance alone would not bound the total energy of the outgoing field. Write $\psi_{\mathbf p}$ for the difference-channel solution from a unit plane wave $e^{i\mathbf p\cdot x-ipt}$, $p=|\mathbf p|$. Put $F_{\mathbf p}=e^{ipt}\psi_{\mathbf p}$. On the switch, with the lower integration limit moved to the past using the zero extension of $h$,

```math
 F_{\mathbf p}(t)=e^{i\mathbf p\cdot x}-2g\int_0^\infty
 e^{ipv} S_v [h(t-v)wF_{\mathbf p}(t-v)]\,dv .
```

Bounds $f_j$ on $`\|\partial_t^j F_{\mathbf p}\|_\infty`$ uniform in incoming momentum are
$$
 f_0=(1-g)^{-1},\qquad f_1=\frac{2g}{1-g}2f_0,\qquad
 f_2=\frac{2g}{1-g}\left(\frac{64}{3}f_0+4f_1\right).
$$
Differentiate at fixed gap $v$, keeping the term with all derivatives on $F$ on the left in the norm estimate. It costs at most $g$, since the propagator has mass $v$ and $v\le1$. The other terms use the derivative integrals of $h$.

Write $K_0=\sqrt{-\Delta}$, $\mathcal V=4\pi10^3/3$. At switch end the negative-frequency residual

```math
 R_{\mathbf p}=(K_0-i\partial_t)\psi_{\mathbf p}(10)
 =i\,2g\int_9^{10}e^{iK_0(10-s)}e^{-ips}h(s)wF_{\mathbf p}(s)\,ds
```

is bounded in spatial $L^2$ by

```math
 \|R_{\mathbf p}\|_2\le 2g\sqrt{\mathcal V}\min(L_0,L_2/p^2),\quad
 L_0=H_1f_0,\quad L_2=H_1f_2+4f_1+(64/3)f_0 .
```

For the second bound integrate twice by parts against $e^{-i(K_0+p)s}$ using the spectral calculus. Endpoints and first derivatives vanish. Negative frequencies are extracted by dividing the residual by $2\sqrt{p(2\pi)^3}$ for the energy norm, with an additional $K_0^{-1/2}$ for the particle number norm. This follows from the incoming normalization $1/\sqrt{2p(2\pi)^3}$ and the outgoing negative-frequency decomposition. The spontaneous energy in the incoming vacuum is

```math
 E_{\rm sp}=\int\frac{\|R_{\mathbf p}\|_2^2}{4p(2\pi)^3}\,d^3p
 \le\frac{g^2\mathcal V}{2\pi^2}L_0 L_2<780 ,
```

using $\int_0^\infty p\min(L_0^2,L_2^2/p^4)dp=L_0 L_2$. It is strictly positive. For $p,k\le1/200$ the outgoing Fourier integral at momentum $\mathbf k$ differs from its constant-phase value after centering by at most $f_0-1+11(p+k)<1/2$ of that value. Here $`\|F_{\mathbf p}-e^{i\mathbf p\cdot x}\|_\infty\le gf_0=f_0-1`$. The lower bound on the pair amplitude is $g H_1(4\pi9^3/3)/(2(2\pi)^3\sqrt{pk})$. Integrating $k$ times its square over the two small momentum balls gives $E_{\rm sp}>10^{-10}$.

**While the switch acts.** At $9\le\tau\le10$ measure excitation energy above the vacuum of the frozen positive operator $K=\sqrt{-\Delta+2gh(\tau)w}$. This specifies a reference for energy at that time. Use $R_{\mathbf p}(\tau)=(K-i\partial_t)\psi_{\mathbf p}(\tau)$. For clarity take time zero at switch start in the following calculation. Put

```math
 D(s)=(h(s)-h(\tau))wF_{\mathbf p}(s),\quad
 R_{\mathbf p}(\tau)
 =2g\,e^{iK\tau}(K+p)^{-1}\int_0^\tau e^{-i(K+p)s}D'(s)\,ds .
```

To obtain this identity, write the driven equation relative to $K$. Its initial residual is $2gh(\tau)(K+p)^{-1}we^{i\mathbf p\cdot x}$ since $(K+p)(K-p)$ on the incoming plane wave gives $2gh(\tau)w$. Rigorously apply the identity to smooth wave packets away from zero frequency by integrating $e^{-vK}(K^2-K_0^2)e^{-vK_0}$ over $v\ge0$. Differentiating $e^{-vK}(K-K_0)e^{-vK_0}$ proves this integral equals $K-K_0$ on those packets. One integration by parts in the driven residual against $e^{-i(K+p)s}$ cancels the entire initial term. The upper endpoint uses $D(\tau)=0$.

For $z$ supported inside the switch ball,

```math
 \|K^{-1}z\|_2^2\le\langle z,(-\Delta)^{-1}z\rangle\le50\|z\|_2^2 .
```

Use resolvent order then take the zero-mass limit. The second bound is the maximum integral of the Newtonian kernel over a radius-10 ball. Consequently the previous residual estimate works with
$$
 L_0'=\sqrt{50}(2f_0+f_1),\qquad
 L_2'=(16/3)f_0+(64/3)f_0+4f_1+f_2 .
$$
For $L_2'$ integrate once more, using $D'(0)=0$, $|h'(\tau)|\le16/3$ and $|h(s)-h(\tau)|\le1$. The same energy integration now gives a bound below 29000 at every switch time.

**Fock-space check.** For $p\ge1$, the twice-integrated bound still works in the number norm since $`\|K^{-1/2}z\|\le50^{1/4}\|z\|`$ on the compact sources. For $`0<p<1`$ use $`\|K^{-1/2}(K+p)^{-1}z\|\le\|K^{-1}z\|/(2\sqrt p)`$ in the once-integrated formula. Its square is integrable against $`p\,dp`$ at zero. Thus the pair block is Hilbert–Schmidt. The symplectic evolution extends boundedly to the one-particle phase spaces. Indeed $-\Delta\le K^2\le(1+800g)(-\Delta)$ in forms by the three-dimensional Hardy inequality, since $w\le100/|x-y|^2$. Taking powers and duals gives equivalent phase norms. The local mass term is bounded from homogeneous $H^{1/2}$ to homogeneous $H^{-1/2}$ by the same local inverse estimate, or the embedding into $L^3$ and Hölder. Finite-time variation of constants in either direction gives the bounded isomorphism. The [Shale criterion, theorem 24](https://users.fuw.edu.pl/~derezins/derezinski.pdf#page=30) therefore gives unitary implementation between the corresponding Fock spaces.

These are excitation energies, with a time-dependent vacuum reference during switching and the original free vacuum before and after. No claim about a unique absolute vacuum energy or the full renormalized stress tensor follows. The incoming coherent energy and its classical change add to the spontaneous contribution since the latter is centered.

## 7. Reading the flat-space bit at finite resolution

Choose one time in $[16,17]$. Write $X=B(t,u_y)$ and take a Gaussian instrument of width $s=1/10$ with Kraus density

```math
 M_z=(2\pi s^2)^{-1/4}\exp[-(z-X)^2/(4s^2)],\qquad \int M_z^*M_z\,dz=I .
```

Keep only the sign of $z$. The two effects integrate $`M_z^* M_z`$ over the respective half-lines. The spectral theorem gives the exact outcome law, Gaussian of the mean in §5 and variance $V_B+s^2<1/9$. The distance from the wrong half-line exceeds four standard deviations. With either message the probability of error satisfies

```math
 P_{\rm error}<\Phi(-4)<e^{-8}/(4\sqrt{2\pi})<1/25000 .
```

The averaged instrument multiplies the $X$-basis density kernel by $\exp[-(x-x')^2/(8s^2)]$. Equivalently it applies random Weyl kicks $e^{i\alpha X}$ with $`\mathrm{Var}\,\alpha=1/(4s^2)`$ and zero mean. These add momentum $\alpha u_y$ to $B$. After switching, the increase in mean field energy is

```math
 \frac{\|u_y\|_2^2}{8s^2}=\frac{3}{32\pi s^2}<3 .
```

The instrument is supported on the receiver ball. A distributed alternative uses a finite partition of the ball, local weights $u_i$ obtained by restricting the density to each cell and independent instruments of widths $s_i$ with $\sum_i s_i^2=s^2$. Adding their results in a common causal future gives the same statistic because the cell fields commute. The energy increase is then $`\sum_i\|u_i\|_2^2/(8s_i^2)`$, finite for positive widths and larger than the single-instrument cost. There is no instant collection across a distance. These costs cover the field disturbance, leaving the hardware, switching source and comparison process outside the calculation.

**Many receivers on one launch.** For any integer $m\ge1$, divide a cube of side one centred at $y$ into $m^3$ equal cubes. In each place a ball of radius $\rho=1/(3m)$ centred on its cube. Use normalized ball averages, each with width $s=0.1/\rho$, and set
$$
 L=\sqrt{1+3\log(m)/8},\qquad \lambda=2500L/\rho .
$$
All balls are disjoint and inside the original receiver ball. The mean formula stays valid with 12 replaced by each centre's distance, at most 13. Its magnitude exceeds $4L/(3\rho)$. The variance bound becomes $0.099/\rho^2$ as an upper bound by the change of variable $k\mapsto \rho k$ in §5, since $\min(8,\rho/k)\le\min(8,1/k)$. An error anywhere has probability at most
$$
 m^3\frac{e^{-8L^2}}{4L\sqrt{2\pi}}<1/25000
$$
by the union bound, with no independence assumption on the fields. Source energy scales as $O(m^2(1+\log m))$. The summed disturbance of the single-ball instruments is less than $3m^3/\rho$. This distributes a chosen classical sign. It supplies no procedure for copying an unknown quantum state.

The two designs answer different questions. A sign can be stored in a permanent mean and remain extremely hard to read. A sufficiently strong local signal can also be readable by many receivers during a finite interval. Neither fact selects a physical law, proves that such receivers form spontaneously or establishes a reliable quantum record in self-consistent quantum gravity.

