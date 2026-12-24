[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R118/Rates/Two.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Two signals select a different energy distribution

[General coefficient](Sharp.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R118/index.html) · [Certificate and profile](../../../../papers/records-2026-12-25/Inside-R118/Rates/check.py) · [Output](../../../../papers/records-2026-12-25/Inside-R118/Rates/check.txt)

For a single unit-gap phase pair $(|0\rangle\pm|1\rangle)/\sqrt2$, the optimal large-width energy density is $2\sin^2(\pi x)$ on the normalized interval $`0<x<1`$. Two copies of the same unknown sign have a second-order overlap zero. Their optimal clock population goes to zero **quartically** at either end. The power and the interior profile both matter.

## 1. The constant

In the [dual formula](Sharp.md), set $k=2$. We seek the largest lower bound $C$ on $2 f''-f^2$ over an interval of length one. If $C>0$ then $f$ is strictly convex. Starting from its minimum, multiply $2f''\ge f^2+C$ by the outward derivative on either side. The time to reach arbitrarily large values on each side is bounded by
$$
 C^{-1/4} I(b),\qquad
 I(b)=\int_b^\infty \frac{du}{\sqrt{(u^3-b^3)/3+u-b}},\qquad b=\frac{\min f}{\sqrt C}.
$$
This also bounds the only nonempty side for an endpoint minimum, since any nonzero initial slope shortens the available interval. Conversely solve the equality with zero derivative at the midpoint. It survives across the closed interval when $2 I(b)>C^{1/4}$. Hence
$$
 C_2=(2\max_b I(b))^4 .
$$

Put $a=\sqrt3 b/(2\sqrt{1+b^2})$, $m=(1-a)/2$ and $D(m)=16m(1-m)-1=3-4a^2$. Substitute $u=b+\sqrt{3(1+b^2)}\tan^2\theta$. In the parameter convention $`K(m)=\int_0^{\pi/2}(1-m\sin^2\theta)^{-1/2}\,d\theta`$, this gives
$$
 I(b)=2D(m)^{1/4}K(m),\qquad
 C_2=256\max_{D(m)>0}D(m)K(m)^4.
$$
The endpoints have zero value. There is one interior maximizer. To see this write $z=m(1-m)$ and $A=1-2m$. Differentiation gives the critical equation $F=D K'+4 A K=0$. The series
$$
               K(m)=\frac{\pi}{2}\sum_{j\ge0}\frac{\binom{2j}{j}^2}{16^j}m^j
$$
follows by expanding the integral and integrating the even powers of sine. The ratio of consecutive coefficients is $(j+1/2)^2/(j+1)^2$. Equating coefficients yields $zK''+A K'-K/4=0$. At every zero of $F$ it gives
$$
 \frac{F'}{K}= -4-\frac{1}{4z}-\frac{4 A^2(4+1/z)}D<0.
$$
So all crossings are downward, and the endpoint signs are opposite. This proves uniqueness.

The [rational calculation](../../../../papers/records-2026-12-25/Inside-R118/Rates/check.py) brackets this zero using 180 terms. The normalized coefficients are at most one, so the tails for the value and its derivative are bounded by the geometric tail and its derivative. Alternating arctangent sums enclose $\pi$ using $\pi=16\arctan(1/5)-4\arctan(1/239)$. On the bracket $D$ decreases and $K$ increases. Outward bounds give

```math
 0.7097215255210475271<m_*<0.7097215255210475272,
```

```math
             11215.12892394832260<C_2<11215.12892394832263.
```

For two copies the signed energy polynomial is $(1-X)^2/4$, so $|a_{\rm moment}|=1/4$. For an orthogonal new label the optimal infidelity is asymptotic to $C_2/(16 W^4)$, approximately **$700.945558/W^4$**. $W$ is measured in units of the single gap. The large-width expression can exceed one at small widths and is not a finite-width probability formula.

## 2. The clock profile

Let $u_b$ solve $2u_b''=1+u_b^2$ with $u_b(0)=b,\ u_b'(0)=0$. Its pole time is $I(b)$. Use the maximizing $`b_*`$, put $`T=I(b_*)`$, $`u=u_{b_*}`$ and $`v=\partial_b u_b|_{b=b_*}`$. Then $v''=u v,\ v(0)=1,\ v'(0)=0$. With $y=2T(x-1/2)$ define

```math
 f(x)=(2T)^2 u(y),\qquad \rho(x)=\frac{v(y)}{\int_0^1 v(2T(s-1/2))\,ds}.
```

**Positivity and endpoints.** For $y>0$, the Wronskian with $u'$ gives $`(v/u')'=-(1+b_*^2)/(2u'^2)`$. At the pole $v/u'$ tends to zero. Indeed differentiating the time to a fixed large level with respect to the initial minimum gives $-v/u'$. That derivative tends to $`I'(b_*)=0`$, since the derivative of the remaining tail integral tends uniformly to zero near $`b_*`$. Thus

```math
 v(y)=\tfrac12(1+b_*^2)u'(y)\int_y^T\frac{dt}{u'(t)^2}>0 .
```

The first integral gives $u\sim12/(T-y)^2$ and $u'\sim24/(T-y)^3$, so $v$ decays as a positive constant times $(T-y)^4$. Differentiating the last representation gives $v'=O((T-y)^3)$ and $v''=O((T-y)^2)$. The other endpoint follows by symmetry.

Now $2f''-f^2=C_2$ and $\rho''=f\rho$. The boundary terms from two integrations by parts vanish by the endpoint orders. It follows that $\int(\rho'')^2/\rho=\int f^2\rho=C_2$. Sampling this density itself realizes the matching limit in the [construction](Sharp.md). Its fourth-power endpoints give an integrable bound of order one in the tail estimate and the overhang contributes $O(1/W)$ after scaling. For the first-order case the same argument allows quadratic endpoints.

## 3. Why the limiting energy distribution is forced

This refers to rescaled **populations** of asymptotically optimal clocks, without making any uniqueness claim about phases, degeneracies or implementations. Let $\nu$ be a weak subsequential limit of those populations on the unit interval, for $k=1$ or $2$. The estimate in Section 2 of [the lower bound](Sharp.md) uses positivity of $g^{(k)}$ to control the unknown waste. For every smooth $g$ with strictly positive $`k`$th derivative on the interval it gives
$$
 \int g^{(k)}d\nu\le\sqrt{C_k\int g^2 d\nu},\qquad
 \int(2g^{(k)}-g^2)d\nu\le C_k .
$$
For $k=2$ take the pole solution $f$ above. For $k=1$ take $f=2\pi\tan(\pi(x-1/2))$. In either case put $g_\delta(x)=r^k f(rx+\delta)$ with $r=1-2\delta$. Then $2g_\delta^{(k)}-g_\delta^2=r^{2k}C_k$. The first bound forces $\int g_\delta^2 d\nu$ to stay bounded. Thus neither endpoint can be an atom.

For an interior smooth compactly supported function $h$ use $g_\delta+t h$ for small positive and negative $t$. Its $`k`$th derivative stays positive uniformly in small $\delta$. Apply the second bound and take $\delta$ to zero, then $t$ to zero from both signs. The result is $`\int h^{(k)} d\nu=\int f h\,d\nu`$. On the open interval this is the distributional equation $(-1)^k\nu^{(k)}=f\nu$. Its solutions are smooth there. For instance form the first-order system of the distribution and its derivatives and multiply by an inverse smooth fundamental matrix. The resulting derivative vanishes. For $k=1$ normalization gives $2\sin^2(\pi x)$. For $k=2$ the two independent solutions are the rescaled $v$ and $u'$. The latter is not integrable at the endpoints. Normalization therefore gives precisely $\rho$. Every subsequential limit agrees.

## 4. Verification and scope

The [program](../../../../papers/records-2026-12-25/Inside-R118/Rates/check.py) separately evaluates a local Laurent series of $f$ and its variation from each endpoint toward the midpoint and integrates the resulting density score. In $t=2\min(x,1-x)$ start $f=48/t^2-C_2 t^2/80+(a_0^3/3+C_2 a_0)t^4/(336\cdot16)+\cdots$ with $a_0=f(1/2)$. Higher terms follow by substituting into the equation. This is a floating-point check and illustration. The bracket in Section 1 uses rational bounds and does not depend on this series. The calculated finite-width errors are guaranteed upper bounds from joint overlap for the constructed rotations, subject to numerical rounding. They are not finite-width optimality certificates.

Higher-derivative Fisher information is established mathematical terminology. [Bobkov, Fisher-type information involving higher order derivatives](https://arxiv.org/abs/2412.10200). Sine-shaped clock amplitudes occur in other energy-constrained measurement tasks. [Navascués and Popescu](https://arxiv.org/pdf/1211.2101#page=16). Here the variational problem comes from a selective return with a specified exact alternative. No priority claim is made.
