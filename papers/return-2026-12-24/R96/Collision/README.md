# Two different skies with the same mean angular powers

[R96](../README.md) · [Spectrum inverse](../Spectrum/README.md) · [Replay](check.py) · [Results](results.txt)

The finite inverse needs restrictions on the sources. **Three event types can imitate three others at every angular degree** if several daughter masses share one recoil speed. Even at a single fixed mass, two continuous laws can agree on all these powers, both photon spectra, the recoil spectrum and the photon opening-angle distribution.

These are exact limits on ensemble means in the leading memory model. A record of the paired energies can distinguish the laws. Nothing here requires a detector to have observed such a decay.

## What is retained

Use parent rest energy one, photon energies $x,y$, daughter energy $z=1-x-y$, mass $m$, momentum magnitude $q=\sqrt{z^2-m^2}$ and speed $v=q/z$. Let $c$ be the cosine between the photons, $a_1,a_2$ their cosines with the daughter and $P_\ell$ the Legendre polynomial. Define

```math
f_\ell(v)=\frac12\int_{-1}^1 P_\ell(t)\frac{(1-v^2)^2}{(1-vt)^3}\,dt,
```

$$
S_\ell=x^2+y^2+2xyP_\ell(c)
+2zf_\ell(v)[xP_\ell(a_1)+yP_\ell(a_2)]+z^2f_\ell(v)^2 .
$$

For $\ell\ge2$ multiply the ensemble mean of $S_\ell$ by $2(2\ell+1)/[(\ell-1)\ell(\ell+1)(\ell+2)]$ for the dimensionless angular power.

## 1. Six masses at one speed

Set $v=1/2$ and $\theta=\pi/20$. The two lists of index pairs are

$$
A=((6,8),(7,8),(7,9)),\qquad B=((7,7),(6,9),(8,8)).
$$

For $(i,j)$ put $\alpha=i\theta,\ \gamma=j\theta,\ \sigma=\alpha+\gamma$. Take photon directions $(\sin\alpha,0,\cos\alpha)$ and $(-\sin\gamma,0,\cos\gamma)$, daughter along the negative third axis. Then $c=\cos\sigma$ and $a_1=-\cos\alpha,\ a_2=-\cos\gamma$. Conservation gives

$$
q=\left[\frac1v+\frac{\sin\alpha+\sin\gamma}{\sin\sigma}\right]^{-1},
\quad z=q/v,\quad m=z\sqrt{1-v^2},\quad
x=\frac{q\sin\gamma}{\sin\sigma},\quad y=\frac{q\sin\alpha}{\sin\sigma}.
$$

Give each event weight $w=1/(xy\sin\sigma)$ before normalization. Substitution and the angle addition formulas give

```math
\begin{aligned}
wxy&=\csc\sigma, & wzx&=\csc\alpha/v,& wzy&=\csc\gamma/v,\\
wz^2&=(\cot\alpha+\cot\gamma)/v^2,
& w(x^2+y^2)&=\cot\alpha+\cot\gamma-2\cot\sigma .
\end{aligned}
```

Thus $wS_\ell$ is a sum of separate functions of the two endpoints and their sum. Both lists have endpoints $6,7,7,8,8,9$ and sums $14,15,16$. All weighted powers agree. Expanding $w(x+y+z)^2=w$ proves equal normalizations too. The daughter masses in A are approximately $0.415,0.376,0.333$ and in B $0.412,0.381,0.330$. Even the absolute mean powers coincide.

The Python replay checks degrees 0 through 128. It also replaces the basic angle by one with sine $13/85$ and cosine $84/85$, verifying equality of all coefficient measures and distinctness of all six masses in exact rational arithmetic.

## 2. Continuous laws at any one fixed mass

Fix $`0<m<1`$, $u=(1-m^2)/2$, $r=x+y-u$. Work on the bounded open physical interior

```math
D=\{x,y>0,\quad 0<r<2xy,\quad z>m\}.
```

Here $c=1-r/(xy)$ and $a_1=-(x+yc)/q$ with $a_2$ obtained by exchange. Use the flat phase-space measure $`dx\,dy`$ up to a constant. We construct two symmetric polynomial weights on this same domain.

**A common differential equation.** Direct differentiation shows that $K=(1-v^2)^2/(1-vt)^3$ satisfies

$$
\left(v^2(1-v^2)\partial_{vv}+2v\partial_v+
\partial_t[(1-t^2)\partial_t]\right)K=0 .
$$

Integrating against $P_\ell(t)$ moves the angular operator onto the polynomial, with zero boundary terms. Its eigenvalue is $-\ell(\ell+1)$. Consequently $f_\ell(v)P_\ell(a)$ satisfies the same equation with $a$ replacing $t$. Write it as $F_\ell(V,b)$ where $V=v^2,\ b=va$. The chain rule and division by $V$ give

$$
4V(1-V)F_{VV}+4b(1-V)F_{Vb}+(1-b^2)F_{bb}+(6-2V)F_V=0 .
$$

**A finite rank bound on derivatives.** At an interior point collect all partial derivatives in $x,y$ through total order $N$, including the value, into a column. For either cross term $zx_i F_\ell(V,b_i)$, the arguments $V=1-m^2/z^2,\ b_1=-(x+yc)/z,\ b_2=-(y+xc)/z$ are rational. The differential equation solves for $F_{VV}$ throughout $`0<V<1`$. Differentiating it repeatedly eliminates each derivative containing at least two $V$ derivatives, reducing their number without increasing total order. By the product and chain rules the column is thus a combination of at most $2N+1$ fixed columns of rational functions of $x,y$. The multipliers are $\partial_b^jF_\ell$ for $0\le j\le N$ and $\partial_V\partial_b^jF_\ell$ for $`0\le j<N`$, evaluated at the local arguments. No invertibility of the argument map is needed.

Also allow arbitrary smooth tests

```math
g(x),\quad g(y),\quad g(x+y),\quad g(c),\quad xy\,g(c)
```

with independent choices of $g$. Each takes at most $N+1$ such columns. They include all remaining terms of $S_\ell$ locally, since $v,z$ depend only on $x+y$. At $N=16$ there are $153$ derivative coordinates and at most $2(33)+5(17)=151$ spanning columns. Over the field of rational functions in $x,y$ there is a nonzero left null vector. Clearing denominators makes it a polynomial differential operator

$$
L=\sum_{i+j\le N}p_{ij}(x,y)\partial_x^i\partial_y^j
$$

annihilating every listed test and every $S_\ell$. This is a single operator on $D$. Rational identities extend by continuity across any removable exceptional sets in the interior.

**Turn the identity into positive laws.** Put $`B=xy\,r(2xy-r)(z-m)`$, positive inside and zero on the boundary. For a polynomial $Q$ define

```math
\psi=B^{N+2}Q,\quad h=L^*\psi=\sum_{ij}(-1)^{i+j}\partial_x^i\partial_y^j(p_{ij}\psi),\quad H=h(x,y)+h(y,x).
```

Every bounded test above integrates to zero against $h$. To justify integration by parts, first multiply $\psi$ by a smooth cutoff $\chi(B/\epsilon)$ equal to zero below 1 and one above 2. This has compact support inside $D$. Derivatives of the difference from $\psi$ through order $N$ are uniformly $O(\epsilon^2)$ by the power of $B$, so the adjoint converges uniformly. This argument only uses interior smoothness and bounded values of the tests. Exchange preserves the test family, so the conclusion holds for $H$ too.

Choose an interior point $(a,d)$ with $a\ne d$ and a nonzero coefficient $p_{ij}(a,d)$ of highest total order in $L$. Then $Q=(x-d)^{N+1}(x-a)^i(y-d)^j$ makes $h(a,d)\ne0$ and $h(d,a)=0$ by differentiation. Thus $H$ is nonzero. It is divisible by $B^2$ and hence by $s^2$ for pair invariant $s=2r$. The weights

$$
W_\pm=s^2\big(1\pm\eta H/s^2\big)^2
$$

are positive in the interior for sufficiently small $\eta>0$, since $H/s^2$ is a polynomial on the compact closure. Their difference $4\eta H$ leaves every stated integral unchanged, normalization included. Polynomial moment tests on the bounded ranges establish equality of the stated one-dimensional distributions. The joint laws differ, for example in their mean of $H$.

This last construction proves existence. The [replay](check.py) checks the kernel equation, coordinate change and dimension count without computing the large polynomial operator. The polynomial form factors are mathematical possibilities in this model. No microscopic origin for either is assumed.
