# What one point clock can reconstruct from its own motion

**Daniel John Murray · Bounded Observer · R180 · Inverse problem at a contact**  
[Guide](README.md) · [Local dynamics](Local.md) · [Register protocol](Readout.md) · [From one point to the layers](Layer.md) · [Replay](contact.py) · [Transcript](contact.txt)

A measurement of a clock's inertia can hide a whole vibrating structure in one number. A second reading asks how much coherence returns when the clock moves for a chosen duration and stops. What does varying **duration alone**, at one known bare inertia, add?

**Result.** In the positive rank-one model below, the inverse clock inertia and the ideal weak return curve determine the coupling strength and the full frequency measure seen at the contact. Even exactly overlapping excitation energies are allowed. This gives the point resolvent required in [Layer](Layer.md). The clock need never resolve an individual excitation or address a hidden coordinate.

The restriction to one mechanical contact matters. [Readout](Readout.md) treats independently loaded modes and uses a family of bare inertias. Here all modes enter the same squared momentum. This produces mixed sums of frequencies with specific weights. Those weights let us undo the sums at **one** bare inertia.

## 1. What is assumed and what can be read

Use the free rest vacuum, canonical kinetic normalization and $\hbar=1$ of [Local §§1, 4](Local.md). The stiffness $K$ has real orthonormal modes $e_i$, frequencies $k_i\ge m>0$ and compact resolvent. The clock's bare inertia $M>0$ is known. Its interaction is $b\dot T^2\langle e,\dot U\rangle^2/2$ for a **unit** vector $e$ and unknown $b>0$. Write

```math
 c_i=\langle e,e_i\rangle,\quad
 \mu=\sum_i k_i c_i^2<\infty,\quad
 G=b\mu,\quad w_i=\sqrt{k_i/\mu}\,c_i,\quad
 \nu=\sum_i w_i^2\,\delta_{k_i}.
 \tag{1}
```

Thus $\nu$ is a probability measure. The $c_i$ here are contact projections, unrelated to the directional speeds in [Layer](Layer.md). For independent standard normals $Z_i$ in vacuum momentum space, $X=\sum_i w_i Z_i$ is a standard normal by mean-square convergence. The point momentum is $`P_e=\sqrt{\mu/2}\,X`$. Define

$$
 A=(M+G X^2/2)^{-1},\qquad F(M)=\mathbb E A.
$$

The inverse ground-state inertia is $F(M)$ by [Local (5)](Local.md). As a function of $G\ge0$ at **fixed** $M$, it decreases continuously from $1/M$ to zero in the limit. Strict decrease holds pointwise except at $X=0$. Thus one ideal measurement determines $G$. If $G=0$, the clock is blind and the reconstruction stops.

For the dynamic observation prepare the hidden rest vacuum $\Omega$ and an equal coherent two-path register. On one path impart momentum $p$ to the clock, evolve for duration $t$ and undo the impulse. On the other path remain at rest. This idealization assumes coherent impulses, a calibrated duration and negligible initial momentum width. Take the narrow-packet limit at each fixed $p,t$ before the weak-momentum limit. The normalized off-diagonal register element, with the known path phase removed, is

$$
 C(p,t)=\langle\Omega,e^{-it(H_0+D_p)}\Omega\rangle,\qquad
 D_p=\max_v\left[pv-\frac{M v^2}2-
             \frac{b v^2 P_e^2}{2(1+bv^2)}\right].
$$

Here $H_0$ is the free excitation Hamiltonian with vacuum energy zero. Work inside $|p|\sqrt b<2M$. Both quadratures of the register are visible. In particular the two readings can even come from the same apparatus if the phase is calibrated. At any fixed $t>0$ one has

```math
 F(M)=\lim_{p\to0}\frac{-2\,\mathrm{Im}\, C(p,t)}{p^2t},\qquad
 R_M(t)=\lim_{p\to0}\frac{4(1-|C(p,t)|^2)}{p^4 t^2}.
 \tag{2}
```

An independent static calibration suffices when only the magnitude can be used for the second reading. An unknown phase proportional to $p^2t$ would contaminate the first limit.

To verify (2), the speed at the maximum has $|v|\le |p|/M$. Sandwich the denominator $1+bv^2$ between $1$ and $1+bp^2/M^2$ and compare the quadratic maxima. As in [Limit §2](Limit.md),

```math
 0\le D_p\le p^2/(2M),\qquad
 \left\|2D_p/p^2-A\right\|\le bp^2/(4M^3).
```

For the second bound the difference between the two inverse inertias at $S=bP_e^2$ is bounded by $(bp^2/M^2) S/(M+S)^2$. The first Duhamel term for $C$ is $-it\langle D_p\rangle$. The error after this term is at most $t^2p^4/(8M^2)$, proving the phase formula with error at most $bp^2/(4M^3)+tp^2/(4M^2)$ in the normalized reading.

For the magnitude, $1-|C|^2$ is the squared norm outside the vacuum. Subtract $p^2/(4M)$ from $D_p$ without affecting this norm. The new perturbation has norm at most $p^2/(4M)$. Its second-order integral remainder has norm at most $t^2p^4/(32M^2)$ by leaving the final propagator unitary. Projecting the first term away from the vacuum and dividing its amplitude by $p^2t/2$ gives the free time average of $A\Omega$ outside the vacuum in the limit. Thus for its positive-energy spectral measure $\sigma$ under $H_0$,

```math
 \begin{aligned}
 R_M(t)&=\int\mathrm{sinc}^2(Et/2)\,d\sigma(E),\\
 \left|\frac{2\sqrt{1-|C(p,t)|^2}}{p^2t}-\sqrt{R_M(t)}\right|
 &\le \alpha(p,t)=\frac{bp^2}{4M^3}+\frac{p^2t}{16M^2}.
 \end{aligned}
 \tag{3}
```

Here $\mathrm{sinc}(x)=\sin(x)/x$ with value one at zero. The measure has total weight $`V=\mathrm{Var}\, A\le1/(4M^2)`$ since $0\le A\le1/M$. No projection on hidden excitations is performed in the protocol.

## 2. Undoing the mixed sums of frequencies

Write $`h_j=\mathrm{He}_j/\sqrt{j!}`$ for normalized probabilists' Hermite polynomials of one standard normal. Expand $A$ in Gaussian mean square as $\sum_{n\ge0}a_{2n}h_{2n}(X)$. Odd coefficients vanish. All remaining coefficients are known once $G$ is known,

$$
 a_{2n}=\frac{\sqrt{\binom{2n}{n}}}{2^n}
 \int_0^\infty \frac{e^{-Mu}}{\sqrt{1+Gu}}
           \left(\frac{-Gu}{1+Gu}\right)^n du .
 \tag{4}
$$

Indeed write the reciprocal as a Laplace integral. Multiplying $\exp(-Gu X^2/2)$ by the generating function $\exp(zX-z^2/2)$ and taking the Gaussian expectation gives $(1+Gu)^{-1/2}\exp[-z^2 Gu/(2(1+Gu))]$. Comparing coefficients gives (4), with polynomial moments integrable against the reciprocal integral. In particular $a_0=F(M)$ and $a_2<0$.

For every $j$, the product basis expansion of $h_j(X)$ is

```math
 h_j(X)=\sum_{|\mathbf l|=j}
     \sqrt{\frac{j!}{\prod_i l_i!}}\,
     \prod_i w_i^{l_i} h_{l_i}(Z_i).
```

The sum runs over nonnegative finite-support occupations of total $j$. The generating function factors in the independent coordinates. For countably many modes one can first condition on a finite set of coordinates. The squared weights then sum to $(\sum_{\rm set} w_i^2)^j$, tending to one. This proves convergence in mean square. A product in this formula has excitation energy $\sum_i l_i k_i$. After squaring the coefficient the multinomial law is exactly the law of the sum of $j$ independent draws from $\nu$. Distinct occupation vectors are orthogonal even when their energies coincide. Consequently

```math
 \boxed{\displaystyle
 \sigma=\sum_{n\ge1}|a_{2n}|^2\,\nu^{*2n}.}
 \tag{5}
```

The star denotes convolution in frequency. The measure is finite by Parseval and supported above or at $2m$. Set $H(t)=t^2 R_M(t)/2$ and $H(0)=0$. By (3),

```math
 H(t)=\int\frac{1-\cos(Et)}{E^2}\,d\sigma(E),\qquad
 H''(t)=\int\cos(Et)\,d\sigma(E).
 \tag{6}
```

The derivatives are justified by finite weight and the gap. No high energy moment is needed.

## 3. The inverse and the point resolvent

For $r>0$ put $`L(r)=\int e^{-rk}\,d\nu(k)`$ and $\Psi_G(x)=\sum_{n\ge1}|a_{2n}|^2 x^{2n}$. Equation (5) gives

```math
 Y(r)=\int e^{-rE}\,d\sigma(E)=\Psi_G(L(r)).
```

The series converges uniformly on $[0,1]$, with endpoints $0,V$. It increases strictly since $a_2\ne0$. There is no sign choice because $L(r)$ is positive. To obtain $Y(r)$ from the observations use the half-line Poisson kernel

```math
 P_r(t)=\frac{2r}{\pi(r^2+t^2)},\qquad
 Y(r)=\int_0^\infty P_r(t)\,H''(t)\,dt
     =\int_0^\infty P_r''(t)\,H(t)\,dt.
 \tag{7}
```

The cosine integral of $P_r$ at $E\ge0$ equals $e^{-rE}$. For example integrate $r e^{izE}/[\pi(r^2+z^2)]$ on an upper semicircle using the pole at $ir$. The arc tends to zero and the two real half-lines give the stated integral. Fubini applies since $\sigma$ is finite. For the second equality integrate by parts twice using $H(0)=H'(0)=0$ and bounded $H,H'$ by (6). This avoids taking derivatives of data.

Invert $\Psi_G$ separately at each $r$. Knowing $L$ determines $\nu$. Indeed the nonnegative integer arguments, including $L(0)=1$, give all moments of the probability measure of $y=e^{-k}$ on $[0,1]$ in fixed frequency units. Polynomial approximation of continuous functions determines this measure, hence $\nu$. There is no mass at infinite frequency in (1).

A unit contact fixes the remaining normalization. Define $`D=\int k^{-1}\,d\nu(k)`$. Then

```math
 \begin{aligned}
 \mu&=1/D,\qquad b=G D,\qquad
 \sum_i c_i^2\delta_{k_i}(dk)=\frac{d\nu(k)}{D k},\\
 g_0(s)&=\langle e,(K+s^2)^{-1}e\rangle
        =\frac1D\int\frac{d\nu(k)}{k(k^2+s^2)}=\frac1{f_0(s)} .
 \end{aligned}
 \tag{8}
```

In the first line the left measure uses the squared projections on the free rest modes. In fact the resolvent can be computed without reconstructing a list of spectral lines. For $s>0$ the elementary exponential integrals give

```math
 D=\int_0^\infty L(r)\,dr,\qquad
 g_0(s)=\frac{\displaystyle\int_0^\infty
       \frac{1-\cos(sr)}{s^2}\,L(r)\,dr}{\displaystyle\int_0^\infty L(r)\,dr}.
 \tag{9}
```

The numerator kernel at $s=0$ is $r^2/2$ by continuity. These are positive integrals, finite under the gap assumption.

**Exactly what is identified.** Repeated frequencies give one combined projected weight. Hidden directions orthogonal to the contact in each eigenspace remain invisible. Conversely, equal $G,\nu$ give the same $b$ and the same squared projected lengths of $e$ at every frequency. In each active eigenspace identify the normalized projection of one contact with the other. The resulting isometry on the active spans intertwines the free frequencies and sends $e$ to its counterpart. Its action on occupation states intertwines $H_0$ and $P_e$, hence every $D_p$ on those modes. The unused orthogonal directions are free spectators in vacuum. Therefore even arbitrary visible controls in the common momentum band cannot distinguish such models with this preparation. Learning a spatial architecture from $g_0$ needs the additional assumptions of [Layer](Layer.md).

## 4. Finite data and what is stable

Suppose first that $G$ is calibrated exactly. Measure $H$ on a grid from zero to $T$, with maximum spacing $\Delta$, absolute errors at most $\eta$ and the known value $H(0)=0$. Integrate the piecewise linear interpolant against $P_r''$ over that interval and set the remaining integral to zero. Call the estimate $\widehat Y$. Then

```math
 \begin{aligned}
 |\widehat Y-Y|
 &\le B(r)=\frac{3\sqrt3}{2\pi r^2}
                \left(\eta+\frac{V\Delta^2}{8}\right)
          +\min\!\left(\frac{6rV}{\pi T},
                         \frac{2rV}{\pi m^2 T^3}\right),\\
 |\widehat L-L|&\le\min\!\left(1,\frac{\sqrt{B(r)}}{|a_2|}\right).
 \end{aligned}
 \tag{10}
```

Use $\widehat L=\Psi_G^{-1}(\widehat Y)$ after clipping $\widehat Y$ to $[0,V]$. The first tail bound can be used by itself if a numerical gap is unavailable. With a known gap one may further clip $\widehat L$ to $[0,e^{-mr}]$.

To prove (10), $|H''|\le V$ gives the interpolation error $V\Delta^2/8$ by the two-endpoint linear interpolation remainder. Direct differentiation gives

```math
 P_r''(t)=\frac{4r(3t^2-r^2)}{\pi(r^2+t^2)^3},\qquad
 \int_0^\infty |P_r''(t)|\,dt=2|P_r'(r/\sqrt3)|=
       \frac{3\sqrt3}{2\pi r^2}.
```

The tail uses $|P_r''(t)|\le12r/(\pi t^4)$ and $0\le H(t)\le\min(Vt^2/2,V/(2m^2))$. For the inverse, for $0\le y\le x\le1$,

$$
 \Psi_G(x)-\Psi_G(y)\ge |a_2|^2(x^2-y^2)\ge |a_2|^2(x-y)^2.
$$

Clipping cannot increase distance from the true answer. Tighter intervals follow by inverting both endpoints of the allowed $Y$ interval. If a data interval misses $[0,V]$ entirely, the assumptions and the stated errors conflict.

**Charging finite momentum and readout error.** The weak coefficient is a limit. With absolute error at most $\epsilon$ on $|C|^2$, use $2(1-|C|^2)/p^4$ as the estimate of $H$. By (3) one may take

```math
 \eta=\frac{2\epsilon}{p^4}
      +\frac{T^2}2\,\alpha(p,T)\big(2\sqrt V+\alpha(p,T)\big).
```

Here the first term must include packet, preparation and control errors in the coherence whenever relevant. A known gap gives $b\le G/m$. Weakening the pulse reduces the second error but amplifies the first. A small error on $H$ cannot be assumed from a qualitative observation of high coherence.

**Calibration uncertainty.** An interval for $F$ gives an interval for $G$ by monotone inversion in §1. If using a positive estimate $\widehat G$ with $|\widehat G-G|\le\delta$, add $`\sqrt3\,\delta/M^3`$ to $B$ and use the coefficient and inverse at $\widehat G$. Indeed $`\|A_{\widehat G}-A_G\|_2\le\sqrt3\,\delta/(2M^2)`$ by $\mathbb E X^4=3$. Parseval and Cauchy–Schwarz bound the sum of differences in absolute value of the squared coefficients by this norm times $2/M$. Use $V\le1/(4M^2)$ in the other bounds if needed. If arbitrarily small positive couplings are allowed, uniform resolution need not follow.

**Passing bounds to the resolvent.** With a known numerical gap, form lower and upper functions for $L$ by (10) and clipping, or use $0\le L(r)\le e^{-mr}$ wherever no reconstruction is trusted. Integrating the two functions in (9) gives intervals for both positive integrals. A strictly positive lower denominator gives an interval for their ratio. This does not give uniform precision on $f_0=1/g_0$ at high $s$, nor on the geometric parameters in [Layer](Layer.md). In particular, estimates can be poor near $r=0$ where (10) amplifies errors.

## 5. Two clocks identical at rest and separable at finite duration

Set $M=b=1$ in fixed units. Take two finite models with the following contact projections.

| Model | Frequencies $k_i$ | Squared projections $c_i^2$ | Weights $w_i^2$ | $g_0(1)$ |
| --- | --- | --- | --- | --- |
| A | $2$ | $1$ | $1$ | $1/5$ |
| B | $1,5$ | $3/4,1/4$ | $3/8,5/8$ | $5/13$ |

Both have $\mu=G=2$. They have identical inverse inertia $F=\mathbb E(1+X^2)^{-1}$ even if the bare inertia is varied together in both models, replacing 1 in the denominator by that inertia. At $M=1$, however, choose the single duration $t=\pi/2$. Model A excites energies $4n$ so every term of (3) vanishes in the weak limit. Model B already has a line at energy two from the first pair. Its contribution gives

```math
 R_{\rm A}(\pi/2)=0,\qquad
 R_{\rm B}(\pi/2)\ge |a_2|^2(3/8)^2\,4/\pi^2>1/800 .
```

Here $a_2=(1-2F)/\sqrt2$. For an elementary bound use

$$
 F-\tfrac12=\mathbb E\frac{(X^2-1)^2}{4(1+X^2)}
 \ge\frac{(\mathbb E|X^2-1|)^2}{8}=\frac1{\pi\exp(1)}.
$$

The absolute first moment is four times the standard normal density at one, by integration of the two tails and the zero signed mean. Thus $|a_2|^2\ge 2/(\pi^2\exp(2))$. Using $3<\pi<22/7$ and $\exp(1)<3$ proves the bound.

This difference survives a **finite** impulse. At $p=1/5$, $\alpha(p,\pi/2)<0.014$. The normalized amplitude in (3) is below $0.014$ for A and above $0.021$ for B. Converting back to the register gives

$$
 1-|C_{\rm A}|^2<2\cdot10^{-7},\qquad
 1-|C_{\rm B}|^2>3.9\cdot10^{-7}.
$$

These are small ideal contrasts. They give no guarantee of practical resolution. The finite impulse test does not identify the entire spectrum.

For a separate finite-window inversion take $r=1/4$, $T=12$, $m=1$, $\Delta=1/128$, $\eta=10^{-6}$ and exactly known $G$. The 1537 grid values include the known zero. With $V\le1/4$ and $|a_2|>7/50$, (10) gives Laplace error below $0.06$. The two true values differ by more than $0.13$,

$$
 L_{\rm A}(1/4)-L_{\rm B}(1/4)
 =e^{-1/2}-\tfrac38 e^{-1/4}-\tfrac58 e^{-5/4}.
$$

Thus even these conservative error intervals separate this pair. The stipulated errors apply to $H$. This grid example does not follow from using $p=1/5$ at every duration.

## 6. Reproduction and scope

Run `python contact.py` with Python 3 and assertions enabled. [The script](contact.py) proves the numerical inequalities in §5 by rational bounds, using alternating Taylor bounds for the three exponentials. It then carries out a separate floating-point illustration with the first 48 nonconstant even Hermite levels, combines coincident lines, samples $H$, integrates the linear interpolant in (7) and inverts the monotone series. Its final quadrature for (9) uses ideal transform values of the truncated illustration, independently of the finite grid. For a variance check at $M=1,G=2$ it uses $\mathbb E A^2=1/2$, obtained by integrating $\mathbb E[(X^2-1)A]=\mathbb E[X A'(X)]$ by parts. [The transcript](contact.txt) separates the inequalities from the quadrature.

The theorem concerns a single normalized positive mechanical contact, a rest vacuum, known units, fixed dynamics and coherent access to the clock. An unknown preparation, extra interacting contacts, a change in normalization or a different kinetic law may alter the inverse problem. The conclusion is a projected frequency measure and the point resolvent. The geometric interpretation and its counterexamples are developed in [Layer](Layer.md).
