# Can the crossing detector switch without knowing the size of space?

**R48 · A local density candidate and a test of its calibration**  
[Arithmetic and phase check](check.py) · [Results](results.txt)

**In the homogeneous model, yes.** The energy density of the oscillating field already in R47 can supply the switch signal and the pulse amplitude. The signal can be very precise while curvature inferred by differentiating the smooth fit is badly wrong. A second problem is easy to miss. A calibration error below one part in a billion can remove the first pulse from the experiment. Leaving a little room at both ends restores the result for constant calibration errors of about 30 parts per million.

This replaces the **timing input** of the Hamiltonian. The operators performing the gates still act on global states. A local density in the classical theory and a spectral function of a homogeneous quantum mode do not establish a local quantum interaction.

## What the geometry alone permits

Write a flat FLRW metric as $-d\tau^2+a(\tau)^2d\mathbf x^2$. Several restrictions follow directly.

* The substitution $(a,\mathbf x)\mapsto(\lambda a,\mathbf x/\lambda)$ changes the scale convention. Changing the period of a flat torus while keeping $a(\tau)$ fixed changes its physical volume. Open sets small enough to avoid winding have identical metrics and all identical curvature jets in either torus and its Euclidean covering space. A local metric rule cannot recover that volume in general. The same argument works for a finite causal experiment if the copies are farther apart than the region accessible during it.
* Even the relative scale $a(\tau_0)/a(\tau)$ needs a reference. Two expanding histories can agree on the entire past of a reading and differ by a smooth positive bump of $H$ later, before $\tau_0$. Their scale ratios at the reading differ by the exponential of the bump integral. Alternatively, on a flat de Sitter patch, time translation combined with a spatial rescaling is a local isometry preserving the comoving congruence. Different epochs have the same local geometry and different scale relative to a chosen epoch.
* With a specified expanding congruence $u$, integrating $\nabla_\mu u^\mu/3$ along a comoving line gives $\log(a/a_{\rm start})$. This uses local history and a stored anchor. In a fixed model an injective local scalar with known calibration can also identify an epoch. Neither case establishes an absolute topological volume.

These examples make a distinction used in [Canepa, Dappiaggi and Khavkine's local characterization of FLRW geometries](https://arxiv.org/abs/1704.05542). They leave the topology and reference of a particular universe open.

## The oscillating source gives a stronger estimate than a fit to expansion

We reproduce the needed R47 inputs and estimates here. On the short interval $-\log2\le\alpha\le0$ put $y=e^{-\alpha}$, $V=V_0/y^3$, $K>0$, $s=18$, $P=10^{90}=12KV_0\sqrt C$, $E=P^2$, $r=10^{-54}$, $\mu=P/(r y^3)$, $C=0.00034124$, $A_0=0.00080594$. In the common angle $\phi$ define
$$
 p=-i\partial_\phi,\quad A=p^2+2\mu^2(1-\cos\phi),\quad
 R_b^2=A+D+1/s,\quad D=(A_0/C)E/y^6 .
$$
The unperturbed packet $\psi_y$ evolves by $i\partial_\alpha\psi=R_b\psi$ on the angle circle with the positive root. Set $`U_*=12 K C/r^2`$. At $y=1$ use the normalized state

```math
 \psi_1(\phi)\ \propto\ e^{iP\phi}\cos^4(\pi\phi/(2\sigma))\,{\bf1}_{|\phi|<\sigma},
 \qquad \sigma=10^{-64}.
```

Propagate this state backwards to prepare the input. Its value at $y=2$ is the initial state of the test. Define

```math
 X=\frac{A}{(12KV)^2 C}=\frac{y^6 A}{E},\qquad
 H_\phi=\sqrt{A_0+CX},\qquad
 H_b=\frac{R_b}{12KV},\qquad H_*=\sqrt{A_0+C y^3}.
```

In particular $H_b^2=H_\phi^2+C y^6/(sE)$. At a given slice all are functions of the same self-adjoint operator. No commutation between different slices is needed.

**Keep the initial centered square.** Write $M_k(y)=y^{3k}\langle A^k\rangle/E^k$. The corrected moments derived in the appendix differ from $\langle A^k\rangle$ by at most $72 E^k r y^3$ and their differential residuals from growth at rate $3k$ are at most $7000 E^k r y^3$. Integration gives
$$
 |M_k(y)-M_k(1)|\le B_k
 =72r(1+2^{3k+3})+\frac{7000 r}{3k+3}2^{3k+3}.
$$
At the initial packet today $`\|(A/E-1)\psi_1\|\le 2\cdot10^{-20}`$. Keep its square intact in $M_2(1)-2M_1(1)+1$. By $B_2+2B_1<6\cdot10^{-49}$,

```math
 \boxed{\displaystyle \|(X/y^3-1)\psi_y\|^2
 = M_2(y)-2M_1(y)+1
 \le(2\cdot10^{-20})^2+B_2+2B_1<\delta^2,\quad
 \delta=2.1\cdot10^{-20}.}
```

This sharper short-interval estimate uses the same assumptions. Separate bounds on each raw moment at the initial time would lose the cancellation.

**A curvature trigger fails a direct check.** If one builds an effective flat metric with expansion squared $F=\langle H_b^2\rangle$, its Ricci scalar in the convention $6(2H^2+\dot H)$ is $12F+3F'$ with prime denoting $d/d\alpha$. Since $R_b$ and $H_b^2$ commute at the slice, the derivative of the expectation comes only from the explicit derivative,
$$
 F'=-6 C y^6(\langle p^2\rangle+1/s)/E .
$$
The potential term cancels. At $y=1$ the packet satisfies $`\|(p^2/E-1)\psi_1\|<10^{-23}`$. The smooth surrogate has $`(H_*^2)'=-3C`$ there. The two Ricci scalars therefore differ by $-9C$ with error below $3\cdot10^{-19}C$. This comparison concerns that choice of effective metric. It does not assign a spacetime curvature operator to the reduced theory. In general small uniform errors in $H$ give no derivative estimate, as is also seen by adding a small high-frequency sinusoid to $H(\alpha)$.

## A possible local signal

In the homogeneous free sector the common field contributes

```math
 \rho_\phi=6KC X=\frac{p^2}{24 K V^2}+U_*(1-\cos\phi).
```

Its classical expression is the local scalar $`-6K\nabla_\mu\phi\nabla^\mu\phi+U_*(1-\cos\phi)`$ for a homogeneous field with signature $(-+++)$. Equivalently start from the first order scalar Lagrangian

```math
 -J^\mu\nabla_\mu\phi+J_\mu J^\mu/(24K)-U_*(1-\cos\phi).
```

In the free theory $J_\mu=12K\nabla_\mu\phi$. In comoving proper time the conjugate momentum is $-V J^0$. Thus $`-J_\mu J^\mu/(24K)+U_*(1-\cos\phi)`$ gives the same density. With interactions we define the input in terms of the **bare canonical density**. Adding a velocity-dependent term and retaining the free velocity-momentum law would require a further check. Beyond homogeneity this scalar need not equal the energy measured by a detector moving relative to the field.

The use of matter as a reference has precedents including [Brown and Kuchař](https://arxiv.org/abs/gr-qc/9409001). The classical scaling of rapidly oscillating scalar matter was studied by [Turner](https://doi.org/10.1103/PhysRevD.28.1243). Here the source is the existing quantum mode with a prepared packet. A material signal from that mode spares the switch a direct volume input.

Choose a reference density $\rho_{\rm ref}=6KC e^{3u}$, with $u$ a **constant** calibration offset. Define the signal and amplitude by
$$
 \beta=-\tfrac13\log(\rho_\phi/\rho_{\rm ref}),\qquad
 H_\phi=\sqrt{A_0+\rho_\phi/(6K)} .
$$
The operator $A$ is strictly positive in this sector. The laboratory rule uses these two quantities, the density thresholds below, and the assumed gate operators. It never reads $\alpha$, its derivative, a prerecorded time history, or the desired phase. The thresholds are engineered from a density calibration and the matter scaling. In a universe with another density history they could occur at different epochs or fail altogether. The choice of the probe momentum to obtain near-inversion still uses the fitted expansion.

## The pulse law and its error

In R47 level order $B,C,A$ the proper energy is $`M_d=k y\,\mathrm{diag}(1+2y^2,9,3y^2)`$, $k=N^2\sqrt C/(2sP)<0.156$ and $N=17393\cdot10^{42}$. Write $U_j$ in order for the Hadamard on $B,C$, swap of $C,A$, Hadamard on $B,A$ and flip of a blank tag conditional on $A$, with identity on unused states. Each $\Pi_j=(I-U_j)/2$ is a projection with $\exp(-i\pi\Pi_j)=U_j$.

Prepare $B$ with the tag blank. In the instantaneous comparison a Hadamard gives the equal superposition of $B,C$. The exchange routes $C$ to $A$. The final Hadamard sends half the difference of the path phase factors to $A$, giving tag probability $\sin^2(\Phi/2)$ at phase difference $\Phi$.

Let $a=-\log2$, $b=-\log\sqrt3$, $w=10^{-10}$ and let $g$ be a margin. Choose disjoint signal intervals, using half-open endpoints,
$$
 I_1=[a+g,a+g+w),\quad I_2=[b-w/2,b+w/2),\quad
 I_3=[-g-2w,-g-w),\quad I_4=[-g-w,-g).
$$
Put the following positive drive inside the **same** root as the background,

```math
 M=M_d+\frac{\pi}{w}H_\phi\sum_j{\bf1}_{I_j}(\beta)\Pi_j,\qquad
 R=\sqrt{R_b^2+24KV M}.
```

The multiplier of the projectors is bounded on the signal windows, even though $A$ is unbounded. Functions of $A$ act on the common mode and the matrices act on the probe. Their product is defined by the instantaneous spectral decomposition of $A$. With $0\le g\le10^{-5}$, $|u|\le10^{-5}$, each window has $X\le8e^{3\cdot10^{-5}}$ and $H_\phi<0.060$ on its support. Hence $`\|M\|<2\cdot10^9`$. The spectral projections are strongly measurable in $\alpha$ by bounded pointwise approximation of their indicators with continuous functions and strong resolvent continuity of $A$. The difference $R-R_b$ is a bounded measurable perturbation, so the interaction picture integral defines the propagator.

Use as a **comparison** the generator

```math
 R_{\rm cmp}=R_b+M_d/H_*+\frac{\pi}{w}\sum_j{\bf1}_{I_j}(\alpha+u)\Pi_j .
```

It evolves a product $\psi_y\otimes v_y$ and is used only in the proof. The following estimates bound the time integral of the generator difference on that product, sufficient for the output norm difference by variation of constants.

1. At each background spectral value diagonalize the entire positive $M$. For eigenvalue $m$ the increment of the root is $(m/H_b)2/(1+\sqrt{1+24KV m/R_b^2})$. The relative correction to $m/H_b$ is at most $24KV m/(4R_b^2)<10^{-78}/4$ since $H_b>0.028$ and $`12KV=P/(\sqrt C\,y^3)`$. This argument needs no commutation of $M_d$ and the gates.
2. The density bound gives $`\|(H_b^{-1}-H_*^{-1})\psi_y\|\le(\delta+8/E)/0.028`$ by rationalizing the inverse using $H_b\ge\sqrt{A_0}$ and $`Cy^3/H_*^2\le1`$. For the pulse amplitude $0\le1-H_\phi/H_b\le64C/(s E A_0)<2\cdot10^{-180}$. Since the total interval has length below one, the first two steps together cost less than $3\cdot10^{-18}$.
3. For an edge $c$ in the signal variable set $d=|\alpha+u-c|<0.71$. A discrepancy between sides of that edge requires $|X/y^3-1|\ge1-e^{-3d}\ge d$. The last inequality follows from concavity and the endpoint values. By the spectral theorem, the norm of the discrepancy on $\psi_y$ is at most $\min(1,\delta/d)$, taken as one at $d=0$. Integrating on both sides of a single edge gives at most $2\delta(1+\log(1/\delta))<94\delta$. A window is the difference of two steps. All eight edge contributions including the drive factor cost at most $8\cdot94\delta\pi/w<4.97\cdot10^{-7}$. This is an integrated amplitude estimate. No assumption of one crossing per trajectory, monotone curvature or independent errors at different times enters it.

For $|u|\le g$ all comparison windows are complete. Omitting $`M_d/H_*`$ on the four windows costs at most $4w\cdot134$ since $24k/0.028<134$. Each gate then acts exactly. Place the first at $a+g-u$, the second at $b-u$ and the last two in order at $-g-u$. Restoring the diagonal evolution now costs another $4w\cdot134$. Thus

```math
 \boxed{\|\Psi_{\rm density}-\Psi_{\rm displaced\ impulses}\|<6.1\cdot10^{-7}.}
```

The same estimate holds if the first window is entirely before launch and the other three are complete, with that first impulse absent. The state and windows are defined on the original comparison interval $[a,0]$. Preparation, coherence and availability of this interval are assumptions.

## A calibration failure and a repair

**Failure without a margin.** With $g=0$, take $u=2w$. The anchor density is high by $e^{6w}-1<6.01\cdot10^{-10}$. The comparison first window ends before launch. With no split the state stays on $B$ until the last Hadamard. Both momentum settings then give tag probability $1/2$ to within $6.1\cdot10^{-7}$. This is a failure of clipped pulses at a fixed launch boundary. It does not apply to an instrument already active well before that boundary.

**Repair.** Choose $g=10^{-5}$, $|u|\le g$. The relative density calibration can vary from $e^{-3g}$ to $e^{3g}$ of nominal. Although the displaced gates no longer act exactly at degeneracy, the phase error is quadratic in their displacement. For the comparison impulses the excess phase is the integral of $`(E_C-E_B)/H_*`$ from split to exchange plus the integral of $`(E_A-E_B)/H_*`$ from exchange to recombination, with $E_i$ read from $M_d$. At the three nominal events the respective differences $C-B,C-A,A-B$ vanish. Each signed gap divided by $`H_*`$ has the form

```math
 k y (l+m y^2)/H_*,\qquad
 (l,m)=(8,-2),(9,-3),(-1,1).
```

All three have absolute $\alpha$ derivative at most $335$, since $`|\partial_\alpha\log(y/H_*)|\le1`$, $|l+m y^2|\le6$ and $2|m|y^2\le24$. This derivative belongs to the *comparison* only. Integrating outwards from each zero gives
$$
 |\Phi_{\rm shifted}-\Phi|\le\frac{335}{2}
 \left[(g-u)^2+u^2+(g+u)^2\right]\le8.375\cdot10^{-8}.
$$

Changing variables by $d\alpha=-dy/y$ gives the nominal phase

```math
 \Phi=k\int_1^2\frac{\min(y^2-1,8-2y^2)}{H_*(y)}\,dy .
```

[The arithmetic check](check.py) encloses $0<\Phi-\pi<2\cdot10^{-6}$. With $`f=1/H_*`$ we have $f<1/0.033$, $|f'|\le1.5 f/y$, $|f''|\le9.75 f/y^2$ by differentiation in $y$. The numerator has size at most 2 with first and second derivative magnitudes at most 8 and 4 off the unique corner. Thus their product is Lipschitz with constant 334 and has second derivative magnitude below 1500 on smooth pieces. For mesh $h=1/65536$ the composite trapezoid error is at most $(1500/12+334)h^2$, counting the corner cell separately. Square roots use integer bounds and $\pi$ uses the alternating series in $16\arctan(1/5)-4\arctan(1/239)$.

The wrong-tag amplitude in the displaced impulse experiment is at most half the sum of the two phase errors. Add the vector error before squaring. For half momentum all proper diagonal energies and the phase are divided by four, keeping the same windows and gates. The derivative of $\sin^2(\Phi/8)$ is bounded by $1/8$. Common measurement probabilities differ by at most the vector error for unit vectors. Therefore

| Conditional result | Uniform bound for the guarded instrument |
|---|---:|
| Full probe, wrong-tag probability | $<2.73\cdot10^{-12}$ |
| Half probe, deviation of tag probability from $(2-\sqrt2)/4$ | $<8.71\cdot10^{-7}$ |

These bounds tolerate a common **constant** error of the anchor. Fast calibration drift or finite bandwidth could distort pulse areas and invalidate them. The signal assumes an extremely narrow prepared quantum state, a model of the scalar field, an energy scale and sharp spectral couplings. It supplies neither a local implementation of the gauge-sector translations nor a bound on stress, detector noise, spatial gradients or causal coordination. The retained bit concerns the chosen homogeneous dynamics. It provides no unique identification of the matter content or topology of the observed universe.

[The check](check.py) verifies rational bounds on the constants and separately illustrates the shifted phases with floating-point quadrature. The oscillator bounds use the analytic argument below. The check does not simulate the large packet.

## Appendix · The two corrected moments

Here $V$ denotes the multiplication operator $2\mu^2(1-\cos\phi)$ and $V_{\rm phys}$ denotes volume. Use $R=R_b$ for the unperturbed root and write $\psi_0$ for the packet at $\alpha=0$, denoted by $\psi_1$ in the main text where the index is $y$. Set $h=\mu/E\le10^{-36}$ and $z=P/\mu=r y^3\le 1$. The offset obeys $D<3E$. Primes denote partial derivatives in increasing $\alpha$ except on states and expectations. The state obeys $i\psi'=R\psi$.

### 1. Domains and evolution

On the circle the coefficients and all their derivatives are bounded on this compact interval at fixed parameters. The positive elliptic operator $R^2$ has domain $H^2$. Its square root has domain $H^1$ by the energy form. Integration by parts gives
$$
 A=(\partial_\phi+\mu\sin\phi)^\dagger(\partial_\phi+\mu\sin\phi)
 +\mu +\mu^2(1-\cos\phi)^2-\mu(1-\cos\phi)
 \ge\mu-\tfrac14\ge3\mu/4
$$
since $\mu\ge1$. For two such roots $T,S$ with common second order part in their squares,

```math
 T-S=\int_0^\infty e^{-tT}(T^2-S^2)e^{-tS}\,dt .
```

Differentiate $e^{-tT}(T-S)e^{-tS}$ on smooth vectors and use the positive gaps. The difference of squares is a smooth multiplier. The graph norm of $(1+T)^j$ is uniformly equivalent to $H^j$ for each fixed integer $j$. For even powers solve for $p^2$ and induct. For odd powers use the first order form as well. Thus the semigroups are bounded on $H^j$ with exponential decay at infinity. The integral bounds the difference of roots on each $H^j$, tending to zero in operator norm as the two times approach.

Take $S=(p^2+1)^{1/2}$ as fixed reference. The interaction picture has a bounded strongly continuous perturbation on each $H^j$. Iterated integration gives the propagator there, unitary on $L^2$ by self-adjointness. Applying the difference formula to neighbouring times gives

```math
 R'=\int_0^\infty e^{-tR}\,6(V+D)\,e^{-tR}\,dt .
```

The semigroups converge strongly under these bounded changes of generator by the integrated difference formula for exponentials. This justifies the limit under the integral. Integrate the identities below first on smooth data, then extend to $H^4$ by density. The highest endpoint norm used is $`\|A^2\psi\|`$. No joint diagonalization at different times is used.

### 2. Bounds throughout the interval

Write $\psi_0=e^{iP\phi} f$ with the normalized real envelope of the model. Its first three derivatives vanish at the ends of its support, so its fourth weak derivative is square integrable. For $1\le j\le4$,

```math
 \|\partial_\phi^j f\|\le4(7/\sigma)^j .
```

Expand the fourth power of the cosine. Absolute coefficients sum to one and frequencies are at most $2\pi/\sigma$. On the core $|\phi|\le\sigma/3$ the unnormalized envelope is at least $9/16$. The length ratio of support to core is three. Since $P\sigma\ge10^{26}$, the binomial expansion gives $`\|(p^j-P^j)\psi_0\|/P^j<10^{-23}`$ for $j=1,2,4$. On the support $V\le\mu_0^2\sigma^2=10^{-20}E$. Consequently

```math
 \|(A-E)\psi_0\|\le2\cdot10^{-20}E,\qquad
 \|A^2\psi_0\|\le1.01E^2 .
```

For the second estimate expand $p^4+2Vp^2+[p^2,V]+V^2$ and bound the commutator by $`2\mu_0^2+4\mu_0^2\sigma\|p\psi_0\|`$. The first estimate puts both normalized moments within $10^{-18}$ of one.

At any time integration by parts gives

```math
 \|A\xi\|^2=\|p^2\xi\|^2+\|V\xi\|^2+
 2\|\sqrt V p\xi\|^2-\langle\xi,\partial_\phi^2 V\,\xi\rangle .
```

Thus $`\|V\xi\|`$ and $`\|\sqrt V p\xi\|`$ are each at most $`\|A\xi\|+2\mu\|\xi\|`$. Also $`\mathrm{Re}\,\langle A\xi,V\xi\rangle\ge-\mu^2\|\xi\|^2`$. With $`J=\{p,\sin\phi\}/2`$ and braces denoting the sum of the two orders, $|\sin\phi|\le\sqrt V/\mu$ gives $`\|J\xi\|\le\|A\xi\|/\mu+3\|\xi\|`$.

At each instant $[A,R]=0$ and $A'=6V$, so

```math
 (\|A\psi\|^2)'=12\mathrm{Re}\,\langle A\psi,V\psi\rangle\ge-12\mu^2 .
```

Integrating backwards, $`\int\mu^2\,d\alpha\le\mu_0^2/6`$ over the interval. This gives $`\|A\psi\|\le2E`$ and

```math
 \|[A,V]\psi\|\le2\mu^2+4\mu\|\sqrt V p\psi\|\le16\mu E .
```

Let $`Z=\|A^2\psi\|`$. By $AV+VA=2VA+[A,V]$,

```math
 (Z^2)'=12\mathrm{Re}\,\langle A^2\psi,(AV+VA)\psi\rangle
 \ge-24\mu^2\|A\psi\|^2-192 Z\mu E .
```

While $Z\le2E^2$, the backward increase in $Z^2/E^4$ is at most $16h_0^2+128h_0$, with $h_0=\mu_0/E$, using $`\int\mu\,d\alpha\le\mu_0/3`$. This plus $1.01^2$ is strictly below four. Continuity excludes a first crossing.

### 3. The correction for a square root

Define $L=RJ+JR$. The inner factors of $R$ cancel in the commutator,
$$
 i[R,L]=i[R^2,J]=2(A-2V)+W,\qquad
 W=-p V p/\mu^2+\tfrac12\cos\phi+V^2/(2\mu^2).
$$
In detail, $`i[p^2,J]=2p\cos\phi\,p+\cos\phi/2`$ and $i[V,J]=-2\mu^2\sin^2\phi$. This identity is why the proof works with a time-dependent square root. Only its explicit derivative remains to be bounded.

Here are upper bounds. The second column is a chosen scale, the others are bounds after dividing by the indicated factors.

| $\xi$ | $d_\xi$ | $`\|\xi\|/d_\xi`$ | $`\|A\xi\|/(E d_\xi)`$ | $`\|R^2\xi\|/(E d_\xi)`$ | $`\|R\xi\|/(P d_\xi)`$ | $`\|J\xi\|/(E d_\xi/\mu)`$ |
|---|---:|---:|---:|---:|---:|---:|
| $\psi$ | 1 | 1 | 2 | 6 | 3 | 3 |
| $A\psi$ | $E$ | 2 | 2 | 10 | 5 | 3 |
| $V\psi$ | $E$ | 3 | 3 | 15 | 7 | 4 |

For the last row use $AV\psi=VA\psi+[A,V]\psi$. The $R$ column follows by Cauchy–Schwarz. The gap and the graph estimate give $`\|(V+D)v\|\le5\|R^2v\|`$, since $1+8/3+1<5$. Split the derivative integral at $1/P$, using $`\|R^2e^{-tR}\|\le t^{-2}`$ on the tail. Then

```math
 \|R'\xi\|\le30(\|R^2\xi\|/P+P\|\xi\|).
```

This gives factors 210 and 360 in units $P d_\xi$ for the first two rows.

By pairing factors on opposite sides of the inner product,

```math
 \begin{aligned}
 |\langle\xi,L\psi\rangle|/(E d_\xi z)&\le 18,\ 24,\ 33,\\
 |\langle\xi,L'\psi\rangle|/(E d_\xi z)&\le 1260,\ 1710,\\
 |\langle\xi,W\psi\rangle|/(E d_\xi z^2)&\le20,\ 30 .
 \end{aligned}
```

The latter two lists use only the first two rows. For example the second bound on $L'$ is $360\cdot3+3\cdot210$. For $W$ each of $`\|V\xi\|,\|\sqrt V p\xi\|`$ is at most $3Ed_\xi$ in these two rows, and $E z^2=h^{-2}\ge1$ controls the cosine.

### 4. The two corrected moments

Set

```math
 b_1=\langle A+\tfrac32 L\rangle,\qquad
 b_2=\langle A^2+\tfrac32\{A,L\}\rangle .
```

Using the generator commutator in addition to explicit derivatives gives

```math
 \begin{aligned}
 b_1'-3 b_1 &=\tfrac32\langle W+L'-3L\rangle,\\
 b_2'-6 b_2 &=\tfrac32\langle\{A,W+L'-6L\}+6\{V,L\}\rangle .
 \end{aligned}
```

Thus $|b_k-\langle A^k\rangle|\le72 E^k z$ and $|b_k'-3k b_k|\le7000 E^k z$. Integrate the derivative of $y^{3k}b_k/E^k$ in $\log y$ and add both endpoint corrections to obtain $B_k$ in the main text.
