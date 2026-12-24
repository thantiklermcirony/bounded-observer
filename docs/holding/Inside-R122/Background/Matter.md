[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R122/Background/Matter.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# When does a light horizon force finite clock error?

**Bounded Observer R122 · Conditional results for flat expanding cosmologies**

[Finite experiment](README.md) · [Arithmetic and trajectories](../../../../papers/records-2026-12-25/Inside-R122/Background/check.py) · [Transcript](../../../../papers/records-2026-12-25/Inside-R122/Background/check.txt) · [Selected Lean algebra](../../../../papers/records-2026-12-25/Inside-R122/Background/Background.lean)

A light signal may have only a finite distance left to travel in comoving coordinates. What does that imply for the clock that sends it?

* In three spatial dimensions the null energy condition places a sharp cubic upper bound on the remaining nonlinear clock phase. It needs no power law.
* The dominant energy condition gives tighter sharp bounds using the current expansion as well. Finite intervals supply a version that requires no observation of the infinite future.
* The reverse implication fails even for canonical scalar matter with a positive, decreasing, convex potential. Three examples have the **same asymptotic potential, slope and curvature to leading order** and three different outcomes. Gravitating dust and radiation can be present throughout.

These statements concern a homogeneous Einstein background and a specified clock comparison. The clock law is an input. The two are kept separate when the matter is dynamical.

## 1. Put light and the three-level clock on one scale

Use unit initial volume $V=a^d=e^u$ in $d\ge2$ spatial dimensions on the expanding branch. Proper time is $\tau$, $H=\dot a/a$, $\rho>0$ is total background energy density, $P$ is pressure, $w=P/\rho$. Take
$$
 C^2=\frac{d-1}{d\kappa},\qquad D^2=2\rho V^2,\qquad
 \frac{du}{d\tau}=\frac{D}{CV}=d H,\qquad
 \frac{d\log\rho}{du}=-(1+w).
$$
These are the flat Friedmann constraint and energy conservation. Assume the history extends to $u=\infty$. The null energy condition, $w\ge-1$, ensures infinite proper time because $H$ cannot increase. On the spatial covering space the comoving light distance traversed since a chosen slice $u_0$ is $C\xi$, where

```math
 h=\frac{1}{a\sqrt{2\rho}},\qquad
 \xi(u)=\int_{u_0}^u h\,du,\qquad
 I=\int_{u_0}^{\infty}\frac{V^2}{D^3}\,du
 =\int_0^{\xi_\infty}a^{3-d}h^2\,d\xi .
```

From $dH=\sqrt{2\rho}/C$ one obtains $h=1/(d C a H)$.

Why $I$? Take a rest clock with equally spaced levels $0,m,2m$ and fixed $A\ge0$. Its phase generator in logarithmic volume is $C\sqrt{D^2+A+2V j m}$, $j=0,1,2$. Put $x_j=\sqrt{1+(A+2Vjm)/D^2}$. The difference between the first and second adjacent gaps integrated over $u$ is exactly

```math
 \Delta=Cm^2\int_{u_0}^{\infty} \frac{V^2}{D^3}
 \frac{8\,du}{(x_0+x_1)(x_1+x_2)(x_0+x_2)}.
```

Rationalize twice as in the finite experiment. The last fraction lies in $(0,1]$. If $D^2\ge c V$ with $c>0$ and $V\ge1$, it is at least $(1+(A+4m)/c)^{-3/2}$. Thus $\Delta<\infty$ iff $I<\infty$ under this extra lower bound. The upper estimate requires no such lower bound. The same statements apply on a finite interval. Absolute phase and a correction linear in the energy cannot remove this second difference. R121 uses this integral for a stronger simultaneous-clock criterion involving a class of angle couplings. Here only the three-level formula is needed.

## 2. A sharp one-way result

The useful coordinate is the distance a light ray has already travelled. By the chain rule,
$$
 \frac{dh}{d\xi}=\frac{d\log h}{du}=\frac{1+w}{2}-\frac1d .
$$
The null energy condition says the slope is at least $-1/d$. Suppose $L=\xi_\infty$ is finite. Then $h(\xi)\le(L-\xi)/d$, since $h$ cannot fall faster and $\int^{L} d\xi/h=\infty$. More explicitly, any violation leaves a strictly positive lower bound for $h$ on the remaining interval. In particular $h\to0$ and $L\ge d h_0$, with $h_0=h(u_0)$.

For $d\ge3$, $a^{3-d}$ is nonincreasing. Integrating the slope bound gives
$$
 \boxed{\ I\le a_0^{3-d}\frac{L^3}{d^3},\qquad
 \Delta\le\frac{\kappa m^2}{(d-1)d^2}
             \frac{R_{\rm phys}^3}{V_0}\ },
 \qquad R_{\rm phys}=a_0 C L,\quad V_0=a_0^d .
$$
For $d=3$ just integrate $(L-\xi)^2/9$. For larger $d$, the same pointwise bound gives $a/a_0\ge(L/(L-\xi))$ by integrating $d\log a/d\xi=1/(dh)$. Insert both bounds to integrate a power $(L-\xi)^{d-1}$. Constant positive density attains equality for $I$. The phase bound approaches equality in the weak clock limit $A=0$, $m\to0$ after division by $m^2$. In three dimensions the coefficient is $\kappa/18$.

The dimension qualifier is sharp. With $D$ proportional to $V^\beta$ the light distance is finite iff $\beta>1-1/d$, and $I$ is finite iff $\beta>2/3$. In two dimensions $\beta=3/5$ gives a finite light distance and infinite clock cost with $w=-1/5$ inside the dominant energy range. This is a background statement, with no barotropic stability claim. For $d>3$, any $2/3<\beta\le1-1/d$ reverses the two outcomes. The interesting borderline is $d=3$.

## 3. Sharp bounds in three dimensions

Now assume the dominant energy condition $-1\le w\le1$. The slope in $\xi$ lies in $[-1/3,2/3]$. Given $h_0$ and a finite remaining $L$, the lowest and highest possible pointwise limits are
$$
 \max(0,h_0-\xi/3)\ \le h(\xi)\le\
 \min(h_0+2\xi/3,(L-\xi)/3).
$$
Since $`I=\int h^2\,d\xi`$, integration gives
$$
 \boxed{\ h_0^3\le I\le (3h_p^3-h_0^3)/2\le (L/3)^3,\qquad
 h_p=h_0/3+2L/9.\ }
$$
The upper profile has a stiff era $w=1$ until $\xi=L/3-h_0$, followed by vacuum $w=-1$. Its cost on the rising piece is $(h_p^3-h_0^3)/2$, and on the descending piece $h_p^3$. For the lower limit, descend at slope $-1/3$ to $\epsilon$, stay there for $L-3h_0$, then descend to zero. Its cost is $h_0^3+\epsilon^2(L-3h_0)$. The lower limit is attained for $L=3h_0$ only. Every such profile with positive interior reconstructs $u$ by integrating $1/h$ and $\rho=1/(2a^2h^2)$. The slope determines a conserved stress with the stated energy condition. These are sharp over piecewise continuous pressure histories. Smooth transitions approach the same extrema. Such bounds do not guarantee a particular microphysics for the stress.

**A finite observational check.** If the available data are only $h_0,h_1$ and traversed distance $C L_f$ at two finite slices, use
$$
 \max(0,h_0-\xi/3,h_1-2(L_f-\xi)/3)\le h(\xi)
 \le\min(h_0+2\xi/3,h_1+(L_f-\xi)/3).
$$
Squaring and integrating both piecewise linear envelopes bounds the clock cost through that interval. The limits follow by propagating the same slope inequalities from both ends. They use only the listed data. Fixing the log volume difference too adds the constraint $\int d\xi/h=u_1-u_0$ and may narrow them. For a calibrated history the sharper local prediction is $`d\Delta/d(C\xi)=m^2 h^2\,8/[(x_0+x_1)(x_1+x_2)(x_0+x_2)]`$.

## 4. When the converse works

For a single conserved barotropic fluid $P=P(\rho)$ satisfying the dominant energy condition and $dP/d\rho\ge0$, the density decreases to some $\rho_\infty\ge0$. The pressure has a finite limit by monotonicity and boundedness. Conservation forces $P_\infty=-\rho_\infty$ because $\rho+P$ has a limit and a positive limit would exhaust the density. If $\rho_\infty>0$, both integrals converge. Otherwise $P\ge0$ throughout the tail, so $`\rho\le{\rm const}\,V^{-1}`$ and both integrals diverge. This dichotomy applies also for a finite sum of separately conserved fluids of this kind. The nonnegative derivative condition is substantial. The asymptotic split into a constant and a nonnegative-pressure component is familiar in the barotropic dark-energy literature. [Linder and Scherrer](https://arxiv.org/abs/0811.2797).

An important alternative is canonical scalar matter. Its propagation speed is set by its kinetic term. The derivative of the background pressure with respect to density along one trajectory need not equal that wave speed squared. The argument for the barotropic converse does not apply. [Garriga and Mukhanov](https://arxiv.org/abs/hep-th/9904176).

## 5. A family of physically specified counterexamples

Let $`x=\sqrt{\kappa/2}\,\phi`$ for an ordinary canonical scalar $\phi$ with positive potential $U(x)$, and let a dot denote proper time. Include separately conserved matter with $\rho_i\propto a^{-3b_i}$, $1\le b_i\le4/3$. This permits both dust and radiation to gravitate. Use
$$
 r=\dot x/H,\quad z_i=\kappa\rho_i/H^2,\quad
 z=\sum_i z_i,\quad b=\sum_i b_i z_i,\quad e=-\dot H/H^2=r^2+b/2,
 \quad S=\kappa U/H^2=3-r^2-z .
$$
Use $x$ itself as a coordinate on a rolling branch and write $`\mu=-\tfrac12\,d\log U/dx`$. The Friedmann equation, conservation and $\ddot x+3H\dot x+\kappa U_x/2=0$ give
$$
 \frac{du}{dx}=\frac3r,\qquad
 \frac{dr}{dx}=\frac{3-r^2}{r}(\mu-r)+\frac b2-\frac{\mu z}r,\qquad
 \frac{dz_i}{dx}=\frac{2e-3b_i}{r}z_i .
$$
These conventions put the coasting exponential at $U\propto e^{-2x}$ and $r=1$. Scalar-field scaling solutions for pure exponentials have a long history. [Copeland, Liddle and Wands](https://arxiv.org/abs/gr-qc/9711068). The calculation below concerns perturbations of this borderline.

**An open set of allowed preparations.** Suppose $0.95\le\mu\le1.05$ on a tail. Start there with $0.9\le r\le1.1$, $z_i\ge0$, $z\le0.1$. Then $e\le1.21+1/15$, hence $z_i'\le-0.4z_i$. At $r=0.9$ the right-hand side of the $r$ equation is positive, and at $r=1.1$ it is negative, by substitution using $z\le b\le4z/3$. This traps the solution, keeps $S$ positive, and gives existence for all increasing $x$. Also $d\log(D^2/V)/du=1-2e/3>0$, so $D^2\ge cV$ for a positive constant on this tail. Energy is positive, the total pressure satisfies the dominant energy condition and the scalar principal part is the metric wave operator. These properties leave a separate problem of controlling inhomogeneous perturbations.

**The exact identity.** Write $\ell(x)=e^{2x}U(x)/U_0$ for a fixed positive normalization. From $h\propto1/(aH)$, $d\log h/dx=(e-1)/r$ and $d\log S/dx=2e/r-2\mu$. Consequently
$$
 \boxed{
 \frac{d}{dx}\log\frac{h\ell}{S}
 =-\frac{(r-1)^2+b/2}{r}.
 }
$$
The quantity on the right has a definite sign. It integrates departures from the coasting rate even when those departures alternate above and below it. The direct contribution from gravitating dust and radiation in this identity is integrable by the trap. This is a statement about the classical background.

## 6. The exponent contains a square

Take any fixed real $p,q,B$ and the smooth positive tail

```math
 U(x)=U_0 e^{-2x}x^p(\log x)^q\exp\!\left(B\frac{\sin x}{\sqrt x}\right).
```

For sufficiently large $x$ this potential is decreasing and convex. Indeed $\mu\to1$ and $U_{xx}/U=4\mu^2-2\mu'\to4$. The following asymptotic holds on every trapped trajectory with a positive constant $K$ depending on the initial data,
$$
 h(x)\sim K x^{-\sigma}(\log x)^{-q},\qquad
 \boxed{\sigma=p+B^2/10 .}
$$

**Derivation.** Write $f=r-1$. Then
$$
 \mu-1=-\frac{B\cos x}{2\sqrt x}+O(x^{-1}),\qquad
 f'=-k(x)f+k(x)(\mu-1)+O(z),\qquad k(x)=\frac{3-r^2}{r}.
$$
The trapping interval bounds $k$ above and strictly away from zero. Variation of constants gives $f=O(x^{-1/2})$. For this estimate split the exponentially damped convolution at $x/2$. The early contribution is exponentially small, the late part bounded by a constant times $x^{-1/2}$. Hence $k=2+O(x^{-1/2})$ and
$$
 f'+2f=-B\cos x/\sqrt x+O(x^{-1}),\qquad
 f=-\frac{B(2\cos x+\sin x)}{5\sqrt x}+O(x^{-1}).
$$
The second expression follows by substitution and the same convolution estimate for the remainder. Therefore
$$
 \frac{f^2}{r}
 =\frac{B^2}{10x}
 +\frac{B^2}{50x}(3\cos(2x)+4\sin(2x))+O(x^{-3/2}).
$$
The oscillatory terms have convergent improper integrals by integration by parts. The remainder is absolutely integrable. Thus the accumulated nonnegative term in section 5 equals $(B^2/10)\log x$ plus a constant and a vanishing remainder. Since $S\to2$, integrating the exact identity proves the asymptotic. This establishes the exponent analytically without fitting a finite-time power law.

As $du/dx\to3$, the two tests are now ordinary integral comparisons.

| Quantity finite | Exact condition for this family |
|---|---|
| Clock cost $\int h^3du$ | $\sigma>1/3$, or $\sigma=1/3$ and $q>1/3$ |
| Light distance $`C\int h\,du`$ | $\sigma>1$, or $\sigma=1$ and $q>1$ |

In particular set $p=q=0$ with the same $U_0$. All three examples below have $U/(U_0e^{-2x})\to1$, $U_x/U\to-2$ and $U_{xx}/U\to4$. Each has $r\to1$ and $w\to-1/3$.

| Ripple coefficient $B$ | Exponent | Clock error | Remaining comoving light distance |
|---|---:|---|---|
| $0$ | $0$ | Unbounded | Infinite |
| $\sqrt5$ | $1/2$ | Finite | Infinite |
| $4$ | $8/5$ | Finite | Finite |

The integrated slope correction can therefore change the answer even when the potential itself becomes indistinguishable in **relative** size from the same exponential. With $B=0,p=1/2,q=0$ there is also a nonoscillating realization of the mixed case.

**No finite prefix settles the classification in this matter class.** Choose a common exponential up to some large $X$, then multiply $B$ in the exponent by a smooth step from zero to one over $`X<x<X+1`$. A fixed smooth step with bounded first and second derivatives keeps the perturbation and both derivative corrections $O(X^{-1/2})$ throughout that transition. For large $X$ the trap and convexity still hold. The three models can agree exactly through any given finite prefix of this exponential trajectory with the same dust and radiation, and retain the three different future classes. The finite experiment can probe the assumed dynamics on its interval. It cannot certify an event horizon from a finite run.

## 7. Limits of the construction

The clock comparison uses the classical expansion history as the supplied $D(u)$. For an evolving scalar that insertion is conditional. Quantizing the scalar along with the clock would introduce another momentum operator, and different branches could alter the scalar trajectory. The trap permits small conserved material loads without changing either asymptotic classification. It does not prove preservation of coherence or the same phase law in that enlarged quantum model. The [endpoint experiment](README.md) avoids this particular substitution by using conserved coefficients and a supplied vacuum density, with different control assumptions.

The [script](../../../../papers/records-2026-12-25/Inside-R122/Background/check.py) verifies 250 rational piecewise histories, including the endpoint envelope cost. It directly evolves the scalar, dust and radiation with initial fractions $z_{\rm dust}=z_{\rm rad}=0.05$ at $x=100000$ and two extreme initial velocities. It integrates the expansion and the nonnegative term independently and checks the logarithmic identity. After four periods of settling, it measures the change of the nonnegative integral divided by the change in $\log x$ over 128 periods. These deterministic numerical checks illustrate a regime already far down the prescribed tail. The asymptotic proof is separate. No cosmological data were fitted.
