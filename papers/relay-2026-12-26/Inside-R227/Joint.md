> **Earlier paper from R226.** Included for context. Navigation is local and separate R226 calculation links have been removed. [R227 guide](README.md)

# How many metrics can describe both waves and gravity?

**Daniel John Murray · The Bounded Observer · R226 · Analytical draft for independent review**

[Guide](README.md) · [Scalar waves](Scale.md) · Matter and focusing (R226) · Example calculation (R226)

There is a difference between finding a metric for each instrument and finding a metric that makes two instruments describe the same world. In the four-dimensional model below, independent scalar waves can admit **arbitrarily many** relative metrics. Adding a common gravitational source leaves **at most two**, even with unknown gravitational coupling. Two really can survive. When the source including its coupling is fixed, the remaining ambiguity requires a parallel null direction.

## 1 · What has to be shared

Take the connected smooth rank-two setting of [Scale](Scale.md), in signature $(+---)$. Require in addition

$$
 G(g)+\Lambda g=\kappa T,\qquad G(g)=\mathrm{Ric}(g)-\tfrac12 R_g g . \tag{1}
$$

Here $T$ is **one fixed covariant two-tensor on the labelled events**, and $\kappa\ne0,\Lambda$ are constants. We first allow each fit its own constants. This is also a comparison of tensors specified only up to one constant factor. A global rescaling $g\mapsto c g$ leaves $G$ unchanged, with $\Lambda\mapsto\Lambda/c$.

Gravity (R226) gives conditional physical premises for (1), using the other metric sign convention. Negating the metric preserves the covariant Ricci and Einstein tensors and negates the scalar curvature and the cosmological coefficient in (1). The fixed-source comparison here is an additional requirement. In particular converting counted particles into a covariant stress record can itself depend on the unknown ruler. We cannot use the result if we recalculate a different unconstrained $T$ for each fit. The wave carriers can be treated as arbitrarily weak probes in this model.

Choose any admitted metric $g$ as reference in the argument. Write $R=R_g$, nonconstant. By the wave equations every other labelled metric has the form

$$
 \tilde g=s g,\qquad s=A+B R>0.
$$

A genuinely different ruler has $B\ne0$. The wave equations also require $\tilde R$ nonconstant. Denote removal of metric trace by a superscript $\circ$. On covariant two-tensors this projection is unchanged by conformal rescaling. Put $q=B/s$. The connection difference for $\frac12\log s$ gives

$$
 (\widetilde{\mathrm{Ric}})^\circ=
 \mathrm{Ric}^\circ-q(\nabla^2R)^\circ+
 \tfrac32 q^2(dR\otimes dR)^\circ. \tag{2}
$$

Both metrics conserve $T$ by (1) and the contracted Bianchi identity. Contracting the same connection difference in the divergence gives, for $\sigma=\frac12\log s$,

```math
 0=s\widetilde{\nabla}^aT_{ab}-\nabla^aT_{ab}
 =2 T_{ab}\nabla^a\sigma-\mathrm{tr}_g(T)\partial_b\sigma.
```

Substitute (1). Since $q$ never vanishes, this says

```math
 \mathrm{Ric}(\nabla R,\cdot)=\Lambda\,dR . \tag{3}
```

The corresponding eigenvalue statement holds also in the alternative metric along $dR$ by interchanging the metrics and using $-\sigma$. Equation (3) alone can reject every alternative at a single event, if the reference fit and its cosmological coefficient are known.

## 2 · Why three distinct rulers are impossible

Suppose two different alternatives survive. In (2) their two nonzero $q$ values differ everywhere, since equality would imply proportional affine functions of $R$. Each left side is a constant multiple of $\mathrm{Ric}^\circ$ by (1). Inverting the two rows shows that **both** $(\nabla^2R)^\circ$ and $(dR\otimes dR)^\circ$ are multiples of $\mathrm{Ric}^\circ$.

Work on a small open set with $dR\ne0$ and $R\ne4\Lambda$, which exists by nonconstancy. There $(dR\otimes dR)^\circ\ne0$. Thus $\mathrm{Ric}$ and $\nabla^2 R$ are linear combinations of $g$ and $dR\otimes dR$. The gradient cannot be null at any point of this set. Otherwise the Ricci eigenvalue along the gradient would be $R/4$, contradicting (3).

For completeness these conditions give a local warped metric. The equation for the Hessian makes $d|dR|^2$ proportional to $dR$. Normalize the transverse coordinate to signed proper distance $t$ along the normals to the level sets, so $g=\varepsilon dt^2+g_t$, $\varepsilon=\pm1$, and $R=R(t)$. The Hessian restricted to the slices is proportional to $g_t$, hence $\partial_t g_t=2H(t,x)g_t$. Substitution of $`\Gamma^i{}_{tj}=H\delta^i_j`$ and $`\Gamma^t{}_{ij}=-\varepsilon H(g_t)_{ij}`$ gives $`\mathrm{Ric}_{ti}=-2\partial_iH`$. This is zero by (3). Therefore $H=a'/a$ and $g_t=a(t)^2\gamma$ for a fixed three-metric $\gamma$ of the appropriate signature.

The normal and tangential eigenvalues of mixed Ricci are $\Lambda$ and $(R-\Lambda)/3$. The $tt$ Ricci entry is $-3a''/a$, so $a''=\lambda a$ with $\lambda=-\varepsilon\Lambda/3$ and $a'^2=\lambda a^2+C$. The normal component of the contracted Bianchi identity gives

$$
 R'/2=(a'/a)(4\Lambda-R),\qquad R=4\Lambda+D/a^2
$$

with $D\ne0$. In particular $z=a^2$ varies over an interval.

For an alternative, $\tilde a^2=s a^2=Pz+Q$, $P=A+4B\Lambda$, $Q=BD\ne0$, and $d\tau/dt=\tilde a/a$ defines its normal coordinate. If $P=0$ then $\tilde a$ is constant. This product has scalar curvature independent of $\tau$, and $\gamma$ has constant scalar curvature since $R$ was a function of $t$ only. To exclude a purely local plateau as well, use the rank-two wave condition. Both $s$ and $s\tilde R$ are independent affine functions of $R$ over the entire patch. Their ratio has nonzero derivative wherever $dR\ne0$. Thus $P\ne0$.

By the reverse eigenvalue statement $\tilde a_{\tau\tau}/\tilde a$ must be constant. Differentiating $\tilde a_\tau=P a^2 a'/\tilde a^2$ gives

$$
 \frac{\tilde a_{\tau\tau}}{\tilde a}
 =\frac{P z}{(Pz+Q)^3}
   \left[\lambda Pz^2+3\lambda Qz+2QC\right].
$$

Clear denominators. A polynomial identity on an interval holds also at zero, so $Q\ne0$ forces the constant to vanish. Then $P,Q\ne0$ force $\lambda=C=0$, contradicting variation of $z$. This proves the bound of two. The same reasoning applies for spacelike and timelike gradients. The initial null possibility was excluded only in the putative three-ruler case.

## 3 · With fixed coupling the second ruler needs a parallel null direction

Suppose the covariant source $\kappa T$ is the same, allowing even the cosmological coefficient to be refitted. Write $u=s^{-1/2}$, $R=L+K/u^2$ with $K\ne0$. The trace of (1) in the two metrics gives

$$
 \tilde R=4\tilde\Lambda+u^2(R-4\Lambda)
 =4\tilde\Lambda+K+(L-4\Lambda)u^2.
$$

Rank two requires $L-4\Lambda\ne0$. The trace-free Ricci transformation is now particularly simple. The difference is $2(\nabla^2u)^\circ/u$, hence

```math
 \nabla^2u=\psi g,\qquad X=\nabla u,\qquad
 \mathrm{Ric}(X,\cdot)=\Lambda\,du .
```

The last statement uses (3). Taking the divergence of the Hessian gives $d\psi=4d\psi+\Lambda du$. Since $`d|du|^2=2\psi\,du`$, connectedness gives constants $c,z$ such that

$$
 \psi=-\Lambda u/3+c,\qquad Z=|du|^2=-\Lambda u^2/3+2cu+z.
$$

Put $N=\mathrm{Ric}-\Lambda g$. Take the divergence of $N(X,\cdot)=0$. By contracted Bianchi,

$$
 0=\tfrac12 X(R)+\psi(R-4\Lambda),
 \qquad K(cu+z)=(L-4\Lambda)\psi u^3 .
$$

The powers $0,1,3,4$ cannot cancel on the interval of $u$ values. Therefore $c=z=\Lambda=0$. Thus $du$ is parallel and null, and nowhere zero since a parallel covector vanishing at one point vanishes everywhere on a connected region. The full transformation

$$
 \widetilde{\mathrm{Ric}}=\mathrm{Ric}
  +2u^{-1}\nabla^2u+
 (u^{-1}\Box u-3u^{-2}Z)g
$$

leaves Ricci unchanged. Thus $\tilde G=G$ and $\tilde\Lambda=0$. Conversely a positive $u$ with parallel null differential always gives this equality. It must also pass the wave tests and mass signs. This proves that a single non-null gradient of scalar curvature anywhere, or a nonzero cosmological coefficient in a fit, suffices for uniqueness **with fixed source**. Indeed the entire ambiguity lies in the exceptional wave class of [Scale §5](Scale.md), since $R$ is a function of the parallel null coordinate.

## 4 · When the matter equations themselves agree

One can go beyond fitting the same stress tensor. Consider Einstein gravity coupled to a map $\Psi$ into a positive definite target with metric $m$, with no potential. A free scalar is the flat one-component case. Set $K_{ab}=m(\partial_a\Psi,\partial_b\Psi)$, and take

```math
 T=K-\tfrac12 g\mathrm{tr}_g K,\qquad
 \tau_g(\Psi)=\mathrm{tr}_g\nabla d\Psi=0 .
```

Here the covariant derivative includes the target connection. The stress tensor is conformally unchanged at fixed $\Psi$. For $\Lambda=0$ the Einstein equation is $\mathrm{Ric}=\kappa K$.

Suppose $du$ is parallel null and $u>0$. Its dual $X$ is parallel, so the curvature commutator annihilates it and $\mathrm{Ric}(X,X)=0$. Positivity of the target implies $d\Psi(X)=0$. The same connection difference as before gives

```math
 \tau_{u^{-2}g}(\Psi)=u^2\tau_g(\Psi)-2u\,d\Psi(X)=0.
```

The unchanged Ricci tensor gives the second Einstein equation too. Thus the ambiguity of section 3, when it occurs for this matter model, preserves the **entire coupled background solution** with identical matter fields and fixed coupling. Wave probes still have to pass their separate tests.

## 5 · An exact pair with positive energy

On a local patch $`1<u<2`$, $0<\theta<\pi/3$, set

```math
 g=2du\,dv+Hdu^2-a(u)^2(d\theta^2+\sin^2\theta\,d\varphi^2),
 \qquad a^2=\frac{2u^2}{8-u^2},
```

$$
 H=2a^2(1+2a''/a)P(\theta),\qquad P=-\log(1+\cos\theta).
$$
The vector $\partial_v$ is null and parallel since $g_{v\mu}$ is constant and no coefficient depends on $v$. Its covector is $du$. Denote the positive unit sphere metric by $\gamma$ and its divergence-of-gradient Laplacian by $\Delta_\gamma$. The derivative $P'=\sin\theta/(1+\cos\theta)$ gives $\Delta_\gamma P=1$. Direct contraction gives

```math
 \mathrm{Ric}=\gamma+\Phi\,du^2,\qquad
 \Phi=-2a''/a+\Delta_\gamma H/(2a^2)=1,\qquad
 R=-2/a^2=1-8/u^2 .
```

The non-spherical connection entries, up to lower-index symmetry, are $`\Gamma^v{}_{AB}=aa'\gamma_{AB}`$, $`\Gamma^A{}_{uB}=a'/a\,\delta^A_B`$, $`\Gamma^A{}_{uu}=\partial^A_\gamma H/(2a^2)`$, $`\Gamma^v{}_{uu}=\partial_u H/2`$ and $`\Gamma^v{}_{uA}=\partial_A H/2`$. Here $A,B$ are sphere indices. The angular term matters. Setting $H=0$ gives $\Phi=-48/(8-u^2)^2<0$, violating the null energy condition for positive coupling. A globally smooth function with $\Delta_\gamma P=1$ on a full closed sphere would integrate to a contradiction. This construction is local.

Use target $\mathbb R\times S^2$ with its positive product metric and the fields $\Psi=(u,\theta,\varphi)$. The scalar $u$ is harmonic since its differential is parallel. For the angular map the angular connection terms of the domain and target cancel. Mixed inverse entries with one angular index vanish and $g^{uu}=0$, so the remaining terms vanish too. With $\kappa=1,\Lambda=0$ this gives precisely $\mathrm{Ric}=K$. The stress tensor is

```math
 T=a^{-2}(2du\,dv+Hdu^2)+du^2 .
```

Raising an index maps a future causal vector to a positive multiple of its projection onto the Lorentzian $(u,v)$ plane plus a nonnegative multiple of the future null vector $\partial_v$. This is future causal, the dominant energy condition in this signature. Both $g$ and $u^{-2}g$ have exactly this $T$, the same fields and the same causal cones. Raising the index in the second metric only multiplies the result by $u^2$. Their scalar curvatures are $1-8/u^2$ and $u^2-8$.

Use the two observed wave rows $1,2+R$ with $(m^2,b)=(1,0),(2,1)$ in $g$. For $s=u^{-2}$ the alternative has $s\tilde R=R$ and $1=8s+R$. Thus take $(8m^2,b+m^2)$ and detector gain $\sqrt{s}$. Every normalized wave coefficient agrees. For $s=1+u^{-2}$ one can equally refit the waves using $(8m^2/9,b+m^2/9)$. But the Einstein tensor changes by

$$
 -\frac{6}{(1+u^2)^2}du^2 .
$$

The angular equations require zero cosmological coefficient and the $uv$ equation fixes the coupling, so no refit works. The independent replay (R226) computes curvature from the metric entries, checks both matter equations and checks all normalized wave coefficients at rational samples. It adds an arbitrary constant to $P$ to make the sampled jets rational. This is a coordinate change by a function of $u$ in $v$.

The two solutions predict different ratios of proper time on the **same labelled paths** at different events. The map itself labels $u$. The metric need not be identifiable from knowing all those background matter values. We have not shown equality of backreacting probe dynamics, all possible perturbations or quantum states. In fact the probe parameters are refitted. Opposite launches (R226) and nonlinear waves (R226) can distinguish the alternatives under additional physical assumptions. The example separates the question of reconstructing a world from specified observations from that of deriving its laws.
