[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Tail/CurvedStart.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Does the sign test assume flat spatial slices?

[Guide](README.md) · [Two-clock calculation](Curvature.md) · [The time-seven decision](Turning.md)

**Classical extension with the same three canonical rods.** The time-seven test survives both signs of small spatial curvature. Keeping the Cartesian profile of the rods would change the Einstein constraints. The correction below changes their strain but keeps their combined initial energy density constant. This is a result on a finite domain of dependence.

## 1. Three rulers on a space form

Let $p=c^2>0$ be the squared passive clock slope, $F^2=4\pi G(4+p)/3$, and $\kappa=\zeta F^2$ the sectional curvature of the initial spatial metric. Take $-1\le\zeta\le1/2$ and $F>0$ sufficiently small. The initial expansion is $h_0=\sqrt{F^2-\kappa}$. Only in the flat calculation did $F$ and $h_0$ agree. Use a geodesic ball of radius 20 with
$$
 d\ell^2=dr^2+s_\kappa(r)^2 d\Omega^2,\qquad
 s_\kappa''+\kappa s_\kappa=0,\quad s_\kappa(0)=0,\quad s_\kappa'(0)=1.
$$
Take the constant signal plateau, both clocks initially zero with normal velocities $1,c$, both probes zero, all other velocities zero. Use three scalar rods $\mathbf R=f(r)\mathbf n$ with $\mathbf n$ the unit angular vector. Choose
$$
 f'(r)^2+2 f(r)^2/s_\kappa(r)^2=3,\qquad f(0)=0,\quad f'(0)=1 . \tag{1}
$$
The left side is the sum of the three squared spatial gradients. Their total initial energy density is exactly $3/2$.

Put $z=\kappa r^2$, $f=r(1+v(z))$, $b(z)=(r/s_\kappa(r))^2=1+z/3+O(z^2)$. Use the positive square root in (1). With
$$
 N(v,z)=\sqrt{3-2(1+v)^2 b(z)}-1+2v
$$
the equation becomes $2zv'(z)+3v=N(v,z)$. Here $N(0,0)=N_v(0,0)=0$. The integral map

```math
 v(z)\longmapsto \int_0^1 t^2 N(v(t^2z),t^2z)\,dt
```

contracts a small closed ball of bounded analytic functions on a small complex disk with $v(0)=0$. Indeed $|N_v|<1$ there and $N(0,z)=O(z)$. Choose the disk small after choosing the ball. The fixed point is real on the real axis. Its first term is $v(z)=-z/15+O(z^2)$. For sufficiently small $F$ the entire initial ball lies in this patch. The profile has $f'>0$ and differs from a normal-coordinate rod by $O(|\kappa|)$ in every fixed smooth norm.

The momentum constraint holds because the total spatial current is zero and the extrinsic curvature is $h_0$ times the spatial metric, in the positive expansion convention. The Hamiltonian constraint is
$$
 6\kappa+6h_0^2=16\pi G(4+p)/2 .
$$
The switch vanishes initially. Equations (1) and this constraint are exact. Without the change of rod profile the sum $1+2r^2/s_\kappa^2$ would vary with radius.

## 2. Use a homogeneous comparison without assuming homogeneous rod stress

The actual rods have a small anisotropic stress. Introduce a comparison geometry with the same initial metric and extrinsic curvature. Its homogeneous source has two free clocks and an isotropic component of density $3/(2a^2)$ and pressure $-1/(2a^2)$. In proper time the comparison obeys
$$
 \left(\frac{\dot a}{a}\right)^2
 = F^2\left(\lambda a^{-6}+(1-\lambda)a^{-2}\right)-\kappa a^{-2},
 \qquad \lambda=\frac{1+p}{4+p}.
$$
The comparison is auxiliary. The actual model retains three scalar field equations, including their stresses. Conformal time is $d\sigma=dt_{\rm proper}/a$ and harmonic time has $d\sigma=a^2d\tau$. The homogeneous clocks are $\tau,c\tau$. Differentiation gives
$$
 \boxed{\quad Q=\frac{a_{\sigma\sigma}}a+\kappa
 =F^2(1-\lambda-\lambda a^{-4}).\quad} \tag{2}
$$
The explicit curvature term cancels. The initial derivative still knows about $h_0$.

To control the comparison, use common harmonic coordinates, initialized with identical lapse, shift and spatial coordinates. For example choose harmonic spatial coordinates of the initial space form by solving the radial first-harmonic equation $(s_\kappa^2 u')'=2u$ with $u(r)=r+O(\kappa r^3)$. On the small curvature patch these are time-independent harmonic coordinates for the comparison and differ from geodesic normal coordinates by $O(\kappa)$. Their existence also follows by solving the harmonic Dirichlet problem with normal-coordinate boundary values on a slightly larger fixed ball and perturbing the Euclidean operator. Use an interior subdomain.

For the true metric the coordinate functions obey the homogeneous scalar equation, so $S/c=\tau$ exactly. The rods differ from the three harmonic spatial coordinates by $O(|\kappa|+x^2)$ by their initial data and their quadratic interaction sources. The driving clock differs from $\tau$ by $O(x^2)$. Use the wave estimates of [Curvature, section 2](Curvature.md) on the enlarged slab through time 11. The stress of the spatial coordinate gradients in the comparison metric differs from that of its isotropic component by $O(|\kappa|)$ since the spatial metric in those coordinates is $a^2(\delta_{ij}+O(|\kappa|))$. Hence the actual matter source differs from the comparison stress by $O(|\kappa|+x^2)$ plus terms linear in the metric error. The metric initial difference and first derivative difference vanish. The reduced Einstein energy estimate and $G=O(F^2)$ give
$$
 g-g_{\rm cmp}=O\big(F^2(|\kappa|+x^2)\big).
$$
All estimates use smooth norms with spare derivatives on the interior domain. The uniform continuation follows from the flat limiting solution on a finite region. This argument would fail if the initial extrinsic curvature already differed at order $F^3$.

## 3. How the signal reaches the centre

Subtract the two clock equations and divide by $x^2$. Replace only the metric operator by the comparison operator, keeping the exact normalized source $J$. The change in the solution is $O(F^2(|\kappa|+x^2))$ by the same differentiated wave estimate as for the metric error. In the comparison take spherical means about the chosen observation point. For the rescaled radial field $u=a s_\kappa (T-S/c)/x^2$ the equation is

```math
 (\partial_\sigma^2-\partial_r^2-Q)u=a^3s_\kappa\,\overline J .
```

This is obtained by differentiating $s_\kappa$ twice. At the centre $u=0$, and the derivative gives the unscaled field times $a$. Equivalently the flat retarded kernel with potential $-Q$ is multiplied by $r/s_\kappa(r)=1+O(|\kappa|)$ when using space-form volume. The same computation applies to every central point by the local isometries of the comparison slice. The required balls lie within the normal neighbourhood. No wraparound or antipodal paths are used.

The source is strictly timelike to these late observations. At $p=2$ we have $\lambda=1/2$, so (2) gives $Q=2F^2 h_0\sigma+O(F^4)$. Use the same midpoint convolution as in Curvature. Endpoint scale factors differ from one by $O(F)$ and source errors are $O(F+x^2)$. With $Y(s)$ defined in [Turning](Turning.md), the result is
$$
 \boxed{\displaystyle
 \frac{8\pi Y(s)}{F^2 h_0 x^2}
 = I-(s+1.5)E_0+O(F+x^2/F).}
$$
In particular **the same opposite signs at time seven** persist for $F\to0$ and $x^2/F\to0$, uniformly on the stated curvature range. The normalization is $F^2 h_0$, not generally $h_0^3$. At $p=1$ the quadratic law similarly uses $F^2/5$ in place of $H^2/5$.

This checks a particular way of varying spatial geometry while holding the initial reference energy fixed. The observer's rods still have a Euclidean internal component metric, and the design uses a radial profile in rod coordinates and the flat inverse. The result is a stability theorem for that family. It does not derive dimension, the Einstein equations, global topology or the metric of the actual universe. The quantum model of [Scale](Scale.md) uses flat spatial sections.
