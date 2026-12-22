[All studies](../../ORDER.md) · [Original source](../../collection/Sourced-Room/Minimum.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A sharp energy bound in the coordinates of the measuring fields

**Bounded Observer • 21 December 2026 • Classical result for independent review**  
[Guide](README.md) · [Einstein constraints](Geometry.md) · [Fixed metric result](../Common-Cone/Observables.md) · [Checks](Checks.md)

## 1. Specify the comparison before choosing a geometry

Here the rulers can stretch as well as the gauge fields. Their own gradient energy must be counted. Minimize the **proper integral of matter energy seen by the hypersurface normals**. It depends on the slice. An asymptotic mass or a gravitational action would be a different quantity.

Use $8\pi G=1$, zero cosmological constant and positive expansion $K=\mathcal L_n h/2$ for spatial metric $h$ and future normal $n$. Take the positive branch of [the earlier split](../Common-Cone/Separation.md) with conventional coupling. Use a specific member of the [joint energy family](../Common-Cone/Together.md).

* Three neutral canonical scalar fields $\phi^A$ with constant positive unit kinetic metric give a smooth orientation-preserving chart onto $|\phi|\le F$. This is a ball in **field values**. Its physical size and shape have yet to be determined.
* A separate free scalar clock $T$ initially constant in space with normal derivative $w>0$ contributes $w^2/2$ to the energy with zero spatial momentum.
* A source-free Abelian gauge pair has ordinary magnetic two-form $\mathcal F=d\mathcal A$. Use the mixed magnetic coefficient

```math
 L=\frac{g}{3}(\phi^1 d\phi^2\wedge d\phi^3+
              \phi^2 d\phi^3\wedge d\phi^1+
              \phi^3 d\phi^1\wedge d\phi^2),
 \qquad dL=g\,d\phi^1\wedge d\phi^2\wedge d\phi^3 .
```

The electric coefficient and scalar potential vanish. Let $\widehat B$ be the vector corresponding to $`\mathcal F+\phi^*L`$ by contraction with the proper volume form. Ordinary magnetic flux remains closed.
* Fix a **constant proper density of labels** $J=a^3>0$, so $`d\phi^1\wedge d\phi^2\wedge d\phi^3=J\,d{\rm vol}_h`$. Then $`\mathrm{div}\,\widehat B=s=gJ`$. This preparation fixes the proper volume $4\pi F^3/(3J)$ and hence the volume radius $R_v=F/a$. The radial proper distance and the area of the boundary are outputs.

The local matter density has the form
$$
 \rho=\frac{w^2}{2}+\frac12 |d\phi|^2+\frac12|\widehat B|^2+\rho_+,
 \qquad \rho_+\ge0 .
$$
Here $\rho_+$ contains squares of shifted scalar momenta and electric displacement. Both vanish in the construction below. Allow free boundary values consistent with the chart and constraints. The comparison includes anisotropic geometries. The spatial metric is unknown, while the internal kinetic metric of the scalar labels is flat in this calculation. [Target](Target.md) removes that last restriction. Bounded observation alone does not impose these premises.

## 2. What a level of readings must carry

Set $f=|\phi|$ and $`\Sigma_f=\{|\phi|=f\}`$ for $`0<f\le F`$. Write $u=|\nabla f|>0$, $\nu=\nabla f/u$, $b=\widehat B\cdot\nu$ and $d\mu_f=dA/u$. Change of variables or the coarea formula gives

```math
 \int_{\Sigma_f} d\mu_f=\frac{4\pi f^2}{J},\qquad
 \int_{\Sigma_f} ub\,d\mu_f=\int_{\Sigma_f} b\,dA=\frac{4\pi g f^3}{3}.
```

The second identity is Gauss' theorem for the shifted field. Thus the $d\mu_f$ mean of $ub$ is $P(f)=sf/3$ irrespective of shape or distribution of magnetic flux over the level.

The radial field coordinate contributes $u^2$ to $|d\phi|^2$. On the tangent plane of the level surface the two singular values of the label map have product $J/u$. Their squared sum is at least $2J/u$. Tangential drift of the labels along the physical normal adds a nonnegative square. Consequently
$$
 \rho-\frac{w^2}{2}\ \ge\ \frac{u^2+b^2}{2}+\frac{J}{u}. \tag{1}
$$
This counts all three measuring gradients. Omitting their cost gives a different optimum.

## 3. An exact error term

At each $f$, choose $U=U(f)\ge a$ as the unique root
$$
 U^4-JU=P^2,\qquad
 \lambda=P/U^2,\qquad H(P)=U^2+\frac{J}{2U}.
$$
The polynomial increases strictly on $[a,\infty)$, starts at zero before subtraction of $P^2$, and diverges. Thus $1-\lambda^2=J/U^3>0$. Direct expansion gives
$$
 \boxed{
 \frac{u^2+b^2}{2}+\frac{J}{u}-H(P)-\lambda(ub-P)
 =\frac{(b-\lambda u)^2}{2}
  +\frac{J (u-U)^2(u+2U)}{2U^3 u}.} \tag{2}
$$
Both terms on the right are nonnegative. The term linear in $ub-P$ integrates to zero on each level. Thus

```math
 \boxed{
 E_{\rm mat}\ \ge E_*=\frac{4\pi}{J}
      \int_0^F f^2 \left(\frac{w^2}{2}+H(sf/3)\right)df .} \tag{3}
```

No symmetry of the competing metric, extrinsic curvature or flux was used. The exact excess is the integral of the two squares in (2) plus the omitted terms in (1). These are the normal drift square, the squared difference of tangential singular values, the tangential magnetic square, each with factor $1/2$, and $\rho_+$. A near minimum bounds the integrated departures. It gives no pointwise control over thin layers.

## 4. The equality geometry

Equality for smooth fields forces $u=U$, $b=P/U$, zero tangential magnetic field, no normal drift, equal tangential stretches $\sqrt{J/U}$ and $\rho_+=0$ everywhere. Because $\phi$ is the coordinate chart, the metric is then fixed in those coordinates. Writing $`\phi=f\,\mathbf n`$ with $\mathbf n$ a unit vector of field labels gives
$$
 \boxed{h=\frac{df^2}{U(f)^2}+r(f)^2 d\Omega^2,\qquad
       r=f\sqrt{U/J},\qquad d\ell=df/U.} \tag{4}
$$
Indeed the radial and angular directions are orthogonal and the target angular metric $f^2d\Omega^2$ pulls back with stretch squared $J/U$. Its proper volume is exactly $`f^2 df\,d\Omega/J`$. The origin is regular because $U=a+O(f^2)$ is smooth and even, so $r=\ell+O(\ell^3)$ with smooth odd extension.

The ordinary gauge choice $\mathcal F=0$ works. Its shifted field is radial with magnitude $g f^3/(3r^2)=P/U$ including the sign of $g$. Set the displacement and triplet momenta to zero. Then the total spatial momentum vanishes, including the contribution of the spatially constant clock. [Geometry](Geometry.md) constructs extrinsic curvature satisfying both Einstein constraints. Thus (3) is an attained minimum over the indicated constrained data, not merely an infimum over formal metrics. Only the intrinsic metric and minimizing matter data have been fixed by equality. There is freedom in the spacetime embedding.

## 5. Scales and a sharp finite budget

For a pointwise matter density allowance $\rho_{\max}$ the necessary and sufficient condition on this free-boundary ball is
$$
 w^2/2 + H(sF/3)\le \rho_{\max}.
$$
Necessity follows by the shell bound at the outer level, and sufficiency by (4) with its gravitational completion, since $H$ is even and increasing for positive argument. Indeed $H'(P)=P/U^2$ by implicit differentiation. The cap does not impose a separate bound on extrinsic curvature or demand two-way communication with the boundary.

Let $\rho_0=(3a^2+w^2)/2$. Below $\rho_0$ there is no admissible cell. For $s\ne0$ and $\rho_{\max}\ge\rho_0$ determine $U_c\ge a$ from $U_c^2+J/(2U_c)=\rho_{\max}-w^2/2$. Then
$$
 F\le \frac{3}{|s|}\sqrt{U_c^4-JU_c}.
$$
At $s=0$ the minimum is constant per volume for all $F$ and no such size bound follows from the matter cap alone.

Near zero put $z=sf/(3a^2)$. The dimensionless root $y=U/a$ solves $y^4-y=z^2$, so $y=1+z^2/3-2z^4/9+O(z^6)$. Integrating the shell density gives

```math
 \frac{E_*}{\mathrm{Vol}}-\rho_0
 =\frac{s^2 R_v^2}{30}-\frac{s^4 R_v^4}{1134 a^2}
       +O(s^6 R_v^6/a^4).
```

The leading term reproduces [the flat minimum](../Common-Cone/Observables.md). The first correction is negative. The exact flat competitor has radial stretch $u=a$ instead of $U$ and strictly larger energy when $s\ne0$, by (2). This comparison includes the energy of the measuring fields in both cases.

For large $|P|$, $U\sim\sqrt{|P|}$ and $H(P)\sim |P|$. At fixed nonzero $s$ the mean total density grows as $|s|F/4$. This is slower than the flat quadratic extrapolation and faster than the fixed hyperbolic **gauge-only** saturation. The latter ignored strain. Large balls in this family require arbitrarily large local resources and need not be accessible from the centre.

## 6. Stability of the lower bound to an imperfect source

Keep the calibrated label density $J$ fixed but allow a field-dependent coupling such that $`|\mathrm{div}\,\widehat B-s|\le\eta`$. Then the mean of $ub$ on each level differs from $P(f)$ by at most $\eta f/3$. Use (2) with the actual mean and $|H'|\le1$. The mean energy lower bound can drop by at most $\eta F/4$. This is a one-sided result. Inhomogeneity can increase the energy. Simultaneous uncertainty in $J$ is a different problem.
