[All studies](../../ORDER.md) · [Original source](../../collection/Precursor/Roots.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Does a short correlation range imply a local source?

[Chapter guide](README.md) · [Initial covariance and shell convention](../Forest/Domain.md) · [Preparation question](../Forest/Preparation.md)

**A short correlation range alone does not guarantee a local scalar filter.** We give an exact test for independent scalar white noises with radial filters on the three-sphere. A specific covariance fails the test, yet a local tensor source produces it. The example shows why the source model matters. It is not a fit to the Early spectrum.

## 1. Convert a support question on the sphere to one on a line

Use the unit three-sphere with probability volume measure $d\mu$. All radii are angles. Take a real continuous isotropic covariance $C$ supported in $0\le\theta\le s<\pi$. For a radial kernel $f$, write

```math
 F_f(z)=\frac{2}{\pi z}\int_0^\pi f(\theta)\sin\theta\sin(z\theta)\,d\theta,
 \qquad
 h_f(t)=\frac1\pi\int_{|t|}^\pi f(\theta)\sin\theta\,d\theta
 \quad (|t|\le\pi).
```

Extend $h_f$ by zero. The removable value at zero is understood. Direct integration gives $F_f(z)=\int h_f(t)e^{izt}dt$. Thus $F_f$ is even and entire. If $f$ is supported within $R$, then $h_f$ is supported in $[-R,R]$.

At $j=n+1=1,2,\ldots$, $F_f(j)$ is the degree-$`n`$ eigenvalue of spherical integration against $f$. Indeed the normalized zonal harmonic is $\sin(j\theta)/(j\sin\theta)$ and the radial probability measure is $`(2/\pi)\sin^2\theta\,d\theta`$. The addition formula with multiplicity $j^2$ gives $A_j=j^2F_C(j)$ in the chapter's convention. See [Ziegel, §§2–3](https://arxiv.org/pdf/1201.5833). Positivity on the sphere tests these **integer** eigenvalues.

## 2. A criterion for radial scalar sources

Suppose the field is prepared as

```math
 X(x)=\sum_a\int g_a(d(x,u))\,dW_a(u)
```

with independent real Gaussian white noises of control measure $\mu$. The real radial kernels are supported within a common $R<\pi/2$ and have summable squared $L^2(\mu)$ norms. The covariance is the sum of spherical self-convolutions. Then necessarily
$$
 F_C(z)=\sum_a F_{g_a}(z)^2\qquad(z\in\mathbb C).
$$

To see why, the spectral convolution rule gives equality at all positive integers and evenness gives the negative ones. The inverse transforms $h_C$ and $`\sum_a h_{g_a}*h_{g_a}`$, with ordinary line convolution here, have support inside $[-\max(s,2R),\max(s,2R)]$. The sum converges in $L^1$ by the support bound and Cauchy–Schwarz applied to $g_a\sin\theta$. Their difference on $[-\pi,\pi]$ has all nonconstant Fourier coefficients zero. Fourier uniqueness makes it constant almost everywhere. Its support forces this constant to be zero. The cap restriction is essential for this argument.

Each $F_{g_a}$ is real on the real and imaginary axes. Therefore the following conditions are necessary,
$$
 F_C(x)\ge0,\qquad F_C(ix)\ge0 \qquad (x\in\mathbb R).
$$
In particular the excluded shells $A_1=A_2=0$ imply $`F'_C(1)=F'_C(2)=0`$.

**These two inequalities are sufficient for a realization by at most two real radial filters of radius $s/2$.** Here are the steps for nonzero $C$.

1. $F_C$ is integrable. Integrate against $e^{-\epsilon x^2}$ and pass to the limit from above in $\epsilon$ using nonnegativity and the continuous value $h_C(0)$. The integral tends to $2\pi h_C(0)$. Also $\int x^2 F_C(x)dx<\infty$ by Fatou applied to $2(1-\cos(tx))/t^2$ and the finite second derivative $h_C''(0)=-C(0)/\pi$.
2. Normalize $h_C$ by $h_C(0)$ to obtain a characteristic function with spectral density proportional to $F_C$. Nonnegativity on both axes forces a zero at the origin, if present, to have multiplicity divisible by four. Every other imaginary zero has even multiplicity. By [Ehm, Gneiting and Richards (2004), Theorem 2.1(c), conditions A and B](https://doi.org/10.1090/S0002-9947-04-03502-0), after undoing the normalization there is an even complex $L^2$ function $u$ supported in $[-s/2,s/2]$ with $F_C(x)=|\widehat u(x)|^2$ on the real line.
3. The second moment gives $u\in H^1(\mathbb R)$ by Plancherel. For each of its real and imaginary parts $v$, put $g(\theta)=-\pi v'(\theta)/\sin\theta$ almost everywhere on $(0,\pi)$. This belongs to radial $L^2(\mu)$ and $h_g=v$ by absolute continuity and the zero boundary value. The two transforms are real on the real line because the two parts are even. Their squares add to $F_C$ there, so every spherical covariance coefficient agrees.

One real radial filter suffices exactly when the off-axis zeros also all have even multiplicity, by the same necessity argument for an entire square and [Theorem 2.1(d)](https://doi.org/10.1090/S0002-9947-04-03502-0). This criterion addresses a support restriction absent from the global spherical root theorem in [Ziegel, Theorem 1.1 and discussion after Figure 1](https://arxiv.org/abs/1201.5833). No priority claim is made.

## 3. A covariance that separates scalar and tensor preparation

Let $\delta=\pi/(32\sqrt2)$ and $R=8\delta$. Take $h$ to be the eightfold line convolution of the uniform probability density on $[-\delta,\delta]$. Set $g=-\pi h'/\sin\theta$ as above, so $F_g(z)=[\sin(\delta z)/(\delta z)]^8$. This compact piecewise polynomial $h$ is even and $C^6$. In particular $g$ has square-integrable second derivatives on the sphere, also seen from $\sum_j j^6 |F_g(j)|^2<\infty$.

Write $\Delta$ for the Laplacian with eigenvalues $-(j^2-1)$ and $g\circledast g$ for the spherical self-convolution. Put
$$
 C=(-\Delta)(-\Delta-3)(g\circledast g).
$$
It vanishes beyond $2R$ by disjoint supports and locality of differentiation. The shell powers
$$
 A_j=j^2(j^2-1)(j^2-4)\left[\frac{\sin(\delta j)}{\delta j}\right]^{16}
$$
vanish at $j=1,2$ and are strictly positive for all $j\ge3$ since $\delta/\pi$ is irrational. They decay at least as fast as $j^{-10}$, so even the Laplacian variance is finite. This is a continuous positive semidefinite covariance. Its transform is
$$
 F_C(z)=(z^2-1)(z^2-4)F_g(z)^2 .
$$
Indeed the right side is the transform of $`(-\partial_t^2-1)(-\partial_t^2-4)(h*h)`$, supported within $2R<\pi$. Equality follows from the integer values and Fourier uniqueness as before. This transform is **negative for $`1<z<2`$**. No scalar radial construction in §2 with common radius below $\pi/2$ can produce this covariance.

Now write $`D f=\nabla^2 f-(\Delta f)\,\mathrm{metric}/3`$ for the trace-free Hessian. Use white noise on the bundle of symmetric trace-free two-tensors with covariance given by the integrated tensor inner product. For $g_x(u)=g(d(x,u))$, couple the noise to $`\sqrt{3/2}\,D_u g_x`$. The coupling still has radius $R$. The [integrated Bochner identity, from Theorem 2.1 of Wei](https://web.math.ucsb.edu/~wei/paper/06survey.pdf) with $`\mathrm{Ric}=2\,\mathrm{metric}`$ gives

```math
 \int \langle D f,D k\rangle\,d\mu
 =\frac23\int \Delta f\,\Delta k\,d\mu-2\int\langle\nabla f,\nabla k\rangle\,d\mu .
```

It extends from smooth functions to $H^2$ by approximation. The degree-$`n`$ multiplier on the right is $(2/3)(j^2-1)(j^2-4)$. Consequently the noise coupling has exactly covariance $C$.

More generally, for $A_1=A_2=0$ divide $F_C$ by $(z^2-1)(z^2-4)$, removing the four singularities by evenness and the zeros at $1,2$. If the quotient is nonnegative on both axes, the construction works with at most two such tensor noises. Indeed the quotient is even, entire of exponential type at most $s$, square integrable on the real line, and integrable with finite second moment by the polynomial denominator. The $L^2$ Paley–Wiener theorem gives inverse support in $[-s,s]$. Thus the same factorization and derivative construction applies. Each resulting radial filter lies in $H^2$ since the sum of the shell powers of $C$ is finite and the multiplier grows as $j^4$.

**Physical scope.** A finite cap moving average specifies how shared local initial randomness can generate a law. It does not derive a causal evolution implementing that map. The tensor example rules out extending the scalar obstruction to all local sources. Neither the existence of a suitably supported extension of a particular partial covariance nor its production in the available cosmological time follows from integer positivity alone.
