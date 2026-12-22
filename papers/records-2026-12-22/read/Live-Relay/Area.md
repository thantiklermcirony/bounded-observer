[All studies](../../ORDER.md) · [Original source](../../collection/Live-Relay/Area.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A sharp optical bound with fixed endpoints

[Guide](README.md) · [Coding interpretation](Code.md) · [Numerical tests](../../collection/Live-Relay/area.py) · [Output](../../collection/Live-Relay/area.txt) · [Incident quantum model](Quantum.md)

**The result concerns a specified coherent-state relative entropy in nats.** It tests which optical observations control that quantity when null focusing is nonlinear. It does not replace a black-hole entropy derivation. It is unrelated to inferring entanglement from link probabilities, the error identified in the project's [earlier correction](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/inside-2026-12-20/CORRECTION.md).

## 1. Two explicit inputs

1. Use the chiral incident algebra and affine vacuum of [Quantum](Quantum.md) on $`0<u<L`$. For the current of a closed coherent pulse $c$, the relative entropy of its restriction against vacuum is

```math
 S_{\rm rel}=\frac{2\pi}{\hbar}\int_0^L\frac{u(L-u)}L\,c(u)^2du .
```

This is [Garbarz and Palau, Eq. (43)](https://arxiv.org/pdf/2209.00035#page=9) in units with incident energy $\int c^2$. The compactly supported primitive implements the displacement. The two relative entropy orders agree here, by translating both states by the inverse displacement and using the even quadratic expression. Independent modes add. Write $j=\sum c_i^2$ for the total of the modes being charged.
2. Use the affine null constraint on the torus with the excess coherent stress as a mean source and nonnegative remaining focusing,

```math
 -r''=\frac{4\pi G_{\rm N}}r\,j+f_{\rm other},\qquad
 f_{\rm other}\ge0,\quad r>0 .
```

The area is $r^2$ per unit coordinate torus. Restore $G_{\rm N}$ and $\hbar$ with light speed one. This is a conditional semiclassical identification. In particular it fixes a reference vacuum for the free incoming modes and subtracts any vacuum stress consistently. The calculation does not quantize the geometry or derive that vacuum prescription.

Related work includes [Bousso, Casini, Fisher and Maldacena](https://arxiv.org/abs/1404.5635) on a vacuum-subtracted entropy on light sheets in weak gravity. The information quantity, nonlinear radius evolution and hypotheses here differ. Failure of a comparison below does not refute their theorem.

## 2. The data and the inequality

Use $s=u/L$, $r_0=r(0)$, $r_1=r(L)$ and set
$$
 v=Lr'(0),\quad R(s)=r_0+vs,\quad
 B=L[r'(0)-r'(L)],\qquad D=R(1)-r_1 .
$$
$B$ is the scaled loss of slope and $D$ is the endpoint shortfall below the initial tangent. Suppose $`0<D<B`$ and $-r_0/2\le v\le r_0$. Put $t=1-D/B$. Then
$$
 \boxed{4G_{\rm N}\hbar S_{\rm rel}\le 2Dt(r_0+vt) .} \tag{1}
$$
This is the supremum at the given optical endpoints, allowing smooth pulses of arbitrarily high peak intensity, no extra focusing and no cost for a downstream reader. If additional positive loads are required, it remains an upper bound.

To prove it define the positive measure $dF=L(-r''(u))du$ in the variable $s$. Its mass is $B$, its first moment is $Bt$, and $r(Ls)\le R(s)$ by concavity. Therefore
$$
 4G_{\rm N}\hbar S_{\rm rel}
 \le 2\int s(1-s)r(Ls)dF\le 2\int h(s)dF,\qquad
 h(s)=s(1-s)(r_0+vs).
$$
The exact tangent remainder is
$$
 h(t)+h'(t)(s-t)-h(s)=(s-t)^2[r_0-v+v(s+2t)].
$$
The bracket is nonnegative on the unit square by the stated range of $v$. Integration proves (1). If $v=0$ the deficit below the right side includes at least $2r_0\int(s-t)^2dF$, quantifying the cost of spreading the focusing over the interval.

## 3. A sharp threshold for an initially parallel bundle

For $r'(0)=0$ the initial and final areas are $A_0=r_0^2,A_1=r_1^2$. The endpoint comparison simplifies to
$$
 A_0-A_1-2Dr_0(1-D/B)=D^2(2r_0/B-1).
$$
Thus **every** pulse with these optical data obeys $S_{\rm rel}\le (A_0-A_1)/(4G_{\rm N}\hbar)$ if $B\le2r_0$. For $B>2r_0$ some smooth pulses violate this particular comparison, although many need not. An observer given just the initial and final areas lacks the final slope. With no slope constraint at all the same two areas allow a supremum $2Dr_0$ for $4G_{\rm N}\hbar S_{\rm rel}$.

A physically motivated sufficient condition is that the radius stays positive with nonnegative focusing through a further affine distance $d$. Concavity gives $r_1+d r'(L)>0$, hence $`B<Lr_1/d`$ at zero initial slope. Maintaining the same congruence for $d\ge Lr_1/(2r_0)$ already suffices. The comparison can fail when light rays are about to meet shortly after the reading. The congruence condition is an extra assumption, not a general law of memory.

## 4. Why the coefficient is sharp in this model

Choose a smooth odd function supported in $(-1,1)$ with unit squared integral. In scaled coordinate $s$, concentrate a closed pulse of this shape in width $\varepsilon$ about $z$. Normalize $`4\pi G_{\rm N} L^2 j(Ls)=Q\,\varepsilon^{-1}b((s-z)/\varepsilon)^2`$. Here $Q>0$ is fluence in scaled units and $`\int c\,du=0`$. Before the pulse the radius is $R(s)$. In the coordinate $x=(s-z)/\varepsilon$, for $p=dr/ds$ the equations on the pulse are
$$
 dr/dx=\varepsilon p,\qquad dp/dx=-Q b(x)^2/r .
$$
Starting from $r=R(z-\varepsilon),p=v$ they have smooth parameter dependence at zero width on the fixed interval because $R(t)>0$. Continue by an affine segment afterwards. The limiting map from $(z,Q)$ to $(D,B)$ is $B=Q/R(z),\ D=(1-z)B$. Its Jacobian determinant is $-B/R(z)\ne0$. By the inverse function theorem adjust $z,Q$ at small positive widths to keep **both endpoints and slopes exactly fixed**, with $z\to t,Q\to B R(t)$. The resulting radius stays positive by concavity and positive endpoints. During the pulse $r\to R(t)$ uniformly, and the integral tends to the right side of (1). Smoothness here imposes no uniform peak bound in the limit.

For this sharpness argument the bare optical solution can be realized by $`ds^2=-du\,dv+r(u)^2(dx^2+dy^2)`$ with a wave in the $u$ direction alone, no background gradients and the unused fields constant. The mixed field equations then vanish. It is a comparison subfamily of the action. It lacks the operating clocks, references and other beams of [Four](Four.md). It does not demonstrate a working detector saturating (1).

## 5. Numerical countercheck

For $L=r_0=1,v=0,r_1=0.6$ the area change is always 0.64. Solving the smooth pulse equations at halfwidth 0.001 and tuning both endpoint conditions gives

| Slope loss $B$ | Limiting centre | Computed $4G_{\rm N}\hbar S_{\rm rel}$ | Supremum |
|---:|---:|---:|---:|
| 1 | 0.60 | 0.47986 | 0.48 |
| 2 | 0.80 | 0.63963 | 0.64 |
| 4 | 0.90 | 0.71917 | 0.72 |

[The program](../../collection/Live-Relay/area.py) also checks two initial slopes different from zero. These examples demonstrate a distinction between the coherent input relative entropy and an area difference. A single physical observer's accessible information still has to be priced separately. [Code](Code.md) does so under idealized access conditions.
