# A single frequency separates seven otherwise matched beginnings

**R593 · Finite-time calculation with gravitating light and a massive observer**

[Packet settings](Elastic.md) · [Initial direction search](tidal.py) · [Direction certificate](tidal.txt) · [Interval evolution](closed.py) · [Enclosures](closed.txt) · [Independent integration](independent.txt) · [Decision checks](Bands.lean)

Take the seven settings of the finite pressure controller. As initial data of seven homogeneous universes they have the same total energy, net momentum, intrinsic spatial geometry and expansion. A clock sharing the motion of the resting controller can distinguish all seven by the frequency of a beam in one chosen direction at one later time. **The energy of the light matters more than the smallest difference we are trying to read.** Counting it preserves the separation. Omitting it gives an entire band of wrong predictions for this example.

This is a calculation in an Einstein model, using that equation explicitly. It tests a consequence of the response selected conditionally in [Fork](Fork.md). A new equation or a departure from general relativity would require a separate result. No observational data were fitted.

## 1. A directional test at the starting event

In matched Gaussian coordinates the only curvature changes with the initial geometry held fixed are the symmetric tidal block $A_{ij}=\Delta R_{0i0j}$. Our curvature convention has $\Delta G_{ij}=A_{ij}-\mathrm{tr}(A)\delta_{ij}$ in the initial orthonormal frame. Thus with $G=\kappa T$,
$$
 A=\kappa(\Delta S-\tfrac12\mathrm{tr}(\Delta S)I)
$$
for the change in spatial pressure $S$. The scalar inverse is checked in [Records.lean](Records.lean). The stationary controller has mass one and no pressure. The beam, when present, is identical initially across programs.

Put $M_j=6S_j-3\mathrm{tr}(S_j)I$ for the seven pressure matrices in [Elastic](Elastic.md). In the direction $v=(4,2,1)$ the scores $v^T M_j v$ in order 0 to 6 are
$$
 (17,\ 153,\ 66,\ -30,\ -126,\ -174,\ -247).
$$
They are all distinct. The minimum gap in the **unit direction**, before multiplication by $\kappa$, is $47/126$. A single scalar distinguishes this finite menu. It cannot recover an arbitrary six-dimensional pressure.

For a direction $u$ on the unit sphere, maximize the smallest absolute difference of $u^T M_j u$ over all 21 pairs. The maximum is strictly between 2.261291606 and 2.261291607. The simple direction achieves more than 98.9% of it. This is an instantaneous tidal optimization, with no assertion that the same direction optimizes the later frequency.

**Certificate.** For the lower bound evaluate the integer direction $(10^{12},248751673028,495031501357)$ by rational arithmetic. For the upper bound orient the largest component positively and scale it to one. This covers the sphere up to sign by three squares. In each dyadic box represent the free coordinates by $(x+\delta,y+\epsilon)/m$, with $|\delta|,|\epsilon|\le1$. A difference numerator, multiplied by $m^2$, has centre value $a m^2+bmx+cmy+dx^2+exy+fy^2$. Bound its absolute value on the box by the centre magnitude plus
$$
 |bm+2dx+ey|+|cm+ex+2fy|+|d|+|e|+|f|.
$$
Divide by at least $m^2+\max(|x|-1,0)^2+\max(|y|-1,0)^2$. Discard a box if **any** pair is strictly below the proposed upper bound throughout it. Otherwise split it four ways. The [integer search](tidal.py) visits 1,565 boxes per chart with maximum depth 36. No optimizer output is needed to verify the enclosure.

## 2. What evolves

Use a spatial three-torus with synchronous metric $dt^2-h_{ij}(t)dx^idx^j$. There is no cosmological term. Choose normalized units $\kappa=1/3$. The seven configurations become cold streams of unit comoving number density with the spatial momentum covectors of their four occupied lanes. Include one rest stream for the unit-mass controller. This is a passage from a cell inventory to an exactly homogeneous continuum of freely streaming matter. It is an explicit model assumption. The switch has already acted. No interaction or switching cost is postulated during the subsequent free interval.

Compare two series. In the first, measure a limiting test ray with no source contribution. In the second, add two opposite streams of massless particles with initial energy density $1/2$ each and comoving momentum directions $\pm v/\sqrt{21}$. Their net momentum is zero. The beam energy fraction at launch is therefore $1/10$ of the total in the second series. Choosing this large fraction exposes backreaction in a dimensionless example. It is unrelated to the fraction in a particular laboratory. Both series include the controller. The model omits absorption, clock excitation and the work of setting the initial state.

Write $B=h^{-1}\dot h/2$, $`\theta=\mathrm{tr}\, B`$, $L=h^{-1}$ and $D=1/\sqrt{\det h}$. Translation symmetry makes the covariant spatial momenta $p_i$ constant. A common reversal of sign conventions has no effect on their products. Each stream has mass $m_i$, weight $w_i$ and
$$
 E_i=\sqrt{m_i^2+p_i^T Lp_i},\quad u_i=1/E_i,\qquad
 \rho=D\sum_i w_i E_i,\quad
 P=D L\sum_i w_i u_i p_i p_i^T .
$$
Here $P$ is pressure with one index raised by the positive spatial metric. Uniformity preserves the comoving particle counts. Net momentum stays zero. The two null streams contribute the same dyad and can be combined after checking the momentum. For background on kinetic Bianchi I equations see [Lee and Nungesser](https://arxiv.org/abs/2312.00618). For light propagation see [Fleury, Pitrou and Uzan](https://arxiv.org/abs/1410.8473). The present test uses a general symmetric $h$, without a common diagonal frame.

The mixed spatial Ricci equation and the scalar constraint are

```math
 \dot B=-\theta B+\kappa[P+(\rho-\mathrm{tr}\,P)I/2],\qquad
 \theta^2-\mathrm{tr}(B^2)=2\kappa\rho.
```

In particular $`\rho-\mathrm{tr}\,P=D\sum_i w_i m_i^2 u_i`$. The remaining evolution is polynomial,
$$
 \dot h=2hB,\quad \dot L=-2BL,\quad \dot D=-\theta D,\quad
 \dot u_i=u_i^3 p_i^T BLp_i .
$$
The inverse and reciprocal definitions follow by differentiating with the indicated initial data. Symmetry of $h$ and $hB$ is preserved since $\partial_t(hB)=2hB^2+h\dot B$ is symmetric on this subspace. The density satisfies $\dot\rho=-\theta\rho-\mathrm{tr}(BP)$. The scalar constraint defect then satisfies $\dot C=-2\theta C$ as checked in [Records.lean](Records.lean). Thus an initially vanishing defect stays zero.

With beam choice $b=0,1$ take $h(0)=I$, $B(0)=H I$, $H=\sqrt{1+b/9}$. The initial density is $9+b$ and the constraint holds. Adding light while leaving $H$ unchanged would violate it. The comparison **within** each series keeps the initial geometry and expansion identical. Across series both the beam stress and the required expansion change.

## 3. Two finite observations

Normalize the initial comoving separation and photon energy to one. At time $t$ measure the relative length and the frequency ratio
$$
 \ell(t)^2=v^T h(t)v/21,\qquad \omega(t)^2=v^TL(t)v/21.
$$
The first measures comoving separation on a simultaneous slice. The second follows from the null condition and the conserved covariant momentum. It can be read locally against a known rest frequency wherever the beam is present. The beams fill the homogeneous space, so no assumption of a return to their starting position is needed. This does not model a finite pulse launched from one isolated point. The usual redshift is $1/\omega-1$.

The [independent numerical integration](independent.py) gives the following approximate values at proper time $1/8$. The last digits are numerical, with rigorous, wider bounds in the [interval file](closed.txt).

| Setting | Initial tidal score | Test-ray frequency | Frequency with light gravitating |
|---|---:|---:|---:|
| 0 | 17 | 0.89153079 | 0.88562224 |
| 1 | 153 | 0.88962020 | 0.88375022 |
| 2 | 66 | 0.89083829 | 0.88494408 |
| 3 | −30 | 0.89218302 | 0.88626121 |
| 4 | −126 | 0.89351516 | 0.88756627 |
| 5 | −174 | 0.89418966 | 0.88822706 |
| 6 | −247 | 0.89522463 | 0.88924132 |

With the light included, the smallest separation between frequency intervals exceeds 0.000635. Absolute uncertainty of **0.00030** in the frequency ratio still allows unambiguous identification if the series is known. Even with uncertainty about which of the two energy budgets applies, **0.00018** distinguishes all fourteen cases. Simply dropping the light shifts each result by more than 0.0058. The two choices correspond to different physical initial conditions. With an unknown continuum of beam intensities, expansion rates, launch times or mass scales the identification guarantee no longer applies.

## 4. Verification

The [interval program](closed.py) uses integer endpoints scaled by $10^{16}$, outward rounding, and integer square roots. For each time step of length $d=1/128$, enlarge the entry intervals by $8d$ in every direction. Check that the initial box plus $[0,d]$ times the entire derivative range over the larger box lies strictly inside it. The first-exit argument and local existence then enclose the trajectory. For tighter endpoints, compute the first three normalized Taylor coefficients at the initial box and enclose the fourth coefficient on the larger box by the same autonomous recurrence. Taylor's theorem with remainder gives the next interval. Matrix identities, positivity at output and the scalar constraint supply additional controls. The evolution is polynomial on the augmented variables. Invertibility and positivity from the original definitions persist since $hL=I$ and all variables stay finite.

The separate [symmetric integration](independent.py) uses $h,K=hB$ with direct inversion and determinant, treats the two light streams separately and compares two numerical integration methods. All 28 length and frequency values are inside the intervals. [Lean](Bands.lean) checks the endpoint inequalities and unique decoding given the integer endpoints. The numerical integrator and the physical reduction are outside that formal proof.

Cauchy–Schwarz gives $\ell\omega\ge1$, with equality exactly when $v$ is an eigenvector of $h$. Setting 4 appears to have equality even when the light gravitates. At higher precision the [transverse test](moments.txt) gives $(1,-2,0)^T h v<0$ with the beam present. The equality is broken. This led to a second experiment in [Hidden directions](Moments.md) which holds even the **initial pressure** fixed.
