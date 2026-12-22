[All studies](../../ORDER.md) · [Original source](../../collection/Reading-Law/Band.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A finite separator estimate for the gravitational energy calculation

[Guide](README.md) · [Application](Budget.md) · [Geometric rigidity](Rigidity.md)

## 1. Geometric input

Use the weighted separating surfaces of [Munteanu and Wang, §§2–3](https://arxiv.org/pdf/2607.06508#page=3), in particular their (2.3) and Proposition 2.1. That paper proves an estimate for the ordinary Laplacian with a scalar curvature lower bound. We need a related quadratic form **with variable scalar curvature inside the integral**. We give the adaptation explicitly. This is not a citation of their theorem for that stronger statement.

Let a smooth compact band in an oriented Riemannian three-manifold admit a smooth coordinate function $d$ with values from $R-L$ at the inner boundary to $R+L$ at the outer boundary, strictly intermediate inside, $|\nabla d|\le2$. The two faces are regular levels. Critical points inside are allowed. We require that a minimizing weighted separating surface have a connected component $\Sigma$ enclosing a specified compact core of volume at least $V_0$. This holds in a spherical shell of topology $S^2\times[0,1]$ surrounding a ball. In the complete one-ended application choose filled annuli as below.

Suppose the region including the core carries a smooth field $X$ with $|X|\le B_0$ and $`\mathrm{div}\,X\ge s_0>0`$. Then $|\Sigma|\ge s_0 V_0/B_0$ by the divergence theorem. The flux here may be a mathematical test field. It need not be a separate material species.

For $0<\gamma<3$ let $\lambda$ be the first Dirichlet eigenvalue of $-2\gamma\Delta+\mathcal R$ on a slightly larger connected precompact domain containing the closed band. This choice keeps a positive first eigenfunction $w$ smooth and positive through both faces. The convention is $`\Delta=\mathrm{div}\,\nabla`$. Define
$$
 d_\gamma=\frac{3-\gamma}{4-\gamma}>0 .
$$
We claim
$$
 \boxed{\lambda\le\frac{8\pi B_0}{s_0 V_0}
                 +\frac{2\pi^2}{d_\gamma L^2}.}\tag{1}
$$

## 2. The test function and constants

Use weight $u=w^\gamma$ and prescribed curvature term
$$
 h=\frac{\pi}{d_\gamma L}\tan\left(\frac{\pi(R-d)}{2L}\right).
$$
It tends to $+\infty$ at the inner face and $-\infty$ at the outer face. Direct differentiation gives
$$
 |\nabla h|\le d_\gamma h^2+\frac{\pi^2}{d_\gamma L^2} .
$$
The weighted area minus weighted prescribed-volume functional supplies a smooth stable separator in dimension three. Use the test $u^{-1/2}$ on its enclosing component and zero on the other components. Write $A_\Sigma$ for the second fundamental form, $K_\Sigma$ for Gauss curvature and $a=\partial_\nu\log u$ in the outward normal.

After integrating the surface Laplacian term by parts, the stability inequality of the reference reads
$$
 0\le\int_\Sigma\left[
 K_\Sigma-\frac34|\nabla_\Sigma\log u|^2-\frac12 a^2+
 \frac{\Delta u}{u}-\frac{|A_\Sigma|^2}{2}
 -\frac{h^2}{2}-\partial_\nu h-\frac{\mathcal R}{2}\right] .
$$
The mean curvature is $h-a$, so $|A_\Sigma|^2\ge(h-a)^2/2$. The eigenfunction equation gives the precise cancellation
$$
 \frac{\Delta u}{u}=\frac{\mathcal R-\lambda}{2}
       +(1-1/\gamma)|\nabla\log u|^2 .
$$
With $c_\gamma=1/\gamma-1/4>0$, the integrand is bounded above by
$$
 K_\Sigma-\lambda/2-c_\gamma|\nabla_\Sigma\log u|^2
 -c_\gamma(a-h/(4c_\gamma))^2-d_\gamma h^2-\partial_\nu h .
$$
Here $3/4-1/(16c_\gamma)=d_\gamma$. The last two terms together are bounded by $\pi^2/(d_\gamma L^2)$. By Gauss–Bonnet a connected closed orientable surface has integrated Gauss curvature at most $4\pi$. Therefore
$$
 (\lambda/2-\pi^2/(d_\gamma L^2))|\Sigma|\le4\pi.
$$
This proves (1). The use of a single enclosing component matters. Bounding the total integral by $4\pi$ on a disconnected surface would not work.

## 3. Passing to arbitrarily distant bands

Take a complete, one-ended manifold with finite first Betti number. Use smooth proper approximations to distance and the connected enclosing-component statement of [Proposition 2.1](https://arxiv.org/pdf/2607.06508#page=4). More explicitly, take the connected component of each sufficiently large regular sublevel containing a basepoint, then fill its bounded complementary components. Include loops spanning real first homology in the first core. To see the separation directly, any connected two-sided closed surface outside the core has zero intersection with every loop by this choice of generators. A nonseparating surface would have a loop crossing it exactly once. Thus the relevant components separate. Two boundary components of a connected filled core facing the connected exterior would likewise allow a loop crossing one of them exactly once, contradicting the same argument for boundaries outside the first core. A path from the core to infinity has total oriented intersection one with the minimizing boundary, so some connected component encloses the core on its compact side. Here one end ensures the other side is the only unbounded one. The boundary towards the unique unbounded end is connected for sufficiently large levels under the stated topological hypothesis. Two such boundaries enclose a compact band. The enclosing component supplied by the proposition lies outside the filled inner region and encloses it. For a global chart diffeomorphic to $\mathbb R^3$, one can instead choose smooth nested coordinate spheres arbitrarily far apart in proper distance. At least one component encloses the inner ball by separation and the homology of the annulus.

Only bands with arbitrarily large $L$ are needed. Choose the boundaries with mutual distance exceeding $10L$, using completeness and compactness. This leaves ample room to choose $d$ strictly between the boundary values, without using the original exhaustion function in any filled cavities. For instance, use a smoothed distance to the inner boundary, truncated to constants in collars of both faces, rescaled to the desired interval. A Lipschitz cutoff changing by $2L$ between distances $2L$ and $8L$ has slope at most $1/3$. Smooth inside the compact transition region with gradient bound one, keeping its range and constant collars by a smooth scalar cutoff. Mix it by a sufficiently small positive fraction with a smooth defining function for the two faces taking strictly intermediate values elsewhere. The resulting $d$ has nonzero normal derivatives at the faces and gradient bound two.

The volumes of the enclosed cores diverge. Indeed for almost every geodesic radius the volume $V$ obeys $s_0 V\le B_0 V'$ by the divergence theorem for balls or smooth cutoff approximation. This also rules out a finite-volume end accounting for the whole exhaustion. Bands and their slightly enlarged domains can be taken outside any prescribed compact set $C$.

For each fixed $0<\gamma<3$, (1) therefore supplies normalized compactly supported smooth tests outside $C$ with quadratic form arbitrarily close to or below zero, by Dirichlet approximation. If $\mathcal R$ is bounded below then

```math
 \boxed{\inf_{v\in C_c^\infty(M\setminus C),\,\int v^2=1}
       \int (6|\nabla v|^2+\mathcal R v^2)\le0 .} \tag{2}
```

Indeed a strictly positive lower bound at 6 would persist at $2\gamma$ just below 6 by writing the latter form as $\gamma/3$ times the former plus $(1-\gamma/3)\int\mathcal R v^2$. This avoids any uniform upper bound on gradients of a family as $\gamma$ varies.

## 4. A finite observational version

On such a band and core, with the matter law of [Budget](Budget.md) valid on the enlarged domain and the flux and field bounds through the core, one has for every $\beta\ge1$ and $0<\gamma<3$

```math
 6H_*^2\ge 2\rho_0+\beta\sqrt{2\gamma}|s|-(\beta^2-1)T
               -\frac{8\pi\sqrt T}{|s| V_0}
               -\frac{2\pi^2}{d_\gamma L^2} .\tag{3}
```

Here $`H_*`$ can be taken as the expansion bound on the enlarged domain. For a source of fixed sign and magnitude at least $s_0$, replace $|s|$ by $s_0$. The proof uses integration by parts against a square and the lower flux across the enclosing surface. Upper errors in the rate or energy allowance must be propagated separately.

This gives a falsifiable inequality on a finite region if the preparation, geometric coverage and flux assumptions can be checked there. It does not turn measurements in a small central cell into evidence about the end of an infinite slice. In particular the weaker finite inequality can be vacuous at small widths. Its surface and width penalties have different physical origins.
