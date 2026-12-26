# Keeping a readable bit in two fields with different speeds

**Daniel John Murray · The Bounded Observer · R215 · Analytical draft for review**

[Guide](README.md) · [Regional inequalities](Bind.lean) · [Exact initial data](bound.py) · [Stability without radial symmetry](Stability.md)

An isolated pair of fields can keep a bit locally readable indefinitely even when its two limiting speeds differ. We give an explicit family of radial records and an independent stability argument near energy minimizers. The ingredient supplied here is an attractive interaction and a conserved charge. The result tests whether persistence requires common geometry. It does not show that a universe with arbitrary bounded observers has to adopt this interaction.

## 1 · Two versions of one model

Use two complex classical fields $u,v$ on $\mathbb R^3$. Equivalently each has two real components. Use the lab time and coordinate volume, unit mass, and speeds $c_u=1,c_v=2$. Put $x=|u|^2$, $y=|v|^2$, $S=x+y$, and choose $0<\gamma<1/2$. Take

```math
 W=\frac{xy}{1+x+y},\qquad V=\tfrac12 S+\frac{\ell}{2}|u-v|^2-\gamma W,\qquad
 \ell\in\{0,1\}.
```

The equations are $\phi_{tt}-c_\phi^2\Delta\phi+\nabla_\phi V=0$ for $\phi=u,v$ with the ordinary real two-component gradient. Each wave operator has its own speed. In this counterexample the fields share a spatial coordinate norm and an orientation convention for phase. The two cones remain distinct. The positive coupling at $\ell=1$ aligns the fields. Both versions have the attractive term. At fixed $\ell$ a conjugate choice of all phases preserves the energy.

Let $E$ be the integral of $\sum_\phi(|\phi_t|^2+c_\phi^2|\nabla\phi|^2)/2+V$. Since $0\le W\le\min(x,y)$ and $W\le S/4$, one has $V\ge a S$ for $a=1/2-\gamma/4$. The energy controls $H^1\times L^2$. All second field derivatives of $W$ are uniformly bounded. Indeed differentiating the quotient twice gives sums of bounded terms with numerators of degree at most twice the power of $1+S$ in the denominator. The force is globally Lipschitz and vanishes at zero. Duhamel iteration in the energy space gives unique global evolution and finite-time continuous dependence. Multiplication by the velocities gives energy conservation, first for smooth data and then by continuity.

Define the two charges $Q_\phi=\int\mathrm{Im}(\bar\phi\phi_t)$. They describe oriented rotation of the internal pair of real components. There is no assignment of electromagnetic charge to this model. Direct differentiation gives

$$
 \dot Q_u=\ell\int\mathrm{Im}(\bar u v),\qquad
 \dot Q_v=-\dot Q_u .
$$

At $\ell=0$ each charge is conserved. Choose signs $`s_u,s_v\in\{-1,1\}`$ independently. At $\ell=1$ the sum is conserved. Take $s_u=s_v=s$. In either case $q=s_u Q_u+s_v Q_v$ is constant. The **binding criterion** is

$$
 q-E\ge\delta>0 . \tag{1}
$$

## 2 · Why either field has to contain the sign

For any region $D$ restrict the charges and energy integrals to $D$. Let $F_\phi$ include the kinetic, gradient and unit mass energies of that field plus half the nonnegative alignment energy. Set $M_\phi=\int_D|\phi|^2$ and $w=\int_D W$. Then

$$
 F_\phi\ge |Q_\phi(D)|,\qquad F_\phi\ge M_\phi/2,\qquad 0\le w\le M_\phi .
$$

Define the local difference $d(D)=s_u Q_u(D)+s_v Q_v(D)-E(D)$. Additivity and the preceding bounds give

$$
 d(D)\le\gamma w,\qquad
 s_\phi Q_\phi(D)\ge d(D)+(1/2-\gamma) M_\phi .
$$

If the overlap outside a reading region costs $\gamma\int_{D^c} W\le\delta/2$, its inside difference is at least $\delta/2$. Both charges then obey

$$
 \boxed{s_\phi Q_\phi(D)\ge d(D)/(2\gamma)\ge\delta/(4\gamma)>\delta/2.}
$$

The decoder simply takes the sign of the measured charge in either component. The sign is an input to the proof, never to the decoder. Absolute measurement errors below $\delta/2$ are safe. [Bind.lean](Bind.lean) proves the algebra including the stronger bound, taking the regional inequalities and exterior budget as inputs.

## 3 · A fixed radius for the entire lifetime

Assume radial finite-energy data around the same center. Evolution preserves that symmetry. Integration along a ray and Cauchy–Schwarz give, at every time, for $r>0$,

```math
 |u(r)|^2\le2\int_r^\infty |u||u'|\,ds
 \le\frac{\|u\|_2\|\nabla u\|_2}{2\pi r^2}
 \le\frac{E\sqrt{2/a}}{2\pi r^2}.
```

These estimates extend by density from decaying smooth profiles. Since $W\le |u|^2|v|^2$ and $\int |v|^2\le E/a$, the exterior budget holds with the **same finite radius at every time** provided

$$
 R_{\rm read}^2\ge\frac{\gamma E^2\sqrt{2/a}}{\pi a\delta}. \tag{2}
$$

This applies to any radial data meeting (1). The condition is open in the radial energy space if the inequality is strict, allowing small initialization errors. [The nonradial result](Stability.md) uses a different class of data and a movable region.

## 4 · A concrete preparation

Take $\gamma=1/4$. Put $u=v=f$ initially, $f=1$ on $r\le40$, zero from 80 onward, and $f=1-10s^3+15s^4-6s^5$ in between with $s=(r-40)/40$. Use velocities $i s_u(1+b)f,i s_v(1-b)f$. Write $Q_0=\int f^2$, $K=(5/2)\int|\nabla f|^2$. Then $q=2Q_0$ and

$$
 q-E=\gamma\int W-K-b^2 Q_0 .
$$

Counting only the inner plateau gives $\int W/(4\pi)\ge40^3/9$. Exact integration of the polynomials gives $Q_0/(4\pi)=537536000/9009$ and $K/(4\pi)=25000/77$. These suffice for the following conservative bounds.

| Preparation | Gap divided by $Q_0$, at least | Sufficient reading radius | Charge error below, in units of $Q_0$ |
|---|---:|---:|---:|
| Independent signs, $\ell=0,b=0$ | 0.02435371 | 6837 | 0.01217685 |
| Shared sign, $\ell=1,b=1/20$ | 0.02185371 | 7226 | 0.01092685 |

[Exact calculation](bound.py) · [Recorded bounds](bound.txt). The radii are intentionally conservative. The smaller radius 80 in the [numerical test](run.txt) has only been tested for finite time. Taking the balanced preparation to larger radii by spatial dilation multiplies the charge and overlap by the cube of the scale and the gradient energy by just the scale. Thus (1) is feasible for every sufficiently large prescribed positive $q$.

## 5 · What is actually shared?

With $\ell=0$, complex conjugation of either field reverses its sign without changing the evolution of the other. These are two colocated independent records. One field alone cannot read the other's orientation.

With $\ell=1$, the sign of the conserved total is readable separately from either field while charge can flow between them. There is more information available in a smooth record. At a point the measured value and curvature of $u$ give

```math
 u_{tt}-\Delta u+2u=v+2\gamma u\,\frac{y(1+y)}{(1+x+y)^2}.
```

For fixed $u$, the correction on the right as a function of $v$ has derivative norm at most $\gamma$. Indeed with $D=1+x+y$ the norm is

```math
 4\gamma\sqrt{xy}\,(D+2xy)/D^3
 \le\gamma (D-1)(D^2+1)/D^3\le\gamma .
```

Here $2\sqrt{xy}\le D-1$ and $D+2xy\le(D^2+1)/2$. Subtract the correction from the measured left side and iterate to get the unique $v$, with sensitivity at most $1/(1-\gamma)$ to left-side errors at fixed $u$. The reverse equation has speed two. [The replay](bound.py) tests 288 complex cases. The sign decoder does not require taking these second derivatives.

The two copies of the common sign were prepared together. In fact (1) already forces both global signs at the initial time. A blank component with zero charge could not satisfy (1). The construction does not write a blank, erase a record, implement a physical reader or produce a conscious observer. It rules out inferring one geometry just from this kind of persistent, interacting storage.
