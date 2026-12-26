# Can radiation from both particles reveal the single-particle comparison?

**Daniel John Murray · The Bounded Observer · R201 · 26 December 2026**

[Guide](README.md) · [Calculation](interference.py) · [Recorded run](interference.txt)

Two identical charges can almost cancel one another's leading radiation. Yet the **shape** of what survives carries the discrepancy tested in R200. Three circles of angular data suffice for an explicit inversion. With opposite charges and matching dispersions, four integrated soft exponents instead recover the signed difference exactly. Both results are conditional on the radiation law and access to the specified events. Neither asserts that the difference vanishes in nature.

## The target

Use a calibrated light cone with speed one. At momentum $p$ let the one-body energy $E$ be $C^3$ with velocity $v=\nabla E(p)$ of magnitude below one and positive definite Hessian $H$. At fixed small excess $\delta$ above $2E(p)$ choose incoming and outgoing pairs $p\pm t_x x$ and $p\pm t_y y$ with that same total energy. Use independent directions $x,y$. Then $t_x^2=\delta/(x^THx)+o(\delta)$, and similarly for $y$.

Write $\gamma=(1-|v|^2)^{-1/2}$ and $L=\gamma\Pi_\perp+\gamma^2\Pi_\parallel$ with projections relative to $v$ and $L=I$ at zero. Define

```math
 a_x=\frac{LHx}{\sqrt{x^THx}},\qquad
 A=a_xa_x^T-a_ya_y^T,\qquad
 \Delta=\mathrm{tr}\, A=|a_x|^2-|a_y|^2 .
```

For a single transverse record the squared distance of the two member currents, integrated over angles, is $(32\pi/3)\delta |a_x|^2+o(\delta)$, as follows below. Constant positive gain and fixed log frequency width multiply this by a common factor. The R200 comparison asks whether $\Delta=0$. If it vanishes for all comparisons on a connected open patch, then $L^2=\gamma^2(I+\gamma^2vv^T)$ gives $HL^2H=cH$ by polarization. Consequently $D_p(\gamma v)=(c/\gamma) I$. Equality of mixed derivatives forces the scalar constant in three dimensions. Integrating twice in succession gives $E(p)=b+\sqrt{m^2+|p-p_0|^2}$ with $m>0$. Comparing three basis directions and their three pairwise sums to a common reference suffices at each center.

## The radiation input

At fixed hard endpoint assume a soft number density per solid angle and per logarithmic frequency interval, normalized to that hard channel, of the form

$$
 \kappa\left|\sum_j s_j F_n(v_j)\right|^2,\qquad
 F_n(w)=\frac{(I-nn^T)w}{1-n\cdot w}.
$$

Here $\kappa>0$ is calibrated, $s_j$ is the charge in chosen units with incoming sign reversed, and $\sum s_j=0$. All moving charged participants must be accounted for. For precedents see [the four-leg soft current, Appendix A](https://arxiv.org/pdf/hep-ph/9208211#page=18) and [Weinberg's inclusive exponent, equations 19–22](https://arxiv.org/pdf/1903.11168#page=8). Applying this current to general dispersions is an additional hypothesis. Take the soft limit at fixed endpoint before decreasing $\delta$. An integrated exponent alone contains less information than an angular measurement.

Rebin the angular data by the cone transformation sending $v$ to zero. This is a change of variables in the current formula. It requires no transformation law for material momentum. In the time-positive Minkowski pairing put $N=(1,n)$ and $U_j=(1,v_j)$. The vector $J=\sum s_j U_j/[U_j,N]$ is orthogonal to $N$ and the squared current equals $-[J,J]$. Under a cone boost $B$ write $BN=dN'$ and normalize $BU_j$ back to time component one. Then $J'=dBJ$ and the solid angle transforms by $d^{-2}$, seen by differentiating $BN=dN'$ along the sphere and taking squared lengths. The current squared times the angular measure is preserved after rebinning. The velocity map is

$$
 T_v(w)=\frac{\Pi_\perp w/\gamma+\Pi_\parallel w-v}{1-v\cdot w},
 \qquad DT_v(v)=L .
$$

In this chart $u_{x,\pm}=T_v(\nabla E(p\pm t_x x))=\pm t_x LHx+t_x^2 c_x+o(t_x^2)$ with a common second-order vector $c_x$. Thus the difference of the member currents has leading term $2\sqrt{\delta}(I-nn^T)a_x$. Integrating its squared norm proves the single-record formula above.

## Like charges · extracting the discrepancy from a single transition

Take two unit positive charges. Expanding the **sum** of the two member currents on each side cancels the linear term. The incoming sum minus the outgoing sum is

```math
 \delta (I-nn^T)(b_*+2An)+o(\delta),\qquad
 b_*=\frac{2c_x}{x^THx}-\frac{2c_y}{y^THy}.
```

Divide the angular density by $\kappa\delta^2$ and take the limit. The result is

```math
 I(n)=|b_*+2An|^2-(n\cdot b_*+2n^TAn)^2 .
```

The nuisance vector includes third derivatives of the unknown dispersion. Along any great circle **only** $-4(n^TAn)^2$ can contribute a fourth harmonic. Terms of degree at most three drop out exactly.

Choose orthonormal $e,f$ spanning $a_x,a_y$ and normal $g$. Only the plane is needed, accessible from the limiting directions of the two velocity differences in this chart. For each ordered pair $u,w$ take nine equally spaced angles $\theta_j=2\pi j/9$ and form

```math
 Z_{uw}=\frac29\sum_{j=0}^8 I(u\cos\theta_j+w\sin\theta_j)e^{-4i\theta_j},
 \qquad C_{uw}=\mathrm{Re}\,Z_{uw}.
```

**Inversion.** With 27 angular samples in the limiting profile,

$$
 \boxed{\quad \Delta^2=-4(C_{eg}+C_{fg})+C_{ef}-|Z_{ef}| .\quad}
$$

To verify it, the nine-point Fourier sum is exact for modes up to order four. Write the restriction of $A$ in the plane as a symmetric matrix with diagonal $h+s,h-s$ and off-diagonal $t$. Since $Ag=0$, $C_{eg}=-(h+s)^2/2$ and $C_{fg}=-(h-s)^2/2$. In the plane $n^TAn=h+s\cos 2\theta+t\sin 2\theta$, giving $C_{ef}=-2(s^2-t^2)$ and $|Z_{ef}|=2(s^2+t^2)$. Substitution leaves $4h^2$. This tests equality even if the incoming and outgoing labels are exchanged.

**If the plane is unknown**, 45 fixed angular samples determine the full limiting profile. Use five distinct interior values of polar cosine and nine equally spaced azimuths at each latitude. For azimuthal order $k$, divide the Fourier coefficient by polar sine to power $|k|$. The result is a polynomial in polar cosine of degree at most $4-|k|$, by expanding each monomial of $I(n)$. Interpolation recovers it.

The full profile uniquely determines the squared gap. If two matrices give the same fourth spherical harmonic, the difference of their squared quadratic forms is divisible by $n\cdot n$ as a polynomial in three real variables, by harmonic decomposition of degree four. This irreducible quadratic must divide one of the two factors in the difference of squares. The matrices therefore agree up to sign and an additive scalar matrix. Each difference of two independent rank-one positive matrices has one positive, one negative and one zero eigenvalue. Its middle eigenvalue fixes the scalar shift to zero.

**A failure of integrated data.** At a zero-velocity center take quadratic energy, $x,y$ along the first two axes and $H=\mathrm{diag}(a,b,1)$. Then $`b_*=0`$ and $A=\mathrm{diag}(a,-b,0)$. The sphere integral is $(16\pi/15)[3(a^2+b^2)-(a-b)^2]$ by the second and fourth moments of the unit sphere. Both $(1,1)$ and $(\sqrt{3/7},2\sqrt{3/7})$ give the same integral. Their squared gaps are zero and $3/7$. Thus a single integrated leading coefficient can hide failure of the comparison.

## Opposite charges · a signed test at finite separation

Suppose both charge signs have the same dispersion and their elastic channel is available. Write $X=F(v_{x,+})-F(v_{x,-})$ with positive charge on the first member and negative on the other. Define $Y,Z$ similarly, using a third split at the same total energy and momentum. The norm here includes angular integration. For an outgoing assignment $z$ or the reversed assignment $-z$, the integrated exponents are $`B(x,\pm z)=\kappa\|X\mp Z\|^2`$ if the inclusive exponent equals the integrated current coefficient. Therefore

```math
 \frac{B(x,z)+B(x,-z)-B(y,z)-B(y,-z)}{2\kappa}
 =\|X\|^2-\|Y\|^2 .
```

This identity holds pointwise as well. It requires no small-splitting expansion and no estimate of the reference current. Intensities must be normalized separately for the four hard channels. If an assignment is forbidden or the experiment combines signs without resolving them, the subtraction is unavailable.

## Resolution, failure conditions and replay

* For like charges a uniform absolute error $\eta$ in each normalized angular sample changes every complex coefficient by at most $2\eta$. The inversion then has absolute error at most $20\eta$. A value above this tolerance excludes zero under the premises. Include the finite-splitting bias, plane error, detector acceptance, recoil and soft extrapolation in $\eta$. Raw absolute density errors must be small on the scale $\kappa\delta^2$. With only $C^3$ regularity the asymptotic argument gives no universal finite bias bound.
* For opposite charges, error at most $\epsilon$ in each exponent gives error at most $2\epsilon/\kappa$ in the squared-norm difference. Here the signal for nonzero $\Delta$ is of order $\delta$. Both protocols require adequate scattering support, independently calibrated kinematics and a common current law. Extra unmeasured currents or unknown angular gain can imitate a fourth harmonic.
* The [synthetic replay](interference.txt) varies the plane and nuisance vector over 512 settings. It also starts from the exact laboratory current of the quadratic dispersion at $v=(0.6,0,0)$ and rebins by aberration. For perpendicular and parallel splits the predicted squared gap is $0.77247620$. The inversion yields $1.51837606$ at $\delta=0.01$ and $0.77313620$ at $\delta=0.000009765625$. The large first bias illustrates why taking a single finite reading as the limit can mislead.

This is an inference from a family of radiation data. It supplies no physical channel converting individual records, no guarantee of measurable event rates and no experimental confirmation. The quadratic example shows explicitly that the stipulated radiation law can coexist kinematically with a nonzero discrepancy.
