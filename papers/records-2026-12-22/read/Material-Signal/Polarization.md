[All studies](../../ORDER.md) · [Original source](../../collection/Material-Signal/Polarization.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Which tidal waves can a positive relativistic vacuum carry?

[Guide](README.md) · [Pointer model](Tidal.md) · [Exact calculations](../../collection/Material-Signal/polarization.py) · [Results](../../collection/Material-Signal/polarization.txt) · [Interactive example](../../collection/Material-Signal/index.html)

**Result.** A frequency law that entered our detector calculation by hand follows from a stronger premise about the field. If the observer measures a Lorentz-covariant curvature with a positive vacuum spectrum entirely on the light cone, there are just two parity-even spectral weights. They describe transverse shear and transverse expansion. Rotate a pair of probes one way and a balanced mixture produces zero mean at every time. Rotate them two other ways and three mean readings recover the mixture, without fitting the radial pulse shape or the shared gain.

Sections 1–2 concern a two-point function. Sections 3–6 specify the linear response and the devices. They give a test a model can fail. Identifying the radiation in nature remains open. The Einstein model in [the expanding calculation](Einstein.md) is a separate classical example.

## 1. Where the fourth power comes from

Assume flat spacetime of dimension $3+1$, a Poincaré invariant vacuum, parity symmetry and a covariant Hermitian linear curvature observable with the Riemann pair symmetries and linear differential Bianchi identity. Assume its connected positive-frequency two-point function has a finite continuous positive semidefinite matrix density at every nonzero future null covector $k$, relative to $d^3\mathbf k/[(2\pi)^3 2|\mathbf k|]$. There is no other spectral support, including at zero. The massless part can also be treated in isolation if it can be separated. The full experimental prediction requires other contributions to be absent or removed.

The little group consists of Lorentz transformations fixing the wave covector. Using its translations to restrict massless fields is established theory, see [Weinberg](https://arxiv.org/abs/2010.05823). Here is the argument at the level of a matrix of observable correlations. No particle count, graviton action or power of frequency is postulated.

Complete $k$ to a null coframe $k,l,n_1,n_2$ with $k\cdot l=-1$ and orthonormal spacelike transverse directions $n_i$. On the range of the spectral matrix, the differential identity is $k\wedge R=0$ on the first pair and hence also on the second by symmetry. A two-form killed by wedging with $k$ contains $k$ as a factor. Thus an amplitude is a symmetric matrix of coefficients on the three two-forms
$$
 F_0=k\wedge l,\qquad F_i=k\wedge n_i,\quad i=1,2 .
$$
The algebraic cyclic identity holds since every product has the repeated $k$. This leaves six components before positivity and covariance are used.

Represent the density as the covariance of an auxiliary centered complex random coefficient matrix $S$ with these six entries, by any matrix square root. This is an algebraic device. A null rotation sends $n_i$ to $n_i+a_i k$ and $l$ to $l+a_i n_i+|a|^2 k/2$ with the repeated index summed. Thus $F_i$ stays fixed and $F_0$ becomes $F_0+a_i F_i$. With $a_i=t$ and the other component zero, the new coefficient of $F_i\otimes F_i$ is
$$
 S_{ii}+2t S_{0i}+t^2 S_{00}.
$$
Its mean squared modulus is constant for every real $t$ by covariance at fixed $k$. The coefficient of $t^4$ is $\mathbb E|S_{00}|^2$, hence zero. With $S_{00}=0$ the coefficient of $t^2$ is $4\mathbb E|S_{0i}|^2$, hence also zero. This excludes the longitudinal and mixed amplitudes. The positive matrix is essential. A list of possible classical metric wave patterns without these spectral premises has no such restriction.

The remaining symmetric two-dimensional matrix splits into its trace and the two traceless components, which rotate by twice the angle. Rotational invariance forbids cross covariance with the trace and gives equal variances for the traceless components. Reflection removes the possible imaginary antisymmetric term between them. Denote the power in **each** orthonormal traceless component by $\alpha\ge0$ and in the normalized trace by $\beta\ge0$. A boost along the ray sends $k$ to $\rho k$ and fixes the $n_i$. Each remaining curvature amplitude has two factors of $k$, hence the matrix scales by $\rho^4$. The reference measure is invariant. Rotations and these boosts relate the entire punctured cone, so the two coefficients are constants.

In an inertial frame write $n=\mathbf k/|\mathbf k|$, $P=I-nn^t$ and $\Lambda_{ij,kl}=(P_{ik}P_{jl}+P_{il}P_{jk}-P_{ij}P_{kl})/2$. The spectral matrix of the electric components $R_{0i0j}$ is
$$
 |\mathbf k|^4\left(\alpha\Lambda+\frac{\beta}{2}P\otimes P\right).
$$
This is the fourth power **relative to the invariant measure**, before applying any profile or detector transfer function. A preferred medium, a nonvacuum state, massive contributions or another tensor structure can change the conclusion. Neither Lorentz covariance nor a single null spectrum follows here from finite observers alone.

## 2. What gravity would still have to explain

Contracting an amplitude on its first and third indices gives $`k_b k_d\,\mathrm{tr}S`$ since $k$ is null and transverse. Zero trace power implies the linear vacuum Ricci equation in this sector, in the sense of zero vacuum norm after smearing. Conversely a nonzero scalar trace gives Ricci power. A scalar wave in a conformal metric perturbation supplies such a mode, with electric response proportional to $(\partial_i\partial_j-\delta_{ij}\partial_t^2)\varphi$ up to an overall sign. Both choices satisfy the premises. The premises alone cannot select vacuum Einstein gravity or its nonlinear source law.

For a unit symmetric trace-free probe $e$, the directional means of $e:\Lambda:e$ and $(e:P)^2/2$ are $2/5$ and $1/15$. They follow by averaging two and four direction cosines on the sphere. For nonzero total power put
$$
 p=\frac{6\alpha}{6\alpha+\beta},\qquad 0\le p\le1 .
$$
After division by the common angular mean this gives $pW_T+(1-p)W_S$ in the axial arrangement of [Tidal §4](Tidal.md). Its second and fourth moments $m_j=\langle x^j W\rangle$ and the late axial slope obey
$$
 m_2=\frac17+\frac8{21}p,\qquad
 m_4=\frac1{21}+\frac{20}{63}p,\qquad
 6m_4=5m_2-\frac37,\qquad
 C_L/C_L^T=6-5p .
$$
Here $C_L^T$ is the pure shear prediction at the **same** angular mean and gain. The direction-independent spectrum contracted with the unnormalized spatial identity twice has ratio $R=2\beta/[(6\alpha+\beta)/15]=30(1-p)=6(C_L/C_L^T-1)$ to that mean. The trace formula requires the full curvature completion. The bare spatial Hessian agrees with the scalar completion only on trace-free probes. We will need no trace apparatus.

The earlier phenomenological vector pattern of [Angular](../Local-Clock/Angular.md) is still a useful control. It would need at least one premise of §1 to fail. An instrument can also synthesize quartics from scalars with external axes as in [Tidal §5](Tidal.md). Inferring the transformation law of an entire tensor from an angular fit would be circular.

## 3. Two probes at different angles

Use the calibrated linear Hamiltonian of [Tidal §§2–4](Tidal.md) with two independent radiation fields in their joint vacuum. Couple their tensor and scalar observables with coefficients $\sqrt p,\sqrt{1-p}$. This realizes both components on each run. A random choice between two different apparatuses would give different fluctuations. Keep the boxes fixed along the laboratory axis. Rotate the probes inside the boxes. At each site let $e_j$ be a real symmetric trace-free unit matrix, $u_j=f_j p_j$ with $p_j$ the local momentum, and set $U=\sum_j e_j u_j$. The bare cancellation term uses $`F=\sqrt p\,U/\sqrt{8\pi G}`$. The stabilization is $2\int |\nabla U|^2$.

For any Fourier amplitude,
$$
 p|\Lambda\widehat U|^2+3(1-p)|n^t\widehat U n|^2
 \le [p+2(1-p)]|\widehat U|^2\le 2|\widehat U|^2
$$
since $nn^t-I/3$ has squared norm $2/3$. Thus the field displacement costs at most $`\|\nabla U\|_2^2=\sum_j\|\nabla u_j\|_2^2`$ by disjoint support. The generator stays positive. The cross kernel before azimuthal averaging multiplied by $|\mathbf k|^4$ is polynomial in the spatial wavevector, so the same exact locality proof applies. The single-site angular mean stays $2/5$. Cauchy–Schwarz in the direct sum of radiation spaces gives the same bound on each retarded pointer contribution as in [Tidal §6](Tidal.md). In particular $`\mathrm{Var}\, Z(t)<65+2t^2`$ for its fixed radial profile, gain and noise state.

Let $e,g$ be the two probes, $d$ the unit baseline in their common frame and $x=n\cdot d$. Define
$$
 h=e:g,\quad v=(ed)\cdot(gd),\quad u=(d^ted)(d^tgd).
$$
Averaging over the azimuth around $d$ gives
$$
 D=\langle(en)\cdot(gn)\rangle_\phi=v x^2+(h-v)(1-x^2)/2,
$$
$$
 F=\langle(n^ten)(n^tgn)\rangle_\phi
 =u x^4+(2v-3u)x^2(1-x^2)+(2h-4v+3u)(1-x^2)^2/8 .
$$
To see this, substitute $`n=xd+\sqrt{1-x^2}\,r`$ with $r$ uniform on the perpendicular unit circle. Its second moment is the plane projector divided by two and its fourth moment is the sum of three paired projectors divided by eight. Odd terms vanish. The normalized cross weight becomes
$$
 W=\tfrac52\left[p(h-2D+F/2)+3(1-p)F\right].
$$
Cross weights may be negative. The full matrix of spectra is positive.

Write $B$ for the common profile autocorrelation along a diameter, $B(z)=\int b(r)b(r+z)dr$ with $b$ the real one-dimensional marginal supported in $[-1,1]$, smooth enough for [Tidal §4](Tidal.md) and normalized to integral one. The radial shape at the two ends must match. Then $`B(0)=\|b\|_2^2`$, $`B''(0)=-\|b'\|_2^2<0`$. The one-dimensional Dirichlet inequality gives

```math
 0<B(0)/|B''(0)|\le4/\pi^2 .
```

For $W=a+b_2 P_2(x)$ with $P_2=(3x^2-1)/2$, there is no static slope. At the centre-to-centre arrival time $t=L>2$, integrate $B^{(3)}$ by parts over $[0,2]$ in the response formula to obtain
$$
 J(L)=L M(L,L)=(a+b_2)K+\frac{3b_2 c B(0)}{2L^2},
 \qquad K=cB''(0)/2<0 .
$$
The common gain $c$ is positive. Here $M=\mathbb E Z/(sA)$ uses a known nonzero signed launch. A common multiplier need not be known to take ratios.

## 4. A sign test with no profile fit

In a common frame take

```math
 e=(xx^t-yy^t)/\sqrt2,\quad g=(xz^t+zx^t)/\sqrt2,\quad
 d=\sqrt{2/7}\,x+\sqrt{5/7}\,z ,
```

where $x,y,z$ on this line are orthonormal axes. Then $h=0,\ u=2\sqrt{10}/49,\ v=7u/4$. Substitution gives

```math
 W_\times=\frac{15\sqrt{10}}{49}(1-2p)P_2,\qquad
 M_\times(L,L)=\frac{15\sqrt{10}\,c(1-2p)}{98L}
 [B''(0)+3B(0)/L^2].
```

The bracket is strictly negative for every $L>2$ by the Dirichlet bound. Thus **a positive signed mean at arrival implies $p>1/2$ and a negative one implies $p<1/2$** under the stated assumptions. At balance the mean vanishes at all delays because the whole cross weight is zero. A noisy individual reading can have either sign.

For the spline of [Tidal §4](Tidal.md), $B(0)=2330931341/1702701000$, $B''(0)=-224228/14175$. At $L=3$ the mean for a positive launch of amplitude 8192 is about $6.19638(2p-1)$. At the two endpoints a single sign succeeds with probability above 0.749 by the variance bound 83 and integration of the Gaussian density through 0.68. A majority of 64 independent signs has each endpoint error below 0.00036, counting ties as errors, by Hoeffding's inequality. The sufficient energy per preparation is below $`299\,000\,000/\ell`$ in these units. This bound does not apply to arbitrarily small deviations from balance.

## 5. Recover the fraction with three means

Use $e=g=\mathrm{diag}(1,-1,0)/\sqrt2$ and specify the **squared** direction cosines of the baseline in that frame. The entries are nonnegative and sum to one.

| Setting | Squared components | $(h,v,u)$ | Weight |
|---|---|---|---|
| Reference $`*`$ | $(1/3+1/\sqrt{15},1/3-1/\sqrt{15},1/3)$ | $(1,1/3,2/15)$ | $1$ |
| Tilted $\sharp$ | $(1/10,1/10,4/5)$ | $(1,1/10,0)$ | $1+(2p-1)P_2$ |

The first produces $`J_*(L)=K`$ and the second gives
$$
 J_\sharp(L)=2pK+\frac{3(2p-1)cB(0)}{2L^2}.
$$
Take the reference and tilted means at distance 3 and the tilted mean at distance 6, each at $t=L$. The nuisance term cancels on doubling the distance. Thus

```math
 \boxed{\displaystyle p=\frac{4J_\sharp(6)-J_\sharp(3)}{6J_*(3)}} .
```

This identity uses three expectations, usually requiring many repetitions. It also predicts a fourth independent setting at the same distance,

```math
 \boxed{\displaystyle 49 J_\times(3)=15\sqrt{10}\,[J_*(3)-J_\sharp(3)]} .
```

The second equation actually holds for all common times and distances by linearity in $W$. This is a consistency check of the modeled response and relative calibration. The two probes must keep their relative polarity, radial shape, gain and time calibration on rotation and translation. Compare a fifth, conventional axial measurement against §2 if the normalization can be calibrated. A mismatch in any check is evidence against the joint assumptions.

## 6. Stability, finite errors and a rival that passes

If all three $J$ estimates have error at most $\epsilon<|K|$, the fraction error is bounded by $11\epsilon/[6(|K|-\epsilon)]$ by clearing the denominator. Exact cancellation cannot rescue a vanishing signal.

For example keep the spline and pointer state, take $s=+1,A=65536$ and $N=4096$ fresh runs per setting. The raw estimate is $L\bar Z/A$. Use independent groups. At the true value of $p$, the Gaussian residual $`4\widehat J_\sharp(6)-\widehat J_\sharp(3)-6p\widehat J_*(3)`$ has mean zero and variance below
$$
 (16\cdot36\cdot137+37\cdot9\cdot83)/(A^2N)=106551/(A^2N).
$$
The reference variance is below $747/(A^2 N)$ and $K=-56057/23224320$. With probability above 0.998 both errors are below 3.4 of their respective upper standard deviations by the Gaussian tail bound $2e^{-x^2/2}/(x\sqrt{2\pi})$ and a union bound. The reference magnitude then exceeds $0.95|K|$ and the inferred fraction differs by less than 0.025. Clipping to $[0,1]$ can only improve this error. These are sufficient resources in a specified model. The physical feasibility of the energy and control is open.

**What the test misses.** A phenomenological helicity-one channel with normalized angular weight $5(D-F)$ gives $1$ at reference, $1-P_2/2$ when tilted, and the same crossed pattern as $p=1/4$. It passes all these settings. Its axial fourth-power coefficient is $-5/4$, while every allowed two-sector mixture has a strictly positive coefficient. Thus an axial late slope with positive gain can reject this impostor even without a numerical gain calibration. More generally, with normalized nonnegative weights $t,v,s$ summing to one for tensor, vector and scalar, the angle measurement returns $p_{\rm fit}=t+v/4$ and the normalized axial slope is
$$
 r=t-4v+6s=6-5p_{\rm fit}-35v/4 .
$$
Consequently the slope deficit quantifies this specific contamination. Separating these three patterns still leaves the engineered scalar realizations of [Tidal §5](Tidal.md). A successful response test cannot prove the exclusive existence of gravitons or a unique underlying dynamics.

[Exact reproduction](../../collection/Material-Signal/polarization.txt) includes the independent spline integrals, angular coefficients, endpoint bounds and this rival. No physical trials have been run.

## 7. Remove the last gain calibration for three patterns

A stronger check uses just the clock times $t=L$. Leave the three readings of §5 unchanged. Add four ordinary axial means with $L=3,4,6,12$, using the same preparations, aligned axes and matched profile as in [Tidal §4](Tidal.md). Write $J_L=L M(L,L)$ in this orientation. The boxes are disjoint at all four distances.

For any even quartic $W$ let $W(-1+y)=\sum a_j y^j$ and denote its leading coefficient by $w_4$. At arrival,

```math
 J_L = K W(1)+\frac{c\,a_2 B(0)}{L^2}
             +\frac{6c\,w_4}{L^3}
             +\frac{12c\,w_4}{L^4}\int_0^2 z B(z)\,dz .
```

Indeed insert the polynomial in the angular response integral. The first five moments of $B^{(3)}$ over $[0,2]$ are $-B''(0),0,-2B(0),-3,-24\int_0^2 zB(z)dz$. The cubic coefficient $a_3=-4w_4$ combines with the static contribution $12cw_4/L^3$. The missing inverse first power uses evenness of $B$.

The weights $(-3,16,-36,48)/25$ sum to one and annihilate all three unwanted inverse powers. Thus
$$
 H=\frac{-3J_3+16J_4-36J_6+48J_{12}}{25}=K W(1).
$$
In the three-pattern model only the tensor has nonzero axial endpoint, with $W_T(1)=5/2$. Therefore, with $p_{\rm fit}$ from §5 and $K$ from the reference,
$$
 \boxed{t=2H/(5K),\qquad v=4(p_{\rm fit}-t),\qquad s=1-t-v .}
$$
Seven means recover all three weights with no externally measured gain, spectral profile, late slope or derivative at first arrival. At $p_{\rm fit}=1/4$ the pure vector has $H=0$ while the two-sector mixture has $H=5K/8$. The residual $H-(5/2)Kp_{\rm fit}$ equals $-5Kv/8$. This is an exact additional test of the two-sector prediction. A significantly negative fitted weight would also reject the three-pattern description. Use raw estimates before clipping for such checks.

The cancellation has a noise cost. Under the assumptions of §6 with four additional independent groups and the same $A,N$, the variance of $\widehat H-(5/2)t\widehat K$ is below

```math
 \frac{\sum_L w_L^2 L^2(65+2L^2)+(5/2)^2\,747}{A^2N}
 <\frac{451^2}{A^2N},
```

where $w_L$ are the four sampling weights. Applying the same 3.4 standard deviation test to this residual and the two quantities of §6 gives joint probability above 0.997, $|\widehat t-t|<0.065$ and $|\widehat v-v|<0.36$. Here the pointer model establishes that noise bound for the two-sector theory. For a rival channel the same statistical statement requires a separate verification of Gaussian noise and the variance limits. The algebra of the means is independent of those noise assumptions. The coefficients, cancellations and margins are checked in [polarization.py](../../collection/Material-Signal/polarization.py) and selected elimination steps in [Lean](../../collection/Material-Signal/MaterialSignal.lean).
