[All studies](../../ORDER.md) · [Original source](../../collection/Origin/Basin.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Which past follows from today's chosen phase?

[Chapter guide](README.md) · [The specified background](../Return-Field/Repair.md) · [Earlier obstruction](../Selection/Attractor.md) · [Integer checks](../../collection/Origin/basin.py) · [Output](../../collection/Origin/basin.txt)

**The decimal example runs into a kinetic singularity. A neighbouring example can spend arbitrarily long near the top of the potential.** Holding all other inputs fixed, a relative increase of less than $4\times10^{-12}$ in the parameter $C$ suffices to reach a solution approaching a hilltop in the infinite proper-time past. These statements follow from the same classical equations. The precision of the distance fit cannot select between them.

For the exact decimal inputs, above $1+z=10600$ no uninterrupted accelerated expansion lasts as much as **0.416 e-folds**. One e-fold is a factor of $e$ in the scale factor. The earliest accelerated episode ends in forward time at $1.08\times10^8<1+z<1.16\times10^8$, with $`211<H/(1+z)<238`$ in inverse ruler units. Tracing backwards, the first $H=m$ occurs at $2.46\times10^8<1+z<3.30\times10^8$. The result uses an angle estimate that skips **454,106,935,316 full oscillations** with a bounded error, then encloses only 22 more radians.

All claims are about extrapolating [Chapter 28's homogeneous model](../Return-Field/Repair.md) with no new sources or transitions. Near a classical singularity that extrapolation may cease to be physical. No claim about a quantum initial state is required.

## 1. The two possible pasts

Use the expanding root and $y=a_0/a$. Set $m=10^{11}$, $A=0.00080594$, $C=0.00034124$, $\lambda=A/m^2$, $h=H/m$, $w=v/m$, $s=\sin\alpha$, $c=\cos\alpha$, $r^2=w^2+s^2=2e/m^2$. Today $\alpha=0$, $w=\sqrt{3C}/m$. In **backward** time $\tau=m(t_o-t)$ the exact system is

$$
 \alpha'=-w,\quad w'=3hw+sc,\quad h^2=\lambda+r^2/3,\quad
 h'=w^2,\quad (\log y)'=h.
 \tag{1}
$$

Forward acceleration means $h^2>w^2$. If $h$ stays bounded into the past, the orbit exists indefinitely on the phase cylinder. Its limit set is compact and invariant. Since $h$ has a limit, every orbit in that set has $w=0$ throughout and hence $sc=0$. The positive present energy excludes the potential minimum. The past must therefore approach the top $r=1$.

Otherwise $r$ crosses 1. The exact energy law gives

$$
 \frac{d(r^2 y^{-6})}{d\log y}=-6s^2y^{-6}.
$$

Once $r_b>1$ at $y_b$, $r^2\ge1+(r_b^2-1)(y/y_b)^6$ at earlier times. So $r^2 y^{-6}$ tends to a strictly positive limit. Kinetic energy dominates, $H$ grows as a positive constant times $y^3$, and $\int^\infty dy/(yH)$ is finite. The background curvature diverges. To decide which case applies we need the phase as well as the energy.

## 2. Skipping the oscillations while retaining their phase

Up to $h_b=0.03$ the orbit stays in the first well with $c>0.998$. It must reach that level by §1. Write $\theta$ for the continuous angle starting at zero with $w=r\cos\theta$, $s=-r\sin\theta$. Put $f=w^2/r^2$, $g=ws/r^2$. Then

$$
 \theta'=c+3hg>0,\quad f'=2g(c+3hg),\quad
 g'=-(2f-1)(c+3hg).
$$

Define

$$
 F(h)=\frac{1}{3\sqrt\lambda}\log\frac{h+\sqrt\lambda}{h-\sqrt\lambda},
 \qquad Q=F(h)+\theta-g .
$$

Since $dF/d\tau=-2f$, the large changes cancel,

$$
 Q'=-2f(1-c)+6hfg.
$$

To keep the residual bounded over all the cycles, remove the derivative of $3hf^2/2$ and use $`dh=r^2f\,d\tau`$. With $F_o=F(h_o)$ the result is

$$
 Q-F_o=-\frac32 h(1-f^2)+\int_{h_o}^h
 \left[(1-f)\left(\frac12-\frac92 f\right)
 +(1-f)\left(1-\frac2{1+c}\right)
 +\frac{6hg(1-f)}{1+c}-\frac{18\lambda g^2}{r^2}\right]dh .
 \tag{2}
$$

The identity is valid through isolated zeros of $f$ by continuity in time. The quadratic in the first term has absolute value at most $8/9$ on $0\le f\le1$. For the last term, $g^2\le1/4$ and $r^2\ge3(h-\sqrt\lambda)^2$ give an integrated bound $1.5\lambda/(h_o-\sqrt\lambda)<3\times10^{-12}$. The integral in (2) has absolute value below **0.029**. Thus $|Q-F_o|<0.074$ throughout, improving to 0.029 at a minimum of the potential.

The [integer calculation](../../collection/Origin/basin.py) evaluates the following expression with a geometric remainder after 200 terms,

$$
 F_o=\frac{2m}{3\sqrt{A+C}}
 \sum_{j=0}^\infty\frac{(A/(A+C))^j}{2j+1}.
$$

It encloses $\pi$ by the alternating arctangent series in $16\arctan(1/5)-4\arctan(1/239)$. For $k=454106935316$ it gives

$$
 23.397507 < F_o-2\pi k < 23.397508 .
$$

At $h_b$, $F(h_b)<22.223$. Since $\theta-g=\theta+\sin\theta\cos\theta$ is strictly increasing as a function of angle, (2) guarantees passage through $\theta=2\pi k$ before that level. At this selected crossing, $g=0$, $f=1$, $`0.028<h<0.03`$. Both $F(h)$ and $Z=2/(\sqrt3 r)$ lie between $2/(3h)$ and $2/[3h(1-\lambda/h^2)]$, differing by less than $10^{-15}$ there. Hence

```math
 23.366<Z_*<23.429 .
```

## 3. The redshift at that crossing

The energy scales very nearly as dust up to this step, but extrapolating the earlier numerical error of Chapter 28 would be unjustified. Instead differentiate directly,

$$
 \left(\log\frac{r^2(1+3hg)}{y^3}\right)'=
 \frac{3h'g+3h(1-c)(2f-1)}{1+3hg}.
$$

The endpoints have $g=0$. For a bound on the second term use

```math
 \int h\alpha sc\,d\tau=
 \left[h\alpha w+\tfrac32 h^2\alpha^2\right]_{\rm start}^{\rm end}
 +\int h\,dh+\int(-\alpha w-3h\alpha^2)\,dh .
 \tag{3}
```

This follows by differentiating $\alpha w$ and using $\alpha'=-w$. The last integrand is at most $w^2/(12h)\le h/4$ by completing the square. The endpoint term vanishes now, so $\int h s^2 d\tau\le5h_b^2/(8\cdot0.998)$ because $\alpha s\ge s^2$. Also $\int hw^2d\tau\le h_b^2/2$. Using $1-c=s^2/(1+c)$ yields

```math
 \left|\log\frac{r_*^2}{r_o^2 y_*^3}\right|<0.05,\qquad
 28200000<y_*<29300000 .
```

From $y=10600$ through this crossing, acceleration requires $\cos^2\theta<1/3+\lambda/r^2$. By [the earlier energy bound](../Return-Field/Repair.md) and monotonicity, $\lambda/r^2<10^{-11}$ there. Each such interval spans less than 1.26 radians and $d\log y/d\theta\le0.03/(0.998-0.045)$. Every one lasts less than 0.04 e-folds.

## 4. The remaining 22 radians

Reset the angle to zero at the selected crossing. Let $`N=\log(y/y_*)`$, $\xi=\sqrt{1+9\lambda Z^2/4}$. While $c>0$ and $\theta'>0$,

$$
 D=\sqrt{1-\frac{4\sin^2\theta}{3Z^2}}
       -\frac{2\xi\sin\theta\cos\theta}{Z},\qquad
 \frac{dZ}{d\theta}=-\frac{2\xi\cos^2\theta}{D},\qquad
 \frac{dN}{d\theta}=\frac{2\xi}{3ZD}.
 \tag{4}
$$

Here $D=\theta'$ and $1\le\xi\le1+10^{-18}$ for $Z\le24$. Equation (4) can continue through $r=1$ provided the actual field has not yet reached the maximum of the potential. Both required inequalities are checked at every step.

The offline calculation uses outward integer bounds at scale $S=10^{18}$, with angular step $d=1/4096$. For clarity, the enclosure works as follows.

1. For an incoming interval $[Z_l,Z_h]$, try the whole-step range $[Z_l-8d,Z_h]$. Enclose the square root using integer square roots, then check $D>0$ and $|dZ/d\theta|<8$ on that range. A first exit from it is impossible by monotonicity and the derivative bound. Advance both variables with the lower and upper rates times the step. Every division in the bounds rounds outwards.
2. Enclose sine and cosine around each cell midpoint with radius $d/2+10^{-10}$. The first midpoint and one-step rotations use Taylor polynomials through orders five and six, each coordinate in error by less than $2/S$ including rounding. A rounded rotation adds at most $10/S$ to the Euclidean norm error while the approximate vector has norm below two. This follows by comparison with an exact orthogonal rotation. Induction through 90,112 steps keeps the error below $10^{-10}$.
3. Flag every cell where $\cos^2\theta$ could be below $(1+10^{-12})/3$, which is above the acceleration threshold throughout this sweep. Within each run, also locate a cell with $\cos^2\theta<1/3$ throughout. Sum upper bounds on $dN$ over the entire run, including uncertain edge cells. The forward end of acceleration is on its smaller-angle side. At a crossing the derivative of $\cos^2\theta$ has magnitude greater than 0.9, whereas the correction $\lambda/r^2=3\lambda Z^2/4$ varies by less than $10^{-20}$ per radian. There is a unique crossing on each side.

[All seven intervals](../../collection/Origin/basin.txt) last less than 0.416 e-folds each. The earliest in forward time ends with $`2.612<Z<2.720`$, $`1.349<N<1.373`$, and $`0.245<h<0.256`$. This gives the redshift and $H/y$ in the opening paragraph. The corresponding $aH$ in unit-sphere coordinates is $a_0 H/y$, with $a_0=1/\sqrt{10^{-7}}$.

At angle 22 the enclosure gives $`1.112<Z<1.254`$, $`2.002<N<2.082`$ and $\cos\theta<-0.9999$. Thus $`2.08\times10^8<y<2.36\times10^8`$, $h<0.60$ and $|w|>0.92$. From here to the past

```math
 \frac{d|w|}{d\tau}\ge3h|w|-\tfrac12\ge\sqrt3\,w^2-\tfrac12>0 .
```

Acceleration is impossible since $2w^2>1+3\lambda$. Also $d\log|w|/d\log y>1.95$ while $d\log h/d\log y\le3$. At $h=1$ one has $|w|<\sqrt3$. These inequalities give the two bounds on the first backward $h=1$ in the opening. They force the kinetic branch of §1.

## 5. Why a tiny change of the input can give a different past

Changing $C$ here changes the present normal velocity only. It leaves the phase-plane vector field (1) unchanged. At $h=0.03$ the lifted phase $\theta-g$ depends continuously on the initial velocity. Strict monotonic increase of $h$ guarantees continuity of the hitting time even at an isolated zero of $w$. Moreover,

$$
 \frac{dF_o}{d\log C}=-\frac{m}{3\sqrt{A+C}}.
$$

Increasing $C$ by a relative $4\cdot10^{-12}$ changes $F_o$ by more than $\pi+2(0.074)$. By (2) the phase at $h=0.03$ sweeps more than $\pi$ in the variable $\theta-g$. Conversely, relative variations of at most $10^{-16}$ change $F_o$ by less than 0.0001, within the spare margins of the chosen-crossing enclosure.

At the top use $x=\pi/2-\alpha$ and $u=dx/d(mt)$ in **forward** time, so $w=-u$. The equations are

$$
 \dot x=u,\qquad \dot u=\sin x\cos x-3hu,\qquad
 h^2=\lambda+(u^2+\cos^2 x)/3.
$$

Here dots refer to $mt$. At $x=u=0$, $h_t=\sqrt{\lambda+1/3}$. The eigenvalues are $(-3h_t\pm\sqrt{9h_t^2+4})/2$, of opposite sign. The [unstable manifold theorem](https://jmahaffy.sdsu.edu/courses/f21/math537/beamer/meth_ave.pdf#page=14) gives a downhill branch asymptotic to this saddle in the past. Forward energy loss keeps it below the barrier and forces it to approach the minimum by the same invariant-set argument as §1. Thus it crosses $h=0.03$. Reflection in the minimum gives another such branch with angle shifted by $\pi$. Since $\theta-g$ also advances by $\pi$ under that shift, the continuous sweep must meet one of them. This proves existence of a neighbouring $C'$ with an arbitrarily long accelerated past. It gives no probability for that preparation.

A further qualification matters in this closed geometry. On the infinite-past hill branch $H$ tends to a constant while $1/a^2$ diverges. The spatial curvature and the marker stress cancel in the expansion equation, but the spacetime does not become regular de Sitter space. For instance its scalar curvature $6(\dot H+2H^2+1/a^2)$, here using proper time, diverges as $a\to0$.

## 6. How narrow is a long stay near the hill?

Use the box $|x|,|u|\le0.05$, in which $`0.575<h<0.58`$. Consider two trajectories starting at the same $x$ and staying inside for at least $L$ e-folds **backwards**. Order them so their difference $X$ in $x$ starts at zero with $X'(0)=|\delta u|>0$ in backward time. By averaging the Jacobian on the segment between the two trajectories,

$$
 X''=a X+b X',\qquad
 a\ge0.99,\qquad b\ge1.72 .
$$

Indeed the coefficients before averaging are $\cos(2x)+u\sin x\cos x/h$ and $3h+u^2/h$. Both $X,X'$ stay positive for positive times. Comparison with coefficients $2.17\cdot0.45$ and $2.17-0.45$ gives

$$
 X(\tau)\ge |\delta u|\frac{e^{2.17\tau}-e^{-0.45\tau}}{2.62}.
$$

Both are still inside at $\tau=L/0.58$, so $X\le0.1$. For $L=60$ this bounds the allowed width in $u$ at fixed $x$ by **$10^{-98}$**. This is a local velocity width for remaining in that particular box. It is neither a probability nor a bound of the same size on $C$.

## 7. The exit scale on the neighbouring hill branch

Here are independent bounds for use when testing the **alternative** hill history. Orient $x$ downhill. If the trajectory leaves through $x=0.05$ after at least three e-folds in the box, its velocity satisfies

$$
 0.397\sin x < u < 0.459\sin x .
$$

To see this let $\gamma$ be the positive eigenvalue, between 0.4568 and 0.4569. The difference $u-\gamma x$ decays with rate $3h+\gamma>2.17$ and forcing $\sin x\cos x-x+3\gamma(h_t-h)x$. The forcing is bounded by $2(0.05)^3/3+0.457(0.05)^3/1.15$, and the initial magnitude by 0.073. Integrating for at least $3/0.58$ time units proves the velocity bounds.

They persist until the first forward end of acceleration. On $u=b\sin x$, the derivative of $u-b\sin x$ is

$$
 \sin x\big[(1-b^2)\cos x-b\sqrt{3(\cos^2 x+b^2\sin^2 x+3\lambda)}\big] .
$$

At the upper boundary it is negative. At the lower boundary while $2u^2\le\cos^2 x+3\lambda$, $\cos^2 x>0.23$ and the square root divided by $\cos x$ is below 2.1214, giving a positive derivative. The increasing $x$ must reach the acceleration boundary before $\pi/2$. There $u=h$, and substitution yields $`0.599<r<0.667`$ and $`0.345<h<0.386`$. Integration of $`h\,dx/u`$ between the box and this exit gives 3.5 to 4.7 e-folds, using $\cos x/\sqrt3\le h<0.58$, $\sin x_{\rm exit}>0.83$ and $\tan(x_{\rm exit}/2)<0.60$.

For the redshift bound on the neighbouring solution, return to backward time and the well about today's minimum. Up to this exit $r\le0.667$, $c>0.744$, $|\alpha|\le1.10|s|$. Put $q=\alpha w/r^2$, $d=(s^2-\alpha sc)/r^2$. Then $|q|\le0.55$, $0\le d\le1.10^3 s^2/3$ by $|\sin\alpha-\alpha\cos\alpha|\le|\alpha|^3/3$, and

$$
 \left(\log\frac{r^2(1+3hq)}{y^3}\right)'=
 \frac{3h'q-3hd}{1+3hq}.
$$

At the exit $\alpha w<0$, $|w|=h$, $|\alpha|<2/3$. Thus the endpoint term of (3) is nonpositive. Also $1+3hq<0.514$ there since $|\alpha|\ge|s|>1.414h$. Write $D_\pm=1\pm3(0.386)(0.55)$. The integrated $q$ term lies between $\log D_-$ and $\log D_+$ by monotonicity in $q$. The remaining integral costs at most $1.10^3(5/8)(0.386)^2/(0.744 D_-)<0.459$ by (3). Therefore

$$
 \frac{D_-(1-0.459)}{0.514} <
 \frac{r_{\rm exit}^2}{r_o^2 y_{\rm exit}^3}
 < \frac{D_+}{D_-}.
$$

For $C\le C'\le C(1+4\cdot10^{-12})$ this implies **$`9.1\cdot10^7<y_{\rm exit}<2.25\cdot10^8`$`** and **`$`153<H_{\rm exit}/y_{\rm exit}<425`$** if the long hill branch is used.

## Replay

Run `python basin.py` with assertions enabled. It needs only the Python standard library. The series margins, step enclosures, threshold tests and endpoint inequalities use integers and exact fractions. Decimal formatting in [basin.txt](../../collection/Origin/basin.txt) is for display. The dynamical identities, bounds between steps and existence arguments are given here for review.
