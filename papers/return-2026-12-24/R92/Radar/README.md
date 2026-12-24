# Four echoes recover an expansion history

[Overview](../README.md) · [R91 frame and static obstruction](../../R91/Frame/README.md) · [Sky](../Sky/README.md) · [Verifier](check.py) · [Results](results.txt)

**One station, one fixed reflecting route, five successive phase stamps.** Under the full-rank expanding free-field equations, the four elapsed phases determine the cosmological redshift between every pair of recorded events. The observer needs no destination coordinates, calibrated proper-time clock, known charge, supplied scale factor or numerical value for the cosmological constant. Three elapsed phases generically leave even the first redshift ambiguous.

The full-rank model also predicts a fifth elapsed phase. Here is a synthetic example with finite precision. The bounds cover **every compatible expanding solution** for the assumptions below.

| Supplied or inferred | Reading |
|---|---:|
| Five recorded phases, each within 0.5 microradian | 0, 121519, 212931, 281386, 331653 microradians |
| First round-trip redshift factor $1+z$ | 1.1547 to 1.1549 |
| First local ratio of the two cone slopes, real trace convention | 1.374 to 1.446 |
| Angular round trip, same convention | 0.0968 to 0.1019 radians |
| Next true phase gap if the model continues | **35638 to 35656 microradians** |

No phase samples are taken inside a trip. This is a conditional inverse problem and an internal consistency test. It supplies no astronomical measurements. The older Return-Field sky exclusion under its early-ruler assumptions still applies.

## 1 · What is actually recorded?

Use the closed FLRW metric $a^2(\eta)(-d\eta^2+d\Omega_3^2)$ and the full-rank free field with spatial map the unit sphere identity. Choose the phase orientation so that

$$
\beta=\frac{d\alpha}{d\eta}=\frac{Q}{a^2}>0.
$$

A comoving station records the unwrapped material phase $\alpha$ when successive wavefronts pass. An unknown constant offset is harmless. The free sigma field has metric-null characteristics since its principal part is the metric wave operator times an invertible target metric. Take first fronts of weak disturbances. Two comoving relays return each arrival immediately on the same path. Equivalently let the signal bounce between them. Each round trip takes the same **unknown** conformal duration $L$. The clock that marks arrivals is supplied by the field itself. Following the same front, preserving its order, detecting arrivals, unwrapping the phase and ideal reflection are extra operational assumptions. The field equations alone do not build those instruments.

The R91 ordered cone has radial slope $|d\alpha/d\chi|=1$. A physical front has slope $\beta$. For two events $e,r$ on a given ray path the metric redshift is

$$
1+z=\frac{a_r}{a_e}=\sqrt{\frac{\beta_e}{\beta_r}}.
$$

Indeed consecutive wave crests separated by $d\eta$ acquire the same conformal separation on reception, while proper separation is $`a\,d\eta`$. The proper-time interpretation assumes a comoving, frequency-preserving reflection. The factor between successive **material** phase intervals behaves differently. For the echo map $\alpha_r=F(\alpha_e)$,

$$
F'=\frac{\beta_r}{\beta_e}=(1+z)^{-2}.
$$

A shortening material interval can therefore indicate expansion. A finite secant of $F$ gives the derivative somewhere in the interval, with no guarantee of its value at an endpoint. The finite reconstruction below avoids estimating this derivative.

## 2 · Four is sufficient, and generically necessary

Use only the pure full-rank Friedmann law of Return-Field, Sky §2. For the real trace normalization,

$$
H^2=\frac{\Lambda}{3}+\frac{c_m/2-1}{a^2}
        +\frac{c_m Q^2}{6a^6},\qquad c_m>0.
$$

Here $H=a^{-2}da/d\eta$. On a strictly expanding interval introduce the unobserved variable $t=(\eta-\eta_0)/L$, so successive arrivals have integer labels, and write $y=d\alpha/dt=L\beta$. Substitution gives

$$
\frac{dy}{dt}=-2\sqrt{P(y)},\quad P(y)=A y+B y^2+C y^4,\quad
A=\frac{\Lambda Q L^3}{3},\quad B=(3C-1)L^2,\quad C=\frac{c_m}{6}.
$$

The data are $`d_i=\int_i^{i+1}y(t)\,dt`$. Work where $y>0$ and $P(y)>0$. For any candidate with $y(0)=y_0$ the inverse time and accumulated phase are

```math
T(v)=\int_v^{y_0}\frac{du}{2\sqrt{P(u)}},\qquad
S(v)=\int_v^{y_0}\frac{u\,du}{2\sqrt{P(u)}} .
```

One can solve with unknowns $A,B,C,y_0$ and successive $y_i$ by imposing $T(y_i)=i$ and $`S(y_i)=\sum_{j<i}d_j`$. Physical parameter and route constraints still have to hold.

**Crossing lemma.** Two distinct candidate curves meet at most three times. Otherwise their inverse times agree at four distinct positive values in their common range. By Rolle's theorem the inverse derivatives agree at three distinct positive values. This forces three positive roots of

$$
(A-\widetilde A)+(B-\widetilde B)v+(C-\widetilde C)v^3.
$$

Its derivative has at most one positive zero unless the polynomial is constant. Hence all coefficients agree. A single common value then fixes the integration constant. This proof allows either sign of $A$ or $B$.

**Four gaps.** Equal integrals force an interior crossing on each unit interval unless the curves agree throughout. Four equal gaps therefore determine the entire curve on the common branch, including $1+z_{ij}=\sqrt{y_i/y_j}$ and the drift of the cone ratio. Agreement is a uniqueness result. Arbitrary data need not admit a solution.

**Why three fail.** The map from $(A,B,C,y_0)$ to four gaps has invertible derivative at any regular interior solution. A first variation killing all four integrals has four interior zeros in the varied trajectory. At those same $y$ values the variation of inverse time vanishes because $\delta T(y(t))=-T'(y(t))\delta y(t)$. Its derivative in $v$ is

```math
\delta T'(v)=\frac{v(\delta A+\delta B\,v+\delta C\,v^3)}{4P(v)^{3/2}}.
```

Rolle forces all three coefficient variations to vanish. The remaining constant variation fixes $\delta y_0=0$. The inverse function theorem now permits varying the fourth gap while fixing the first three wherever the physical parameter constraints are open. For any two such trajectories the difference must change sign in **each** of the first three intervals. These exhaust the three possible intersections, so their values at successive endpoints alternate strictly in order. All three adjacent redshift ratios differ. This minimality concerns consecutive elapsed phases with unknown parameters, no extra readings and no prior restriction to a special subfamily.

## 3 · What remains uncalibrated

For $3C\ne1$ recover $L^2=B/(3C-1)$, $\beta=y/L$ and $\Lambda Q=3A/L^3$. An overall length unit remains invisible. Rescaling $a\mapsto\lambda a$, $Q\mapsto\lambda^2Q$, $\Lambda\mapsto\Lambda/\lambda^2$ leaves the record fixed. A different target price for the spatial directions also matters. With temporal coefficient normalized to one and spatial coefficient $b$, the same argument uses $B=(3bC-1)L^2$. The example assumes $b=1$. Without a known branch one cannot silently select an absolute calibration.

**Critical family.** If $c_m=2$ then $B=0$. Any admissible $L$ can be absorbed into $\Lambda Q$ and the initial scale. For instance $A=B=0$, $C=1/3$, $1/y=10+2t/\sqrt3$ gives identical phase histories for $L=1/10$ and $1/5$, although the initial cone ratios are 1 and 1/2. Relative drift and redshift survive this ambiguity.

**Uncalibrated phase units.** A common multiplicative change $\alpha\mapsto s\alpha$ sends $(y,A,B,C)$ to $(sy,sA,B,C/s^2)$. All redshift ratios are unchanged. Recovering the absolute cone slope requires the angular normalization of the central phase relative to the spatial target. Stationary proper-time calibration is unnecessary.

**Remove the Friedmann input.** Take $y=0.2-0.01t$ or $y+0.001\cos(2\pi t)$ on $[0,5]$. Both are positive and strictly decreasing, and their gaps agree exactly. Their endpoint redshifts differ. Each admits the conserved phase law by taking $a^2=QL/y$. They need not satisfy the pure Einstein source law. Even a continuous echo map admits an ambiguity in the absolute clock. Replace $\eta$ by $h(\eta)$ with $h'>0$ periodic of period $L$ and mean one, taking $\widetilde a(h(\eta))=a(\eta)\sqrt{h'(\eta)}$ and preserving the phase at corresponding events. This changes the model but keeps $F$ and its round-trip redshift. Small smooth perturbations preserve strict expansion on a compact regular interval. Motion of a relay or an unknown variable turnaround delay can change $F$ itself.

## 4 · A certificate with rounded records

A local least-squares fit cannot exclude a distant alternative. The crossing lemma can. For a candidate compared with a compatible curve, a strictly positive gap difference guarantees a point inside that interval where the candidate lies above, and conversely for a negative difference. The [integer replay](check.py) constructs comparison curves outside the entire independent gap boxes of radius one microradian, allowing even the extra combinations created by ignoring shared timestamp errors.

| Signs of comparison minus data in the four gaps | What they force |
|---|---|
| $+,-,+,-$ | Upper $y_0$, lower future curve, upper $A,C$, lower $B$ |
| $-,+,-,+$ | Lower $y_0$, upper future curve, lower $A,C$, upper $B$ |
| $+,+,-,+$ | Upper $y_1$ |
| $-,-,+,-$ | Lower $y_1$ |

For example, the alternating pattern has already spent all three crossings. The signs must persist to the left and right of its four witness points. In the third row, lying below at time 1 would produce a fourth crossing between the two positive witnesses. The same argument gives the fourth row.

For the coefficient bounds, at the three alternating crossings the two inverse times agree. Their derivative difference vanishes strictly between consecutive crossing values, exhausting the two possible positive roots of the difference polynomial in §2. Thus the crossings are transverse. For the first pattern the comparison curve crosses down first, so its $P$ is larger at that largest crossing value. The difference cubic has two positive roots and is positive above both. It therefore has positive leading and constant terms and negative linear term. This follows also by factoring with the third root equal to minus the sum of the two positive roots. The opposite pattern reverses every sign. These bounds justify division by $3C-1$ in the example. The next gap is bracketed by integrating the two alternating comparison curves one more step.

**Arithmetic details.** The witness lists give coefficients, initial value and proposed quadrature endpoints in units of $10^{-13}$. They were found by solving for gap offsets of 1.1 microradians. Only the inequalities certified by the replay are used. All witness coefficients are positive, $y\in[0.02,0.15]$ over the verified integrals, and $f=1/(2\sqrt P)<125$. For these witnesses $`P^{(j)}/P\le 4!/(4-j)!\,y^{-j}`$ for $1\le j\le4$ by termwise comparison. Differentiation gives $|f'''|\le240 f/y^3$ and $|f^{(4)}|\le4464 f/y^4$. Hence $4\cdot10^{12}$ bounds both fourth derivatives for $f$ and $yf$. These estimates apply to the supplied comparison curves only. The unknown history is unrestricted within the expanding model.

Composite Simpson quadrature with 2048 equal subintervals on each piece of width $w$ costs at most $4\cdot10^{12}w^5/(180\cdot2048^4)$ in error. Integer square roots add at most $w/10^{16}$. If a proposed endpoint has $|T(v)-i|\le e$, use $|y'|<0.1$ and $y\le0.15$ to add $0.1e$ to the value uncertainty and $0.15e$ to the phase uncertainty. The script verifies existence through time 5 and checks that a central synthetic witness fits the original five rounded stamps.

## 5 · An independent check from the strength of a front

There is a second experiment if the station can resolve a jump in a material slope. It uses the spatial component of the **same** field. Consider radial propagation between two concentric comoving shells at unknown radii $0<\chi_A<\chi_B<\pi$ with no intervening focus. This section treats test waves on the given metric. In the angularly equivariant sector write the target sphere angle as $f=\chi+\epsilon u$ with the angular directions unchanged. The radial wave-map equation has angular term $\sin(2f)/\sin^2\chi$. Linearization and $`v=a\sin\chi\,u`$ give

$$
v_{\eta\eta}-v_{\chi\chi}+
\left(\frac{2\cos 2\chi}{\sin^2\chi}-1-\frac{a''}{a}\right)v=0 .
$$

For a continuous, piecewise smooth front with a jump in the first derivative, the potential times $v$ is continuous. In null coordinates the mixed derivative therefore has no jump. The tangential derivative agrees on both sides, and the jump of the transverse derivative is constant along that characteristic. Thus $`a\sin\chi\,[\partial_\eta u]`$ is transported unchanged on each leg. This is a statement about the first kink. Wave tails can alter later smooth readings.

Take a reflection preserving the absolute temporal slope jump and compare the incident and returned travelling components at the same station. The area factors cancel. With a fixed local gain define $J=|[\partial_\alpha u]|$. Then

$$
\frac{J_r}{J_e}
=\frac{a_e}{a_r}\frac{\beta_e}{\beta_r}
=\frac{a_r}{a_e}=1+z .
$$

A time series of successive equivalent reflections at the same boundary also works if the same nonzero conversion from travelling to measured jump applies each time. A node with identically zero observed displacement is unsuitable. Unknown changing gains, scattering, imperfect reflection or a drifting route invalidate this check. Here physical dilution weakens a front while the material phase slows even faster.

Three local samples about a known arrival can bracket a jump. If $|\partial_\alpha^2 u|\le M$ on each side and each reading has absolute error at most $\epsilon$, the second difference at offsets $-h,0,h$ divided by $h$ has jump error at most $Mh+4\epsilon/h$ by Taylor's theorem. Divide positive magnitude intervals in opposite endpoint order. This needs independent regularity and arrival bounds. A mathematically sharp kink has no finite bandwidth cutoff.

**Two trips with extra readings.** If the two slope ratios are known exactly along with the two gaps, then $x(t)=y_0/y(t)$ is known at $0,1,2$ by multiplying the squared ratios. Define $`P_*(x)=A x^3/y_0^3+B x^2/y_0^2+C`$. On each successive interval in $x$,

```math
d_i=\int_{x_i}^{x_{i+1}}\frac{dx}{2x\sqrt{P_*(x)}},\qquad
y_0=\int_{x_i}^{x_{i+1}}\frac{dx}{2\sqrt{P_*(x)}}.
```

Two different candidates for $`P_*`$ would force the difference of the second integrands to change sign in both intervals by equality of the weighted integrals. A polynomial in $1,x^2,x^3$ has at most two positive roots unless zero, so there is exactly one crossing per interval. Their orientations are opposite. Subtract the crossing value of $x$ from the weight $x$ multiplying each first integrand. The two unweighted integral differences now have opposite strict signs. They cannot both equal the same difference in $y_0$. This proves uniqueness and recovers $y_0$ by integration. This variant exchanges extra signal information for fewer trips.

Run **python -B check.py** with Python 3.10 or later and the standard library. The [replay](results.txt) includes two algebraic radial transport examples. The propagation and uniqueness proofs are written arguments. No gravitating reflector, clock counter or laboratory data are supplied.
