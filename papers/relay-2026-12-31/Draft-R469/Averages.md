# The lattice average and its sharp leading factor

Use the [main conventions](Main.md) and the chart

```math
 y(z)=\frac{(|z|^2-1,2z)}{1+|z|^2},\quad
 d\mu=\frac{4\,dz}{\pi^2(1+|z|^2)^3},\qquad
 m_R=\mu(|z|\le R)=\frac2\pi\left(\arctan R-\frac{R(1-R^2)}{(1+R^2)^2}\right).
```

The stereographic scale factor $2/(1+|z|^2)$ makes $\mu$ spherical probability. Write $\nu=1_{|z|\le R}\mu/m_R$, $R\ge1$, and $A_{\rho,R} f(x)=\int f(x+\rho z)d\nu(z)$.

**Lemma.** If $2\rho R\le3$ and $\rho>0$, then

```math
 \mathrm{Var}_\nu f(x+\rho z)\ \le\
 \left(\frac{2\pi}{3m_R}+2\rho^2 R^2\right)E(f).
```

This applies also to smooth real vector fields without a length constraint.

## Lattice kernel

The real kernel $G(t)=\sum_{n\ne0} e^{in\cdot t}/|n|^3$ is understood in $L^2$. On $0<|t|\le3$ we claim

```math
 G(t)=-4\pi\log |t|+C+a|t|^2+F(t),\quad
 0.468<a<1/2,\qquad |F(t)|\le |t|^4/20.
```

Use $|n|^{-3}=2\pi^{-1/2}\int_0^\infty s^{1/2}e^{-s|n|^2}ds$. Split at $\pi$. Below the split, Gaussian summation gives $(\pi/s)^{3/2}\sum_{\ell\in\mathbb Z^3}e^{-|t-2\pi\ell|^2/(4s)}$ for the full heat series. Removing its constant Fourier mode contributes only a constant here. Each image contributes $2\pi E_1(|t-2\pi\ell|^2/(4\pi))$, where $E_1(v)=\int_v^\infty e^{-w}dw/w$. The other images are smooth with normally convergent derivatives near zero by Gaussian decay. First take a positive lower integration limit, then pass in $L^2$ by the square-summable Fourier bounds and locally off the singularity.

**Sign.** Reflection and permutation symmetries give the Taylor shape after removing the central log. The central quadratic coefficient is $1/2$. For $q=|\ell|^2>0$ the other images contribute one sixth of their Laplacian at zero, $(1/3-1/(6\pi q))e^{-\pi q}$ per image after averaging over symmetry. The Fourier part above the split contributes $-q/(3\sqrt\pi)\int_\pi^\infty s^{1/2}e^{-qs}ds$ per vector. Integration by parts gives
$$
 a=\frac12-\sum_{n\ne0}\left(\frac{e^{-\pi q}}{6\pi q}+
 \frac1{6\sqrt\pi}\int_\pi^\infty s^{-1/2}e^{-qs}ds\right),
 \qquad q=|n|^2 .
$$
The second subtraction is at most the first. Hence $a\ge1/2-H/(3\pi)>0.468$ for $H=(1+2/(e^\pi-1))^3-1$, using $j^2\ge|j|$.

**Fourth order.** Differentiate the full heat integral four times in a unit direction. The image integrals of absolute derivatives off the central image are bounded uniformly on the ball by a constant times $|\ell|^{-4}$, by scaling $s$ by the squared distance in the differentiated Gaussian. Thus one can integrate each derivative over all positive times. Each equals the fourth derivative of $-4\pi\log|2\pi\ell-t|$, as seen by raising the split to infinity in that image. The central term gives the pure log away from zero. Integrating the fourth derivatives back after removing that log leaves the Taylor polynomial through order three already found above.

Along a ray expand the image logarithm using $\log|1-u e^{i\theta}|$ with $u=|t|/(2\pi|\ell|)$ and $\theta$ the angle to $\ell$. Pair opposite images to cancel odd terms. The tail per logarithm after degree two is bounded by $u^4/[4(1-u^2)]$. Therefore
$$
 |F(t)|/|t|^4\le
 \frac{\sum_{\ell\ne0}|\ell|^{-4}}{16\pi^3(1-9/(4\pi^2))}<1/20 .
$$
Indeed the numerator is $\int_0^\infty s(\Theta(s)-1)ds$ with $\Theta(s)=\sum e^{-s|n|^2}$. Below $\pi$ use $\Theta(s)=(\pi/s)^{3/2}\Theta(\pi^2/s)$. Its central term after subtraction integrates to $3\pi^2/2$. The other terms transform to integrals of $\pi^{5/2}s^{-3/2}e^{-qs}$ above $\pi$, bounded by $\pi e^{-\pi q}$. The original tail is at most $(\pi+1)e^{-\pi q}$ per term. Together this gives $3\pi^2/2+(2\pi+1)H<17$.

## The logarithmic part

For a real mean-zero test $h$ of unit $L^2(\nu)$ norm, Fourier Cauchy–Schwarz gives
$$
 \left|\int h(z)\cdot f(x+\rho z)d\nu\right|^2
 \le E(f)D(h),\qquad
 D(h)=\iint h(z)\cdot h(w)G(\rho(z-w))d\nu(z)d\nu(w).
$$
Indeed the dual norm squared is the sum of squared Fourier integrals of $h$ weighted by $|n|^{-3}$. At fixed scale the pushed-forward test has an $L^2$ density on the torus, so the pairing is legitimate. The supremum of the left side is the variance by testing with the normalized centered function.

Put $H_h=1_{|z|\le R}h/\sqrt{m_R}$ in the spherical chart. It is mean zero of norm one. The scale and the single-variable terms correcting $|z-w|$ to the chord $2|z-w|/\sqrt{(1+|z|^2)(1+|w|^2)}$ drop out of the logarithmic pairing. Thus its contribution is $(4\pi/m_R)\langle H_h,KH_h\rangle$, with $K$ the spherical probability kernel $-\log |y-y'|$.

On harmonics of order $j\ge1$ the eigenvalue is $1/[j(j+1)(j+2)]$. To see this, average the harmonic around a pole at polar angle $\theta$. The radial equation $F''+2\cot\theta F'+j(j+2)F=0$ follows by restricting a homogeneous harmonic polynomial to the sphere and averaging rotations. Multiplication by $\sin\theta$ yields the solution $F(0)\sin((j+1)\theta)/((j+1)\sin\theta)$. Integrate against $`(2/\pi)\sin^2\theta\,d\theta`$ and
$$
 -\log(2\sin(\theta/2))=\sum_{k\ge1}\frac{\cos(k\theta)}k .
$$
The identity follows by radial limits of the log series in $L^2(0,\pi)$. Product to sum gives $[1/j-1/(j+2)]/[2(j+1)]$. Harmonics span by polynomial density and homogeneous harmonic decomposition. Hence the first two eigenvalues on the mean-zero space are $1/6$ and $1/24$.

The regular part after the constant is bounded by $|t|^2$ since $1/2+9/20<1$. Its contribution is at most $\rho^2\iint |h(z)||h(w)||z-w|^2d\nu^2\le2\rho^2 R^2$. Expand the square, discard the negative squared first moment and use $\int |h|d\nu\le1$. This proves the lemma.

[Endpoint refinement](Endpoint.md) · [Finite readout](Readout.md)
