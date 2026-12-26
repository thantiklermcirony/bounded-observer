# Reading velocity when a sharp line has disappeared

**Daniel John Murray · The Bounded Observer · R198 · 26 December 2026**

[Guide](README.md) · [Common geometry](Geometry.md) · [Four preparations](Four.md) · [Finite detector](Detector.md) · [Calculation](edge.py) · [Results](edge.txt)

A moving charge can have a response that grows without bound near an energy even though its weight at that exact energy is zero. In the model here, the coefficient of a logarithm contains the velocity. Opposite directions remove a common unknown strength. A difference of two measurements of the inverse response also removes an unknown bare energy.

R197 needed a modified long-wavelength coupling to permit sharp charged states. We now use a coupling proportional to the inverse square root of wave number and give up that sharp-state premise. This repairs the inconsistency for a scalar input coupled to one free radiation channel. The calculation does not derive a complete theory of charged particles and photons.

## 1 · Set the instrument inside a definite model

Use three dimensions and units calibrated by the radiation energy $|k|$. At fixed total momentum $p$ put

```math
 H=\begin{pmatrix}B&V^\dagger\\V&W\end{pmatrix},\quad
 W(k)=E(p-k)+|k|,\qquad
 E(p)=d\cdot p+\sqrt{m^2+p^T A p}.
```

Here $B$ is an unknown real bare energy. The free complement multiplies transverse fields with measure $d^3k$. Assume $m>0$, $A$ positive definite and $d^TA^{-1}d<1$. Write $u=k/r$, $r=|k|$, $v=\nabla E(p)$, $|v|<1$ and $\Pi_u=I-uu^T$.

The source is $V(ru)=r^{-1/2} g(p,r,u)\Pi_u j(p,ru)$ with square-integrable tails. Require smooth coefficients after removing the displayed power and $g_0(u)=g(p,0,u)$ nonzero in the tested directions. Assume continuity of the current at zero and charge conservation $k\cdot j=[E(p)-E(p-k)]\rho$, $\rho(p,0)=Q\ne0$. Taking all directions at zero gives $j(p,0)=Qv$. This requires one common vector limit of the unprojected current. The transverse field alone does not imply it.

For a unit input $b$ at the first component take $G(z)=\langle b,(z-H)^{-1}b\rangle$, $z=E(p)+i\eta$. Define

$$
 X(\eta)=\frac{\mathrm{Im}(1/G)}{\eta}-1,\qquad
 Y(\eta)=\frac{\mathrm{Re}(1/G)}{\eta}.
$$

Eliminating the complement gives $`X=\int |V|^2/((W-E)^2+\eta^2)\,d^3k`$, independent of $B$. A scalar return integrates every direction. Recovering a directional part $X_u$ per solid angle requires extra information. [Detector](Detector.md) addresses that distinction.

## 2 · The edge density

The excess energy $x=W-E$ increases strictly along a ray, with

```math
 x=r H_0,\qquad H_0=\int_0^1[1-u\cdot\nabla E(p-\theta r u)]\,d\theta,\qquad
 x'(r)=1-u\cdot\nabla E(p-ru)\ge1-|v| .
```

The inequality follows from convexity. At $r=0$ both $H_0$ and $x'$ equal $1-u\cdot v$. In the variable $x$ the directional coupling measure is $`x f_u(x)\,dx`$ where

```math
 f_u(x)=\frac{|g|^2|\Pi_u j|^2}{H_0\,x'(r)},\qquad
 \Gamma(u)=f_u(0)=|g_0(u)Q|^2\frac{|v|^2-(u\cdot v)^2}{(1-u\cdot v)^2}.
```

Consequently $`X_u=\int_0^\infty x f_u(x)/(x^2+\eta^2)\,dx`$. For fixed energy units

```math
 X_u(\eta)=\Gamma(u)\log(1/\eta)+O(1),\qquad
 X(\eta)=\Gamma\log(1/\eta)+O(1),\qquad \Gamma=\int\Gamma(u)\,d\Omega .
```

Indeed the integral with constant $f_u(0)$ on a fixed short interval gives the logarithm. The difference is bounded there since $f_u(x)-f_u(0)=O(x)$. The tails are integrable. Use uniform local bounds for the angular integral. Changing units changes the bounded part.

For isotropic limiting gain $g_0$ and $\beta=|v|$, direct angular integration gives

```math
 \Gamma=8\pi|g_0 Q|^2\left(\frac{\mathrm{atanh}\,\beta}{\beta}-1\right)
 =8\pi|g_0 Q|^2(\chi\coth\chi-1),\qquad \chi=\mathrm{atanh}\,\beta .
```

At zero speed use the continuous limit. Take the polar cosine $t$ along $v$ and decompose $\beta^2(1-t^2)/(1-\beta t)^2$ into $(\beta^2-1)/(1-\beta t)^2+2/(1-\beta t)-1$. The hyperbolic dependence has a familiar precedent in [Korchemsky and Radyushkin on velocity-dependent infrared factors](https://arxiv.org/pdf/hep-ph/9203222#page=6). The factor multiplying it here is specific to this model and measure. Its appearance does not establish a hyperbolic spatial universe.

## 3 · A resonance with zero atom weight

Write $`S=\int |V|^2/(W-E)\,d^3 k`$, finite at zero by section 2, and $D=E-B+S$. Then

```math
 G^{-1}=D-\eta^2\int\frac{|V|^2}{x(x^2+\eta^2)}\,d^3k
          +i\eta(1+X).
```

The correction to the real part divided by $\eta$ tends to $-\pi\Gamma/2$ by substituting $x=\eta t$ locally and bounding the tails. In particular $Y=D/\eta-\pi\Gamma/2+o(1)$. For $\Gamma>0$ let $L=\log(1/\eta)$ and $`A_\eta=-\eta\,\mathrm{Im}\,G`$.

* At $D=0$, the magnitude of $G$ is asymptotic to $1/(\eta\Gamma L)$ and $A_\eta\sim1/(\Gamma L)$.
* At $D\ne0$, $G\to1/D$ and $A_\eta\sim\eta^2\Gamma L/D^2$.

The score is a spectral average of $\eta^2/((E-\lambda)^2+\eta^2)$, so its limit is precisely the atom weight. Both settings give zero. For $D=0$ the putative outgoing eigenvector $V/x$ has divergent norm squared $`\int f(x)\,dx/x`$, yet the return diverges. This is the threshold resonance used in [Geometry](Geometry.md). At a blind direction or at rest the vanishing coefficient needs its own analysis.

## 4 · Two finite widths remove the bounded background

For $c>1$ use two widths at the same energy and momentum. Form

```math
 T_u(\eta,c)=\frac{X_u(\eta)-X_u(c\eta)}{\log c}
 =\int_0^\infty f_u(x)\,
 \frac{x}{\log c}\left[\frac1{x^2+\eta^2}-\frac1{x^2+c^2\eta^2}\right]dx.
```

The bracket with its prefactor is a probability density on the positive half-line. Its integral is one by the logarithmic primitive. Its first moment is $\pi(c-1)\eta/(2\log c)$ by writing $x^2/(x^2+a^2)=1-a^2/(x^2+a^2)$. Thus a global bound $|f_u(x)-\Gamma(u)|\le L_u x$ gives the finite guarantee

$$
 |T_u-\Gamma(u)|\le L_u\frac{\pi(c-1)\eta}{2\log c}.
$$

An unknown $L_u$ does not yield a numerical guarantee. If only a local bound is available up to $x=R$ and $`M_u=\int_R^\infty x f_u(x)\,dx`$ is bounded, add

$$
 \frac{(c^2-1)\eta^2}{\log c}
 \left(\frac{M_u}{R^4}+\frac{\Gamma(u)}{2R^2}\right)
$$

to cover the tail by $x^{-4}$ in the kernel difference. A known upper bound on $\Gamma(u)$ can replace it. Measurement errors in the two values of $X_u$ add after dividing by $\log c$. Changing the bare energy does not change the mathematical $X$. Finite precision on a small return, an uncertain edge, unresolved angular bins, or changing the coupling can alter the inference.

## 5 · The actual velocity information

If $|g_0(u)|=|g_0(-u)|>0$ and the transverse velocity is nonzero, put $F=\sqrt{\Gamma(u)}$ and $B'=\sqrt{\Gamma(-u)}$. The common numerator cancels.

$$
 u\cdot v=\frac{F-B'}{F+B'},\qquad
 \mathrm{atanh}(u\cdot v)=\tfrac14\log\frac{\Gamma(u)}{\Gamma(-u)} .
$$

Independent interval bounds on $F$ and $B'$ give a lower projection using the lower forward value and upper backward value and an upper projection from the opposite endpoints. [Recover.lean](Recover.lean) checks the scalar algebra. Blind pairs with two zeros supply no ratio. [Four preparations](Four.md) explains how to work around them. [Calibration](Calibration.md) treats unequal angular gains shared across preparations. A scalar return alone cannot separate these directions.

[The calculation](edge.py) checks the edge limits, the two-width error bound and the actual massive recoil law by direct integration. [Evidence](Evidence.md) tests the same angular dependence in a different physical setting, radiation from a change in motion. Its measured branching fractions are not measurements of this resolvent.
