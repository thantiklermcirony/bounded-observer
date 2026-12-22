[All studies](../../ORDER.md) · [Original source](../../collection/Finite-Memory/Ceiling.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What a finite peak and a readable sign cost

[Guide](README.md) · [Optical comparison](../Live-Relay/Area.md) · [Incident states](../Live-Relay/Quantum.md) · [Information](../Live-Relay/Code.md) · [Checks](../../collection/Finite-Memory/ceiling.py)

At fixed optical endpoints there are two independent restrictions. A bound on peak null stress puts a minimum width on the focusing. In a range specified below, **the exact best relative entropy comes from a single interval at the peak**, with affine propagation on either side. Requiring a coherent sign bit to be distinguishable gives a further loss. Even an ideal reader with access to the whole incident line cannot resolve the sign in the limit that attains the unrestricted thin-pulse bound.

## 1. Which cost is bounded?

Take the initially parallel case of the [optical comparison](../Live-Relay/Area.md), with the same semiclassical source assumption and incident vacuum. Use $s=u/L$, primes hereafter in $s$, and

```math
 r(0)=r_0,\quad r'(0)=0,\quad r(1)=r_1=r_0-D>0,\quad
 r'(1)=-B,\qquad 0<D<B,\quad t=1-D/B .
```

In unit coordinate transverse area let $j(u)=\sum_i c_i(u)^2$ be the charged coherent flux. The real currents have compact support in the segment and each has zero integral. Write

```math
 W(s)=s(1-s),\qquad
 Q=4G_{\rm N}\hbar S_{\rm rel}
   =8\pi G_{\rm N}L^2\int_0^1 W(s)j(Ls)\,ds .
```

Impose a dimensionless ceiling $M$ on **total** null focusing per radius,
$$
 0\le \frac{4\pi G_{\rm N} L^2 j(Ls)}{r(s)^2}
 \le \kappa(s)=-r''(s)/r(s)\le M .
$$
In the shear-free model with only the beam this charges the local excess $T_{uu}=j/r^2$ at fixed affine normalization. For example a peak tolerance $T_{\max}$ gives $M=4\pi G_{\rm N}L^2T_{\max}$. Other nonnegative focusing uses the same budget. Bounding just one signal while allowing arbitrary radiation in the other channels would change this assumption.

## 2. The smallest possible spread in time

Use the accumulated loss of slope $b=-r'$ as a variable in $[0,B]$. Write $s(b)$ for its generalized inverse and $\rho(b)=r(s(b))$. Integrating against $db$ ignores the choice of inverse on a flat stretch. The endpoint shortfall is $\int_0^B(1-s(b))db=D$. Hence

```math
 \int_0^B s(b)db=Bt,\qquad
 Q\le 2\int_0^B \rho(b)W(s(b))\,db .
```

Since $(r'^2+Mr^2)'=2r'(r''+Mr)\le0$,
$$
 \rho(b)\le R(b)=\sqrt{r_0^2-b^2/M},\qquad
 db/ds\le M R(b).
$$
In particular $R(B)\ge r_1>0$ is necessary. Put

```math
 \lambda(b)=\frac1{\sqrt M}\arcsin\frac{b}{r_0\sqrt M},\qquad
 s_+=1-\frac{R(B)-r_1}{B},\quad s_-=s_+-\lambda(B),\quad
 s_*(b)=s_-+\lambda(b).
```

Since $\lambda'=1/(M R)$, the inverse advances by at least the corresponding increment of $\lambda$, including across any gaps. The choice of $s_+$ gives $`\int_0^B s_*\,db=Bt`$ by integration by parts. Thus

```math
 z(b)=s(b)-s_*(b)\quad\text{is nondecreasing with zero integral}.
```

In particular $s_-\ge0$ and $s_+\le1$ are necessary. They suffice for bounded measurable focusing, as witnessed by $\kappa=M$ on $[s_-,s_+]$ and zero elsewhere. The radius there is $r_0\cos(\sqrt M(s-s_-))$, so $\rho=R$ and the outgoing tangent reaches $r_1$ with slope $-B$. This also maximizes the scaled fluence

```math
 E=4\pi G_{\rm N}L\int_0^L j\,du\le E_*=\int_0^B R\,db .
```

For strict interior endpoints the sharpness argument below applies to smooth closed pulses.

## 3. Sharp entropy and a stability estimate

Assume the explicit sufficient condition
$$
                 B(2s_+-1)\le 2R(B). \tag{1}
$$
Then $`P(b)=R(b)(1-2s_*(b))`$ is nonincreasing because $`MP'=b(2s_*-1)/R-2`$. The opposite ordering of $P$ and $z$ gives $\int Pz\le0$ by integrating $(P(b)-P(a))(z(b)-z(a))$ over the square. Expanding the quadratic $W$ exactly yields

```math
 \boxed{\displaystyle
 Q\le Q_* -2\int_0^B R z^2\,db,\qquad
 Q_*=2\int_0^B R W(s_*)\,db .} \tag{2}
```

Equality requires $z=0$ almost everywhere. This fixes the whole slope history, and hence the radius. Saturating the bound also requires that the charged beams supply all the focusing in the interior. Condition (1) always holds at sufficiently large $M$ when $B(2t-1)<2r_0$. We do not assert optimality outside the criterion.

For $`0<s_-<s_+<1`$ the supremum $`Q_*`$ is sharp even for **one** smooth closed current. To see this, first take a unit rectangular amplitude from $a=s_-$ to $d=s_+$, changing sign at $m$ chosen so its integral weighted by $r$ vanishes. Smooth its three jumps with fixed smooth steps of width $\delta$, retaining $|A|\le1$ for the resulting amplitude $A(s)$. Solve

```math
 r''=-MA^2r,\qquad c(Ls)=\frac{\sqrt M\,r(s)A(s)}{L\sqrt{4\pi G_{\rm N}}}.
```

The map from $(a,d-a,m)$ to $`(B,r_1,\int rA\,ds)`$ extends smoothly to width zero. Each transition is evolution over a fixed rescaled interval with right hand side multiplied by $\delta$, and the intervening constant pieces have smooth transfer matrices. At zero width $B=r_0\sqrt M\sin(\sqrt M(d-a))$ has positive width derivative, $r_1$ has translation derivative $B$, and neither depends on $m$. The closure integral has $m$ derivative $2r(m)>0$. The inverse function theorem therefore keeps all three conditions exact for small positive widths. The radius stays positive and $`Q\to Q_*`$, $`E\to E_*`$. No bound on slew rate or detector bandwidth is imposed. As in the [bare optical example](../Live-Relay/Area.md#4-why-the-coefficient-is-sharp-in-this-model), the smooth one-way beam can source its own radius without constructing an operating apparatus.

## 4. The price of resolving a sign

For two equal-prior inputs whose currents are opposite, with common independent auxiliary systems and no side information, allow any common subsequent quantum channel and measurement. For the incoming coherent states the [overlap test](../Live-Relay/Quantum.md#1-a-closed-coherent-pulse) requires
$$
 N\ge n_p=-\tfrac14\log[1-(2p-1)^2]
$$
to achieve success $p>1/2$. Here $N$ is the total expected occupation of the sign-changing modes. It suffices to charge just those modes in $j$, or one may include further closed currents.

A centered time moment bounds this occupation. For any $u_0$ put $f(\omega)=\int c(u)e^{i\omega(u-u_0)}du$. On the positive half-line $f(0)=0$ by closure. For any $\alpha>0$,
$$
 0\le\int_0^\infty |f'+(\alpha-1/\omega)f|^2d\omega
 =\int_0^\infty (|f'|^2+\alpha^2|f|^2-2\alpha |f|^2/\omega)d\omega .
$$
The boundary term vanishes since $f=O(\omega)$ at zero. By reality, Parseval, and $\pi\hbar N=\sum_i\int_0^\infty|f_i|^2d\omega/\omega$, summing and optimizing $\alpha$ gives

```math
 \hbar N\le\sqrt{\int j(u)\,du\int (u-u_0)^2 j(u)\,du}.
```

The constant is sharp on the unrestricted line, as seen by taking $f=i\omega e^{-\alpha|\omega|}$. This example is outside the compact pulse class.

Take $`\bar s=\int R s_*db/E_*`$, $u_0=L\bar s$, and $`V_*=\int R(s_*-\bar s)^2db`$. The scaled second moment $`V=4\pi G_{\rm N}L\int(s-\bar s)^2 j\,du`$ satisfies

```math
 4\pi G_{\rm N}\hbar N\le\sqrt{EV},\qquad
 \sqrt V\le\sqrt{V_*}+\left(\int R z^2db\right)^{1/2}.
```

The latter follows from the optical source inequality and the triangle inequality. Combining with (2) gives a **necessary condition for a readable binary sign**,

```math
 \boxed{\displaystyle
 Q\le Q_*-2\left[\frac{4\pi G_{\rm N}\hbar n_p}{\sqrt{E_*}}-\sqrt{V_*}\right]_+^2 .} \tag{3}
```

If the right hand side is negative the specified success is impossible. This bound allows even a global measurement of the input. It prices preparation and a required success probability. It does not price the apparatus itself, and simultaneous sharpness of the estimates in (3) is not claimed.

**Outside condition (1)** a useful error estimate survives. Take any nonincreasing function $P_0$, for example $P_0(b)=\min_{0\le a\le b}P(a)$, and let

```math
 \varepsilon^2=\int_0^B (P-P_0)^2/R\,db,\qquad
 U=\left[4\pi G_{\rm N}\hbar n_p/\sqrt{E_*}-\sqrt{V_*}\right]_+ .
```

For $x=(\int Rz^2 db)^{1/2}$, dropping $\int P_0z\le0$ and applying Cauchy–Schwarz gives $`Q\le Q_*+2\varepsilon x-2x^2`$. Since $x\ge U$, it follows that

```math
 Q\le Q_*+\varepsilon^2/2-2[U-\varepsilon/2]_+^2 .
```

In particular $\varepsilon^2/2$ bounds how much any admissible pulse can improve upon the saturated arc, even without a sign condition.

**Without a peak bound** take $R=r_0$, $`s_*=t`$ in the same proof. Now $P$ is constant and no restriction on $B$ beyond feasibility is needed. One obtains
$$
 \boxed{\displaystyle Q \le 2Dr_0t-
        \frac{32\pi^2 G_{\rm N}^2\hbar^2 n_p^2}{r_0 B}.} \tag{4}
$$
Consequently along any sequence approaching the unrestricted optical supremum at fixed endpoints, the optimal sign success tends to $1/2$. Temporal concentration preserves an energy-weighted relative entropy while losing the occupation required for this bit. The conclusion concerns opposite coherent signs. It does not bound arbitrary alphabets by the same deficit or preclude the [many-slot coding protocol](../Live-Relay/Code.md).

## 5. A sharp change of regime

Take $r_0=1$, $r_1=3/5$, $B=9/4$. The area loss is $0.64$, whereas the unconstrained supremum for $Q$ is $0.657777\ldots$. In this example there is a critical peak
$$
             32.787411 < M_c < 32.787412 .
$$
For $M\le M_c$ every feasible input obeys $Q\le0.64$. For $M>M_c$ some smooth closed inputs have $Q>0.64$. This is a threshold for the optical comparison, before requiring a bit to be readable.

Here are details of the certification. For $32\le M\le33$ the endpoints are interior and (1) holds, using $R(B)>0.91$, $s_+<0.87$, $s_+>0.82$, and $\lambda(B)\le B/(M R(B))<0.08$. Over that interval $`Q_*`$ is continuous and strictly increasing. Indeed the lower ceiling optimizer remains feasible at the higher ceiling but has a different slope history, so the stability term in (2) is strictly positive there. The [rational check](../../collection/Finite-Memory/ceiling.py) brackets the unique root of $`Q_*=0.64`$. Nested feasible sets give the claim outside this interval as well.

For the computation write $C=R(B)$, $l=\lambda(B)$, $a=s_-$, still with $r_0=1$. Integrating the cosine arc gives the three moments $`I_j=\int R(s_*-a)^jdb`$,
$$
 I_0=(Ml+BC)/2,\quad
 I_1=Ml^2/4+lBC/2-B^2/(4M),\quad
 I_2=Ml^3/6+l^2BC/2+l(1-2B^2/M)/4-BC/(4M).
$$
Thus $`Q_*=2[W(a)I_0+(1-2a)I_1-I_2]`$, $`E_*=I_0`$, $`V_*=I_2-I_1^2/I_0`$.

For example at $M=40$, $`Q_*\simeq0.643328`$. With $G_{\rm N}\hbar=0.04$ in the chosen area units and success at least $`90\%`$, (3) reduces this upper bound to $0.635636$ approximately. Either the peak alone or the unrestricted sign estimate (4) alone leaves an upper bound above the area loss. Their combination excludes a violation in this example. These values illustrate the conditional source model. They give no independent justification for semiclassical gravity at a specified area scale.
