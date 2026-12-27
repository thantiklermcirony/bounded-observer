# How much does a batch add?

**R260 · Three distinct lowering questions**

[Guide](README.md) · [Binding](Binding.md) · [Supported case](Support.md) · [Hidden interiors](Hidden.md) · [Checks](Checks.md)

Use $G=c=\hbar=k_B=1$ and write $J(M)=4\pi M^2$. For a stationary Schwarzschild hole this is the area divided by four. For masses on an initial slice it is simply a comparison function. We distinguish a fixed metric at release, a constraint on initial data and the actual dynamics of the apparatus.

## 1 · A correction to the gentlest drop

In the ideal test model a packet of rest energy $m$ is released from rest at a centre height at least $b$ above the Schwarzschild radius of mass $M$. Assign it the centre redshift. Assume $`0<b\le2M`$ and $mb\ge1/2$. Both the size prescription and the energy condition need justification for any particular object. See [a quantum example](Binding.md).

At redshift $x=\sqrt{1-2M/r}$, integrating $dr/x$ gives height $2M h(x)$, where

```math
h(x)=\frac{x}{1-x^2}+\mathrm{atanh}\,x,\qquad h'(x)=\frac{2}{(1-x^2)^2}.
```

The increasing inverse $g$ is concave and $g(0)=0$. On $0\le y\le1$, $g(y)\ge cy$ where $c=g(1)=0.4341542369\ldots$. The assigned delivered energy $e=mx$ therefore satisfies

$$
J(M+e)-J(M)=8\pi Me+4\pi e^2\ \ge\ 4\pi c m b\ \ge\ 2\pi c=2.727871522\ldots .
$$

This infimum is sharp in the stated prescription. Set $b=2M$, $mb=1/2$, release at the minimum height and let $M$ grow. A packet of that extent need not be physically described by a single centre redshift. The sharpness claim concerns this prescription alone.

The frequently used $e=mb/(4M)$ is the leading small-height expression. It gives a floor of $\pi$ for the assigned gain. At $2M/b=4$, $m=10^{-6}$ and $mb=1/2$ the exact redshift instead gives **3.10941931**, below $\pi$. The [test](support.txt) varies $2M/b$ while fixing $mb$. Fixing $b=1/(2m)$ gives $2M/b=4Mm$, which need not equal one.

For independent positive test energies computed on one background, the simultaneous gain includes all individual gains and positive cross terms. For successive releases the same estimate applies at each updated mass if the input conditions continue to hold. Both descriptions give at least $2\pi c N$ for $N$ such objects. This common floor does not compare the optima of two actual devices. Thermal buoyancy and the exterior state matter in a physical lowering experiment. [Unruh and Wald](https://doi.org/10.1103/PhysRevD.25.942), [Casini, section 5](https://arxiv.org/pdf/0804.2182#page=8).

## 2 · Self-gravity on a slice

Drop the support conditions. On a time-symmetric spherical slice of proper radial length $L$, write $a=dr/ds>0$ away from the inner endpoint, $M=r(1-a^2)/2$, $M(0)=M_0>0$. Let $U$ count cumulative proper energy above the endpoint, starting at zero. Assume nonnegative density and the spherical Einstein mass constraint $`dM=a\,dU`$. Differentiation gives

```math
Y=2ra,\qquad dY=(1+a^2)\,ds-2\,dU,\qquad Y\ge s-2U .
```

At a thin dust sheet of proper mass $j$, keep $r$ fixed, run $U$ through the jump and decrease $a$ by $j/r$. With $a_-$ the inward slope, the mass change is $j(a_--j/(2r))$. Require the outward slope to stay positive. The jump law agrees with the momentarily stationary spherical dust junction. [Sugiura, Nakao and Harada](https://arxiv.org/pdf/gr-qc/9911090#page=3).

Put

$$
k=\frac{2}{1+\sqrt{1+(L/(2M_0))^2}},\qquad 1-k=\left(\frac{kL}{4M_0}\right)^2 .
$$

If $a\le\sqrt{1-k}$, then $4Ma=(1-a^2)Y\ge kY$. Otherwise $4Ma> kL$. Hence $4Ma\ge k(s-2U)$ everywhere, including inside a jump. Integrating $dJ=2\pi(4Ma)dU$ yields

```math
\boxed{\quad J(M_f)-J(M_0)\ge2\pi k\left(\int s\,dU-U_f^2\right).\quad}
```

The quadratic subtraction limits what follows without support conditions. When the bracket is negative, monotonicity still gives zero as a floor. Compare the [stronger hypothesis and linear bound for held loads](Support.md).

## 3 · A near-saturating family

Suppose there are $N$ consecutive radial intervals of width $2B$, each containing proper mass $\mu$ with mass centroid at least $B$ from its own inner edge. Then $L=2NB$ and $`\int s\,dU\ge N^2\mu B`$. This gives

$$
J(M_f)-J(M_0)\ge2\pi k N^2\mu(B-\mu).
$$

The square counts radial separation. Side-by-side objects have no such guarantee. For $q=\mu/B\in(0,1)$, use constant proper density $dU/ds=q/2$ from a minimal sphere $r_0=2M_0$. Direct substitution gives

$$
a^2=(1-q)(1-r_0/r),\qquad M=M_0+q(r-r_0)/2,
$$

$$
r=r_0\cosh^2 v,\qquad s=r_0(v+\sinh v\cosh v)/\sqrt{1-q}.
$$

At fixed $N,B,q$ and large $M_0$, $r_f-r_0\sim(1-q)L^2/(4r_0)$. Thus the gain approaches $2\pi N^2\mu(B-\mu)$ and $k$ approaches one. At fixed $M_0,N,B$ and $q$ tending to one from below the gain tends to zero. Even $\mu B\ge1/2$ is then possible, for example with $B=2$. This is a prepared initial geometry. A release process from a dilute start has yet to be exhibited.

For $M_0=16,B=2,N=4,q=0.75$, the gain divided by $\pi$ is **24.015591852**, against a floor of $24\times0.944271910$. A tempting discretization puts each whole sheet at its interval midpoint. The very first sheet would take the slope negative because $ra=1.0003253<1.5$. The [replay](layers.txt) keeps this failure and shows convergence instead with successively finer right-endpoint sheets.

None of these counts identifies $N$ with independent quantum records. The physical issue is which states can be prepared, held, distinguished and then lost to a specified receiver.
