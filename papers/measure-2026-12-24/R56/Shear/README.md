# What the expansion rate misses

**R56 · A gravity check on the one-region premise**  
[Local curvature test](Local.md) · [Change the dust profile](index.html) · [Two-clock theorem](../Selection/Pooling.md) · [Curvature arithmetic](check.py) · [Output](results.txt) · [Exact metric check](planar.py) · [Lean](Shear.lean)

A universe can change how its matter stretches in different directions while keeping exactly the same total volume history. This exposes the danger of interpreting the [material contact identity](../Selection/README.md) as a complete gravitational equation.

## 1. Test the missing assumption

For irrotational comoving dust let $\Theta_{ij}=h g_{ij}+\sigma_{ij}$ be the expansion tensor on a proper-time slice, with trace $3h$ and trace-free shear $\sigma$. Use $`\|\sigma\|^2=\sigma_{ij}\sigma^{ij}`$, twice the scalar shear convention. Denote the spatial scalar curvature by $\mathcal R$. The energy and momentum constraints in general relativity are

```math
 h^2=\frac{8\pi G\rho+\Lambda}{3}-\frac{\mathcal R}{6}+\frac{\|\sigma\|^2}{6},
 \qquad \nabla^j\sigma_{ij}=2\nabla_i h .
```

See [Buchert, equations 3 and 4](https://arxiv.org/pdf/gr-qc/9906015#page=4) and [the averaged equations 10](https://arxiv.org/pdf/gr-qc/9906015#page=7). Average in proper volume. The squared volume rate $H_D^2=\langle h\rangle^2$ differs from the homogeneous estimate by

```math
 \mathcal B=H_D^2-\frac{8\pi G\langle\rho\rangle+\Lambda}{3}
              +\frac{\langle\mathcal R\rangle}{6}
 =\frac{\langle\|\sigma\|^2\rangle}{6}-\mathrm{Var}(h).
```

This is the usual averaged constraint, with $\mathcal B=-Q_D/6$ in Buchert's notation. The momentum constraint rules out variable expansion with zero shear on a connected comoving dust slice. Treating the rates as independently selectable and attributing their variance alone to gravity can fail even before evolving the data.

## 2. Resolve the constraint at each wavelength

Take a smooth compact connected boundaryless three-dimensional slice of constant sectional curvature $K$, so $\mathcal R=6K$ and $\mathrm{Ric}=2Kg$. This $K$ is spatial curvature, unrelated to the symbol in the recorder. Let real scalar eigenfunctions be orthonormal in normalized volume and $-\Delta u_\lambda=\lambda u_\lambda$. Write $h-H_D=\sum_{\lambda>0}d_\lambda u_\lambda$, counting multiplicity. For $S\phi=\nabla^2\phi-g\Delta\phi/3$, commuting the divergence of the Hessian gives

```math
 \mathrm{div}\, S\phi=\tfrac23\nabla(\Delta+3K)\phi,\qquad
 \langle\|S u_\lambda\|^2\rangle=\tfrac23\lambda(\lambda-3K).
```

The second identity follows by integrating the first against $-\nabla u_\lambda$. It proves $\lambda\ge3K$ when $K>0$. Equality implies $S u_\lambda=0$. Pairing the momentum equation with $\nabla u_\lambda$ then forces $d_\lambda=0$ for that mode.

For every remaining nonconstant mode take $z_\lambda=3d_\lambda/(3K-\lambda)$. The field $\sigma_{\min}=S(\sum_\lambda z_\lambda u_\lambda)$ obeys the momentum constraint. Smooth profiles suffice, or take the limit of finite sums in the squared-norm identity. The difference $T=\sigma-\sigma_{\min}$ is trace-free and divergence-free. Integration by parts makes $T$ orthogonal to every scalar Hessian. The different scalar modes are mutually orthogonal by the same argument. Hence this solution minimizes the mean square shear at given expansion, and

```math
 \boxed{\mathcal B=
 \sum_{\lambda>0,\ \lambda\ne3K}
 \frac{3K}{\lambda-3K}\,d_\lambda^2+
 \frac{\langle\|T\|^2\rangle}{6}.}
```

The sign has an operational meaning on such a slice. At minimum shear, flat space cancels the variance contribution exactly. On a positively curved slice the scalar contribution is positive. On a hyperbolic slice it is negative, with multiplier $-3|K|/(\lambda+3|K|)$. Short wavelengths have a much smaller effect. For example $\lambda=3|K|$ gives a multiplier of $-1/2$ and $\lambda=27|K|$ gives $-1/10$, **if the spectrum contains those values**. The [check](results.txt) evaluates the formula and does not construct a particular hyperbolic spectrum. A sufficiently large $T$ can reverse the sign. The result concerns initial geometry and extrinsic curvature, without a claim that arbitrary evolution preserves constant curvature.

**An inverse test.** If $T=0$ and a single nonconstant scalar mode of eigenvalue $\lambda$ is present, put $`b_*=\mathcal B/\mathrm{Var}(h)`$. Then $`K=\lambda b_*/[3(1+b_*)]`$. A use that does not require already knowing $K$ is to obtain $`b_*`$ from the ratio of measured shear power to six times rate variance, minus one. With $T$ unknown this procedure yields only an upper bound on $K$ for the one-mode case, by monotonicity. In this special case one can find the eigenvalue using $\lambda=\langle|\nabla h|^2\rangle/\mathrm{Var}(h)$. This uses measured distances as well as rates. A negative measured $\mathcal B$ would exclude flat and positive constant-curvature slices even without knowing $T$, under the stated dust and whole-slice assumptions. These are conditional consistency checks on a reconstructed spatial slice. They do not infer the curvature of our universe from observations on a past light cone.

## 3. Test on a full evolving solution

Use the known plane-symmetric dust family with a decaying mode. See [Roukema and Ostrowski, sections 2.3 and 3.2](https://arxiv.org/pdf/1902.09064#page=6). We specialize to a periodic torus and zero cosmological constant. Let $f(x)$ be smooth with zero coordinate mean, and $t>\sup|f|$. Set
$$
 ds^2=-dt^2+t^{4/3}\left[(1+f(x)/t)^2 dx^2+dy^2+dz^2\right].
$$
The [symbolic calculation](planar.py) computes all spacetime Riemann components and the entire Einstein tensor for arbitrary such $f$, with [these results](planar.txt). Each fixed-time spatial metric is flat, as can also be seen by integrating the positive factor in $dx$. The directional expansion rates are $(H+r,H,H)$ with
$$
 H=\frac2{3t},\qquad r=-\frac{f}{t(t+f)},\qquad
 8\pi G\rho=\frac4{3t(t+f)} .
$$
Only $G_{tt}$ is nonzero in comoving coordinates. The longitudinal correction satisfies $\dot r+3Hr+r^2=0$. We have $h=H+r/3$ and $`\|\sigma\|^2=2r^2/3`$. The volume density is $t(t+f)$, so its product with $r$ is $-f$. Therefore $\langle r\rangle=0$ throughout the evolution.

All choices of this function have the same total volume, proportional to $t^2$, the same mean density, and the same domain expansion $H$. They have

```math
 \mathrm{Var}(h)=\langle r^2\rangle/9=\langle\|\sigma\|^2\rangle/6 .
```

Ignoring shear gives a false shift at every time when $f$ is nonconstant. For $f=(3/5)\cos x$ and $t=1$ the proper-volume variance is $1/36$. The true $H_D^2=4/9$. Retaining only the negative variance correction gives $5/12$, **6.25% too low**. The density alone is insufficient to assign a local rate by the homogeneous law. This example preserves the geometric interpretation of the compensation in its assigned model and rules out the wider variance-only extrapolation.

## 4. What an observer can distinguish

For $f=u\cos x$ at $t=1$, $\langle r^2\rangle=(1-u^2)^{-1/2}-1$ and $\langle1/h\rangle=3/\sqrt{4-u^2}$. Indeed the coordinate averages reduce to integrals of $f^2/(1+f)$ and $3(1+f)^2/(2+f)$ respectively. Divide the polynomials and use $\int_0^{2\pi} dx/(a+u\cos x)=2\pi/\sqrt{a^2-u^2}$ for $a>|u|$, obtained by the half-angle substitution. For $u=3/5$, the product $H_D\langle1/h\rangle=10/\sqrt{91}$. The [two-reading error](../Selection/Pooling.md) is at least $1-(91/100)^{1/4}$, about 2.33%. Equal global volume histories need not give equal results for another comparison of clocks. Local directional expansion or local density can also distinguish the models wherever $f\ne0$.

There is a stronger exact ambiguity for finite observers. Choose two smooth, opposite, equal-integral bumps for $f$ outside an open slab and keep $f=0$ inside. Compare with the homogeneous solution from an initial slice $t_0>\sup|f|$. For an observer inside the slab, let the nearest boundary be comoving coordinate distance $d$ along $x$, taking account of periodicity. If $`3(t_1^{1/3}-t_0^{1/3})<d`$, no light ray or slower trajectory can cross from a boundary to the observer during the interval. Inside, $|dx/dt|\le t^{-2/3}$ and the metric and dust data are identical. With identical prior records and local probes, observations restricted to that causal past cannot distinguish the two solutions. Outside, the shear and density can differ. This statement assumes local measurements, no earlier records of the exterior and probes with negligible backreaction. A difference outside the observed region is not evidence for a detectable remote influence.

[Formal scope](../Checks.md). The constraints and the plane-symmetric example use general relativity as a test of the proposed compression. The formulas are not a derivation of general relativity from boundedness.
