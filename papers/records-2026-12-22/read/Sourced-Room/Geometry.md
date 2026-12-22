[All studies](../../ORDER.md) · [Original source](../../collection/Sourced-Room/Geometry.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A geometry generated with the rulers and their flux

[Guide](README.md) · [Sharp matter minimum](Minimum.md) · [Dynamical check](Dynamics.md) · [Clock prediction](Clock.md) · [Radius limits](Reach.md)

## 1. Intrinsic curvature follows from equality

Use the [minimum data](Minimum.md), writing $\ell$ for proper radial distance, $r$ for area radius, $\chi=f/a$ for volume radius and $p=dr/d\ell$. Define
$$
 z=\frac{sf}{3a^2},\qquad y=\frac{U}{a},\qquad t=y^3,\qquad y^4-y=z^2.
$$
The metric and its derivative are explicitly

```math
 r=\chi\sqrt y,\quad \frac{d\ell}{d\chi}=\frac1y,\quad
 \frac{d\log y}{d\log\chi}=\frac{2(t-1)}{4t-1},\qquad
 p=\sqrt t\,\frac{5t-2}{4t-1}. \tag{1}
```

When $s\ne0$, $p>1$ away from the centre and increases strictly. Indeed both factors increase with $t\ge1$. The principal sectional curvatures of $d\ell^2+r(\ell)^2 d\Omega^2$ are
$$
 k_{\rm tang}=\frac{1-p^2}{r^2},\qquad
 k_{\rm rad}=-\frac{dp/d\ell}{r}.
$$
Both are negative. The central value follows from $p=1+5z^2/6+O(z^4)$,
$$
 \boxed{k_c=-5s^2/(27a^2).} \tag{2}
$$
At zero coupling $p=1$ and the intrinsic slice is flat. The nonzero case has varying curvature. It is not a constant-curvature hyperbolic space. Its large-radius behaviour follows from $y\sim \sqrt{|z|}$, so $\ell$ grows as $\sqrt{\chi}$ and $r$ as $\ell^{5/2}$. The sectional curvatures then decay towards zero. The label-space ball and its metric normalization were specified. The physical spatial metric was determined by equality.

## 2. Construct both Einstein constraints

Let $v$ denote the common angular eigenvalue of extrinsic curvature, $b_K$ the radial eigenvalue, and $\theta=b_K+2v$. The initial matter flux vanishes. In the positive-expansion convention of [Material Time](../Material-Time/Reduction.md) the momentum constraint is $dv/d\ell=(p/r)(b_K-v)$ and the Hamiltonian constraint is

```math
 \frac{1-p^2-2r\,dp/d\ell}{r^2}+v^2+2b_K v=\rho . \tag{3}
```

Define $\mu=r(1-p^2+r^2v^2)$, twice the Misner–Sharp mass in geometrized length units. Then $d\mu/d\ell=\rho r^2 p$ follows directly from (3) and momentum balance.

Here $p>0$. Use $r$ as the integration variable and set
$$
 \rho(r)=w^2/2+H(sf(r)/3),\qquad
 \mu(r)=\int_0^r \rho(x)x^2dx,\qquad
 v=\pm\sqrt{\frac{p^2-1}{r^2}+\frac{\mu}{r^3}},
 \qquad b_K=v+r\frac{dv}{dr}. \tag{4}
$$
These data exist for every finite label radius. The radicand is positive, and even and smooth at the centre, with limit $\rho_0/3-k_c$. Here $\rho_0=(3a^2+w^2)/2$. Also $b_K-v=O(r^2)$ ensures a smooth tensor in Cartesian coordinates. The last equation solves the momentum constraint. Differentiation of $\mu$ gives (3) in reverse. Regularity rules out an extra central mass. The two signs exhaust spherically symmetric embeddings with these matter data. We have not required all embeddings to be symmetric.

This establishes attainment of the minimum **on** the Einstein constraint surface. The [wave and Maxwell equations](Dynamics.md) give a local development on interior subregions. Minimization is a statement about comparing preparations at one clock reading. No principle of relaxation, population of such states in nature or static evolution is implied.

## 3. An asymptotically flat completion with no wall

The free-boundary interior can be part of a smooth complete initial slice. The label chart and uniform source need hold only inside. Here is an explicit continuation procedure, with all cutoffs smooth and constant on collars.

1. Use the increasing area coordinate. Continue (4) a little beyond the desired ball. Then taper $p-1$ to zero with $p\ge1$. Taper the radial scalar amplitude $f(r)$ and the clock speed $w(r)$ to zero, keeping $T$ spatially constant, the triplet velocities zero and $\mathcal F=0$. Release the constant-Jacobian condition outside. The spatial momentum stays zero. In the transition use the actual density
$$
 \rho=\tfrac12 w(r)^2+\tfrac12 p^2 f_r^2+f^2/r^2+g^2 f^6/(18r^4).
$$
Integrate $\mu_r=\rho r^2$ and continue (4) with this density and $p$. The radicand is strictly positive. Outside the matter support and the transition in $p$ we now have $p=1$ and $\mu=\mu_\infty>0$ constant. The integration adds positive mass from the taper. The answer is not a unique exterior mass fixed by the interior.
2. Continue that vacuum collar past $r>\mu_\infty$. Choose a smooth cutoff $\psi$ descending from one to zero entirely beyond that radius. There set

```math
 v=\pm\sqrt{\mu_\infty/r^3}\,\psi,\quad
 p^2=1-\frac{\mu_\infty}{r}(1-\psi^2),\qquad
 b_K=v+rv_r.
```

These formulas keep $\mu$ constant and $p>0$, so both vacuum constraints hold, including where $v=0$. The far end is exactly a time-symmetric Schwarzschild end. The regular centre and infinite exterior radial distance give a complete initial metric.

The exterior is written in the underlying canonical fields. It need not admit the interior clock representation when the clock stops. Returning $f$ to zero also compensates the integrated shifted source. This construction makes no claim about geodesic completeness of the four-dimensional evolution.

## 4. A boundary on one slice

Normalize radial null directions as $n\pm e_\ell$. The two initial area expansions are
$$
 \Theta_\pm=2(v\pm p/r),\qquad
 \Theta_+\Theta_-=\frac{4}{r^2}(\mu/r-1).
$$
The density in (4) is nondecreasing, so $\mu/r\le\rho(r)r^2/3$ and $d(\mu/r)/dr=\rho r-\mu/r^2>0$ away from zero. Also $\mu/r\ge\rho_0 r^2/3$. There is exactly one marginal radius in the untruncated minimizing family, at most $\sqrt{3/\rho_0}$ in area units. The ball can be cut off before it. Beyond this sphere both future expansions are negative on the contracting branch, and positive on the expanding branch. This is a local statement on this slice. It is not the location of an event horizon or a calculation of full two-way communication time.

At zero coupling the solution has $p=1$ and $v=b_K=\pm\sqrt{\rho_0/3}$. A spatially flat initial slice with matter is compatible with nonzero expansion. In contrast the [zero extrinsic curvature preparation](Uniform.md) has positive spatial scalar curvature and reaches $p=0$. Both preparations use identical $a,w,s$ and the same local matter law. The clock comparison in [Clock](Clock.md) explains how to tell them apart.

## 5. A cost of exact equality

The Hamiltonian constraint for any embedding reads
$$
 \rho=\mathcal R/2+\theta^2/3-\tfrac12|K_{\rm TF}|^2,\qquad
 \mathcal R=2k_{\rm tang}+4k_{\rm rad}.
$$
Here $K_{\rm TF}$ is the traceless part. At the minimum $\mathcal R\le0$ and $\rho>0$, so $|\theta|\ge\sqrt{3(\rho-\mathcal R/2)}$. The sign cannot change continuously on the connected cell. A large family with $s\ne0$ needs arbitrarily large expansion or contraction magnitude at its edge. Allowing that freedom is essential to (4). [Reach](Reach.md) treats a finite expansion allowance.
