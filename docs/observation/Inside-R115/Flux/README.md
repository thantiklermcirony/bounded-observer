[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R115/Flux/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# When a local wave measurement can give the wrong answer

[R115](../README.md) · [Field identity](../Weak/README.md) · [Exact replay](../../../../papers/observation-2026-12-24/Inside-R115/Flux/check.py) · [Transcript](../../../../papers/observation-2026-12-24/Inside-R115/Flux/results.txt)

A single unpaired wave in a prescribed spacetime gives **11 globally and 11.83123272 inside a box** if the same ratio is used blindly. Including the flux through the faces recovers exactly 11. A test confined to the box also recovers 11 using field derivatives alone. A second example shows why some boxes cannot reveal the coefficient, even if every field value inside is known.

## 1. Which local data can determine the coefficient?

Keep the wave action of [the field identity](../Weak/README.md). With the measured fields fixed, separate its current as

$$
 \Pi^\mu_I=\Pi^\mu_{0I}+\eta\Pi^\mu_{1I},\qquad
 \Pi^\mu_{1I}=\frac12\frac{\partial S}{\partial(\partial_\mu X^I)},\qquad
 \Pi^\mu_{0I}=-F\partial^\mu X^I+g\Pi^\mu_{1I}.
$$

For a known smooth test field $\psi^I$ supported in the observed interior, vary $X^I$ by $\psi^I$. Summing the components,

```math
 \eta\int\Pi^\mu_{1I}\partial_\mu\psi^I\,d{\cal V}
 =-\int\Pi^\mu_{0I}\partial_\mu\psi^I\,d{\cal V}.
```

A test with nonzero denominator exists **if and only if** some $\nabla_\mu\Pi^\mu_{1I}$ is nonzero as a distribution on that interior. This follows from the definition of the distributional divergence. When all vanish, every constant $\eta$ satisfies the same interior wave equations on these data if one does. This criterion is for the wave equations alone. Other field equations or known conditions outside the box can give extra information.

The test uses first derivatives of the waves, and avoids absolute wave offsets. A sharp boundary instead requires the flux of $\Pi^\mu_I$, which itself contains the unknown coefficient. Accounting for it can change **both** entries of a ratio.

## 2. An exact inhomogeneous experiment

Use spatial coordinates of period $2\pi$ and the prescribed background

$$
 ds^2=-dt^2+dx^2+dy^2+(1+t/8)^4 dz^2,\qquad
 \phi=2\log(1+t/8),\quad Z=x,\quad F=e^{-\phi},\quad g=1.
$$

Here $Z$ is a winding coordinate. The spatial volume factor $V=(1+t/8)^2$ satisfies $VF=1$, $V\dot\phi^2=1/16$. Take one real wave $X(t,x,y)$ independent of $z$. Its action per unit coordinate length in $z$ is

```math
 \frac12\int\big[X_t^2-X_x^2-(1-(\eta+g)/16)X_y^2\big]\,dt\,dx\,dy .
```

Thus the interior criterion is precisely $X_{yy}\not\equiv0$. The inputs $\phi,Z$ and metric are specified externally. This tests the wave identity outside the homogeneous reduction. It makes no claim that this background solves the coupled Einstein system.

Set $\eta=11$ for forward evolution, so $X_{tt}=X_{xx}+X_{yy}/4$. With $f(r)=\cos^8(r/2)$ choose

```math
\begin{aligned}
X={}&f(2y-t)+\tfrac23f(2y+t+\pi/2)\\
 &+\tfrac13f(3x+8y-5t+\pi/2)+\tfrac14 f(3x-8y-5t).
\end{aligned}
```

Every term solves the wave equation since $1=2^2/4$ and $5^2=3^2+8^2/4$. The four travelling profiles have different directions and interfere in one component. The field has inhomogeneous stress. Its initial displacement need not vanish.

## 3. Three ways to handle a finite region

Observe $0\le t\le 2\pi$ with $\chi=1-\cos t$. This is a known function of the monotone $\phi$ and vanishes at both ends. Let $\langle\cdot\rangle$ denote the coordinate average over time and a spatial rectangle, after absorbing $V$ into the integrand. With spatial weight $w$ define

$$
 A=\left\langle w\left[\chi\big(X_x^2+(1-g/16)X_y^2-X_t^2\big)
                -\dot\chi X X_t\right]\right\rangle,\qquad
 B=\left\langle w\chi X_y^2/16\right\rangle .
$$

For $i=x,y$ set $`D_i=\langle\chi\,\partial_i(wX X_i)\rangle-\langle\chi w_i X X_i\rangle`$. The first term means the difference of face integrals divided by the coordinate spacetime volume. Multiplication of the equation of motion by $\chi w X$ and integration by parts give

$$
 \boxed{\eta\left(B-D_y/16\right)=A-D_x-(1-g/16)D_y.}
$$

* On the full torus use $w=1$. Periodicity removes both face terms.
* On $[0,\pi/2]\times[0,\pi/4]$ use $w=1$. Measure the face integrals with the outward signs.
* On that same box use $w=(1-\cos4x)(1-\cos8y)$. Both $w$ and its first derivatives vanish on the faces. The correction comes entirely from the known derivatives of the weight in the interior. The zero extension is $C^1$ and can be used directly by integration by parts.

| Region and weight | $A/B$ | $B$ | $B-D_y/16$ | Corrected ratio |
|---|---:|---:|---:|---:|
| Full torus | 11 | 0.22111003 | 0.22111003 | 11 |
| Box, uniform | 11.83123272 | 0.22855314 | 0.18085394 | 11 |
| Box, tapered | 11.61312067 | 0.22171972 | 0.18726821 | 11 |

A fourth check uses $\psi=\chi w$ instead of $\chi wX$ with the taper. The two entries are

$$
 N=\left\langle-\dot\chi w X_t+\chi w_x X_x+(1-g/16)\chi w_y X_y\right\rangle,\qquad
 D=\left\langle\chi w_y X_y/16\right\rangle .
$$

This gives $D\simeq-0.01237872$ and $N/D=11$. A signed nonzero denominator is enough. This choice couples only to gradients of $X$.

## 4. No precision can fix a blind box

On the same background take $0\le t\le1$, $|y|\le1$, and $\chi=1-\cos(2\pi t)$. Use smooth periodic initial displacement equal to $y$ on $|y|\le2$ and zero near $\pm\pi$, with zero initial velocity everywhere and no $x$ dependence. Use the same data for every $\eta\in[0,12]$.

The propagation speed $\sqrt{1-(\eta+1)/16}$ is below one. The left and right translates of the initial profile therefore sample only its linear part throughout the observed box. Their half sum is exactly $X=y$ for every allowed coefficient. In particular $S>0$ yet $X_{yy}=0$ there. With $w=1$ one obtains $B=1/16$, $A=15/16$, $D_x=0$, $D_y=1$. The bare estimate is always 15. The corrected equality is $0=0$.

On the full torus the same pulse has $B>0$ by continuity of its nonzero initial gradient, and periodicity restores the identity. This example separates a field having nonzero interaction density from its local dynamics identifying the coupling.

## Replay

Run **python -B check.py** with the Python standard library. The script expands the four profiles into a finite Fourier sum, verifies the dispersion relation, and integrates the independent wave products, faces and weight gradients. The corrected equalities are checked coefficient by coefficient as rational polynomials in $1/\pi$. Nonzero denominators and local biases are checked with $333/106<\pi<355/113$. Displayed decimals are rounded. The affine control uses the analytic propagation argument above and exact arithmetic on its local entries. No instrument noise, sampling error or source backreaction has been included.
