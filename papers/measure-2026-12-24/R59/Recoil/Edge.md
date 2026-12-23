# A sharp bound when the interval can change its metric

[Classical recoil](README.md) · [Lean algebra and integrated inequality](Edge.lean) · [Compiler log](Lean-log.txt)

Consider a proper longitudinal interval $0\le\lambda\le\ell$ on the area slice $t=\tau$ of the plane-symmetric Einstein system. Let $h>0$ denote the transverse expansion and $\Theta_x$ the longitudinal expansion of the future normal. Fix the post-preparation scalar charge $`Q=\tau\int_0^\ell a\,d\lambda`$ inside, where $a=n\phi$. The scalar has a canonical kinetic term. Additional stress is allowed with normal energy density $e$ and flux $p$ satisfying $e\ge |p|$.

The original coordinate width need not stay fixed. Assume only the two edge conditions $h(0),h(\ell)\le h_0$ with $h_0>0$. Define

```math
\mathcal B=\int_0^\ell(\Theta_x+h/2)\,d\lambda,\qquad
d=\frac{Q^2}{4\tau^2\ell h_0},\qquad
z=\frac{d}{1+\sqrt{1+d^2}} .
```

**Theorem.** The field and metric constraints imply the sharp local inequality

```math
\boxed{\quad\mathcal B\ \ge\
2\left[\log\left(\frac{1+z}{1-z}\right)-z\right]
=2\left[\mathrm{arsinh}\, d-\frac{d}{1+\sqrt{1+d^2}}\right].\quad}
```

It behaves as $d+O(d^3)$ at small $d$ and $2\ln(2d)-2+o(1)$ at large $d$. This is a bound on total post-preparation expansion integrated across the interval. To interpret it as a change, an initial value must be subtracted. Its sharpness concerns the stated edge data, without the additional condition that the coordinate width be unchanged.

## 1. The two local constraints

Let $b=\partial_\lambda\phi$. With $8\pi G=1$, the energy and momentum constraints in these coordinates are

$$
2h(\Theta_x+h/2)=\rho=(a^2+b^2)/2+e,\qquad
2h'=-(ab+p).
$$

A prime denotes differentiation in proper length. Thus with $U=a^2+e$, $V=b^2+e$,

$$
\Theta_x+h/2=\frac{U+V}{4h},\qquad 4(h')^2\le UV .
$$

Indeed $(|ab|+e)^2\le(a^2+e)(b^2+e)$. The argument uses the full momentum constraint. A large transverse expansion inside the interval could lower $\rho/(2h)$, but varying $h$ itself consumes this budget.

## 2. Integrate an explicit derivative

Set $`s(\lambda)=\int_0^\lambda U\,d\lambda`$, $S=s(\ell)$. Then $S\ge Q^2/(\tau^2\ell)$ by Cauchy. For the moment replace $d$ above by $D=S/(4h_0)$ and $z$ by $Z=D/(1+\sqrt{1+D^2})$. Put

$$
M=\frac{h_0+\sqrt{h_0^2+(S/4)^2}}2,\qquad
r=\frac{s-S/2}{4M},\qquad H=M(1-r^2).
$$

We have $r(0)=-Z$, $r(\ell)=Z$, $r'=U/(4M)$, $|r|<1$ and $H=h_0$ at both ends. No division by $U$ is necessary. Consider

$$
W(\lambda)=\log(1+r)-\log(1-r)-\frac{r h}{H}.
$$

Direct differentiation gives

$$
W'=\frac{U}{2H}-\frac{r h'}H-\frac{(1+r^2)U h}{4H^2}
\le\frac{U+V}{4h}.
$$

For $U>0$ multiplying the difference of right and left by $4UhH^2$ gives the nonnegative sum

$$
U^2(h-H)^2+(rUh+2Hh')^2+H^2[UV-4(h')^2].
$$

For $U=0$ the momentum bound gives $h'=0$ and $W'=0$. Integrate. Using the endpoint limits on $h$,

$$
\mathcal B\ge W(\ell)-W(0)\ge2\left[\ln\left(\frac{1+Z}{1-Z}\right)-Z\right].
$$

The expression is increasing in $0\le Z<1$ and $D=2Z/(1-Z^2)$ is increasing. Replacing $S$ by its lower bound proves the result.

[Four Lean statements](Edge.lean) check the momentum inequality, the pointwise inequality, the derivative and the integrated endpoint comparison for a differentiable primitive of the budget. The geometric reduction, parameter substitution and sharpness construction use the written argument.

## 3. Saturation and its cost

Take only this scalar, with $a=Q/(\tau\ell)$ constant, $s=a^2\lambda$, $h=H$ and $b=r a$. Then $2h'=-r a^2=-ab$, $V=r^2U$ and every inequality is an equality. Also $`\int b\,d\lambda=0`$ by reflection. The scalar can have equal values at the two ends. In proper distance the initial data determine area coordinates by

```math
dx=2\tau h\,d\lambda,\quad e^A=1/(2\tau h),\quad
\phi_t=e^A a,\quad \phi_x=e^A b .
```

Specify $A_t$ by the energy constraint. The momentum equation for $A_x$ then holds, so these are actual local Cauchy data. For a smooth match to an empty exterior take smooth symmetric $a$ of compact support in the interval, approaching the constant in $L^2$ at fixed integral. With $s$ recalculated use the same $h=H$, $b=ra$. The integral of $b$ remains zero. These fields agree with constant $h_0$ and vanishing scalar derivatives near the edges. The bound with $S$ is still attained and $S$ tends to $Q^2/(\tau^2\ell)$. This proves sharpness as an infimum even with the smooth joins.

For the constant solution the coordinate width is

```math
w_{\rm opt}=2\tau\ell M(1-z^2/3)
=w_0\,\frac{2+\sqrt{1+d^2}}3,\qquad w_0=2\tau\ell h_0 .
```

For $w_{\rm opt}<1$ with strict slack, the tapered data fit on the unit coordinate circle with a vacuum exterior. The free field equations then evolve these periodic data. This verifies sharpness on the circle in the late regime used in [the examples](README.md). If the optimal width exceeds the available period the lower bound continues to hold, but this construction need not attain it. Keeping a specified nonvacuum exterior or a prescribed scalar gradient imposes extra constraints too.

For fixed original coordinate width $w_0$, the stronger elementary bound is $\mathcal B\ge Q^2/(2\tau w_0)=d$. The improvement from $d$ to logarithmic growth requires changing the coordinate footprint and allowing a spatial gradient. It is **not** a method for obtaining a cheaper measurement on the original footprint. At fixed proper length and edge rate $`h_0=e^{-A_*}/(2\tau)`$, a nonzero charge of order $1/\log(\tau/T)$ still forces $\mathcal B$ to grow at least as $`2A_*+o(A_*)`$ whenever $`A_*/\log\tau\to\infty`$.

The bound also excludes uniformly bounded longitudinal expansion for fixed $\ell$ in this regime. Indeed if $\Theta_x\le K$ for a fixed $K>0$ then $|h'|\le h(K+h/2)$ by the flux bound. Integrating the inequality for $1/h$ from the left edge gives, while the denominator is positive,

$$
h(\lambda)\le\frac{h_0 e^{K\lambda}}{1-h_0(e^{K\lambda}-1)/(2K)}.
$$

As $h_0\to0$ this tends uniformly to zero on the fixed interval, leaving $\mathcal B\le K\ell+o(1)$, a contradiction. The argument is specific to this plane-symmetric area foliation and the energy and flux assumptions above.
