# Perfect arrival and reliable arrival have different limits

**Daniel John Murray · Bounded Observer R398 · 30 December 2026 · Propagation theorem**

[Exact arrival](Copies.md) · [Synthetic examples](front.py) · [Output](front.txt) · [The earlier reach problem](../Draft-R394/Spread.md)

Here the observer accepts a small error. The distance $m$ means that fewer than $m$ powers of the generator cannot connect the launch and arrival spaces. It is supplied by the physical transition rules, with no assumed spatial metric. Let $W$ be the allowed total energy width, $T$ the first possible inspection time and $\hbar=1$. The motion is unobserved until the chosen inspection.

There is a sharp distinction even if we require just one inspection at $T$. Perfect arrival costs $WT\ge\pi m$. With any fixed allowed error strictly between zero and one, the smallest possible $WT$ divided by $m$ tends to **2** for large $m$. The second conclusion holds even if the sign must be readable at every possible first inspection in a prescribed finite time window $[T,KT]$, $1\le K<\infty$. The finite device can grow with $m,K$ and the requested precision. This is an extremum over allowed devices. It does not say that a generic Hamiltonian propagates near the bound.

## 1. Exact finite reduction to approximation

Write $\lambda=WT/2$ and rescale the generator to spectrum $x\in[-1,1]$, dropping the common energy offset. An arrival projection $F$ and unit initial vector $v$ satisfy $F H^r v=0$ for $`0\le r<m`$. For any finite list of possible times $a_j T$ and probabilities $w_j$, define $f_j(x)=e^{-ia_j\lambda x}$. The maximum weighted mean arrival probability over all such finite systems is

```math
 \boxed{\inf_{\deg p_j<m}\ \max_{-1\le x\le1}
      \sum_j w_j |f_j(x)-p_j(x)|^2 .} \tag{1}
```

The polynomials have complex coefficients. In particular the largest **worst-time** arrival probability on a finite list is the minimum of (1) over the probability weights. Scalar amplitude estimates alone need not be sharp for several times on one device.

**Proof.** For a spectral probability measure $\mu$ of $v$, the best allowed $F$ is projection off the span of $H^r v$ for $`r<m`$. The arrival probability is exactly

```math
 A_j(\mu)=\inf_{\deg p<m}\int |f_j-p|^2\,d\mu .
```

All these maxima for fixed $\mu$ use the same projection. For finite support this is the line realization of [Copies](Copies.md), with arrival at all sites from $m$ onwards. If the support has at most $m$ points the probability is zero. Mixed launches cannot improve the bound, since their weighted probabilities average those of pure states and the spectral measure can also be mixed.

All needed integrals are determined by a finite list of continuous real functions on $[-1,1]$. Take moments through order $2m-2$ and the real and imaginary parts of $x^r f_j$ for $`0\le r<m`$. Their possible vectors form a compact convex hull. Each vector is realized by a finite measure with at most $2m+2mJ$ points for $J$ times, by eliminating affine dependencies in a convex representation. Thus allowing general measures costs no extra optimum. The $A_j$ are upper semicontinuous and concave as infima of affine functions.

Maximizing the affine integral over those moment vectors and minimizing the convex quadratic over the polynomial coefficients commute by convex minimax with a compact maximizing set. Maximizing for fixed polynomials takes a point mass at the largest integrand, proving (1). For the worst time, minimize the linear average of $A_j$ over the time probabilities. The same convex minimax argument interchanges this minimum and the maximum over moments. This proves both statements. For background, see [Sion's minimax theorem](https://msp.org/pjm/1958/8-1/pjm-v8-n1-p14-p.pdf).

## 2. When the available width is too small

Suppose $\lambda=\nu m$ with $0<\nu<1$. In (1) take only the first inspection $a=1$. With $x=(z+z^{-1})/2$, Laurent expansion of $e^{-i\lambda x}$ has equal coefficients at powers $n$ and $-n$. Retaining powers $`|n|<m`$ gives a polynomial of degree below $m$ in $x$. On $|z|=e^u$ the magnitude is at most $e^{\lambda\sinh u}$. Cauchy's coefficient estimate and the geometric sum on the unit circle give
$$
 \sqrt{\Pr(\text{arrival at }T)}
 \ \le\ \frac{2\exp[-m(u-\nu\sinh u)]}{1-e^{-u}}\qquad(u>0).
$$
Choose $u=\mathrm{arcosh}(1/\nu)$ so the exponent is strictly negative. Thus the earliest arrival probability is exponentially small, uniformly over dimensions and layouts. Any plan requiring that time as a possible first inspection must respect the bound.

## 3. When the available width is sufficient

Now take $\nu>1$. Put $x=\cos\theta$ with $0\le\theta\le\pi$. Pick a smooth nonnegative density $h$ of total mass one supported on a closed subinterval strictly inside $\sin\theta>1/\nu$. With $0<\epsilon<1$ form

```math
 d\mu=(1-\epsilon)h(\theta)\,d\theta+\epsilon\,d\theta/\pi .
```

The broad component is important. A polynomial controlled only on a narrow subinterval might have very large coefficients elsewhere.

Take the basis $b_0=1,b_n=\sqrt2\cos(n\theta)$ for $`1\le n<m`$, orthonormal for the uniform measure. For a polynomial $p$ of unit norm in $L^2(\mu)$, the Euclidean norm of its coefficients is at most $1/\sqrt\epsilon$. At time $aT$, $1\le a\le K$, the magnitude of its inner product with $f=e^{-ia\nu m\cos\theta}$ from the broad component is at most $\sqrt\epsilon$ by Cauchy–Schwarz. For the narrow component, each basis integral is $O(m^{-1})$ uniformly in $n$ and $a$. Indeed expand the cosine and write the phase as $m[-a\nu\cos\theta\pm(n/m)\theta]$. The derivative inside brackets is bounded away from zero on the support and the second derivative is bounded for the stated window. One integration by parts suffices since $h$ vanishes at the ends. The coefficient bound now gives

```math
 \|\mathrm{Proj}_{\deg<m} f\|_{L^2(\mu)}
 \le \sqrt\epsilon+\frac{C(h,K,\nu)}{\sqrt{m\epsilon}} .
```

The left side squared is the probability of **missing** the arrival region. First choose $\epsilon$ small and then $m$ large.

For a finite realization choose a sufficiently fine time mesh and preserve its moments exactly by section 1. At fixed $\lambda$ the squared residual varies by at most $2\lambda|a-a'|$ since the norm of the phase difference is at most $\lambda|a-a'|$ and orthogonal projection is contractive. Hence a single finite chain approximates the guarantee throughout the window. This completes the proof of the limiting threshold by taking $\nu$ arbitrarily close to one from each side. No equality statement at $\nu=1$ is needed.

## 4. A finite example with a uniform guarantee

Here is an explicit calculation for a large but finite chain. Use $m=512$, $\lambda=6m/5=614.4$, $K=4$, $n=4096$, $p=73$, $\epsilon=10^{-6}$. Put
$$
 \theta_j=(j+1/2)\pi/n,\quad x_j=\cos\theta_j,\quad
 B=4^p/\binom{2p}p,\quad
 w_j=\frac{\epsilon+(1-\epsilon)B\sin^{2p}\theta_j}{n}.
$$
Take the multiplication-by-$`x`$ matrix in the orthogonal polynomial basis of these nodes and weights, multiply it by $\lambda/T$, and launch at site zero. This is the line construction of [Copies](Copies.md). A successful first inspection finds the mark at site 512 or farther. The actual energy width is slightly below the budget $2\lambda/T$ since the two endpoints are excluded.

**Claim.** At every first inspection between $T$ and $4T$ the probability of missing the mark is below $10^{-5}$. The quoted error is for the specified exact mathematical device. Calibration, fabrication and detector errors are outside the estimate.

To verify it, first take the continuous measure with density $B\sin^{2p}\theta$ relative to $d\theta/\pi$. Its mass is one by the constant Fourier coefficient. For $`0\le l<m`$ define the integrals of $\cos(l\theta)e^{-iz\cos\theta}$ for $\lambda\le z\le4\lambda$. Shift the contour of integration from $[0,\pi]$ to $[0,\pi]+iu$ and include both short vertical pieces, taking $u=\log(5/4)$, $s=\sinh u=9/40$, $c=\cosh u=41/40$. On the horizontal piece write $y=\sin\theta$ for the real coordinate. After bounding the cosine factor by $e^{(m-1)u}$, the remaining magnitude apart from $B$ is at most
$$
 (y^2+s^2)^p e^{-\lambda s y}.
$$
Its maximum on $[0,1]$ is at an endpoint. The logarithmic derivative $2py/(y^2+s^2)-\lambda s$ increases up to $s$ and decreases afterwards, remaining nonnegative at one since $2p\ge\lambda s c^2$. On the vertical pieces the phase has modulus one and the sine factor has modulus at most $s$. Thus each integral has absolute value bounded by
$$
 J=B(5/4)^{m-1}\left[c^{2p}e^{-\lambda s}+2s^{2p}\right],
$$
using $1+2u/\pi<2$.

The midpoint cosine grid integrates all polynomials of $x$ through degree $2n-1$ exactly against $d\theta/\pi$, by summing the elementary cosine modes. In particular the weights sum to one and the uniform grid has the same basis orthogonality for degrees below $m$. Approximate the phase by its Taylor polynomial of degree $r-1$, $r=2n-m-2p+1$. Multiplication by $(1-x^2)^p$ and the degree-$`l`$ cosine retains degree at most $2n-1$. The phase remainder on the real interval is at most $(4\lambda)^r/r!<(9/10)^r$ by $r!\ge(r/e)^r$ and $e<11/4$. The positive continuous and discrete narrow measures both have mass one. Hence the discrete integrals are at most $J+2(9/10)^r$ in magnitude.

The coefficient argument of section 3 now gives a uniform miss bound
$$
 \left(\sqrt\epsilon+
  \sqrt{2m/\epsilon}\left[J+2(9/10)^r\right]\right)^2 .
$$
[Exact rational arithmetic](front.py) bounds the exponential above by $(1+\lambda s/k+(\lambda s/k)^2/2)^{-k}$ with $k=4096$. The resulting upper bound is less than $0.00000243$. [The numerical check](front.txt) also evaluates the actual squared projection at 31 times via cosine moments. Those samples alone would not establish the interval claim.

At $WT=1228.8$ the construction is well below the exact first-arrival requirement $\pi\cdot512\approx1608.5$. In contrast, for $WT=2(0.9)512$ the upper bound of section 2 on **success** at the first inspection is below $4\cdot10^{-13}$. These claims concern different widths and the same definition of distance.

## 5. What travels?

In this model the target is an arrival region, not one specified final vertex. Nested binary readings can track how many thresholds the excitation has crossed. A qubit can travel with the excitation by using the same chain generator on both internal states, reading the internal state only in the arrival region. With a vacuum elsewhere, a one-excitation description permits local extraction there. A detector that merely checks arrival has no automatic ability to recover the state at a single location.

The comparison is with the **global spectral width in the stated sector**, which may grow with the number of components in a physical system. A site in this chain is a basis configuration. Defining metres, establishing which links exist in nature and deriving a common causal geometry for matter would be further work. This result gives a finite operational speed bound with a specified resource and error tolerance. It does not identify the speed of light.

Related settings include [Yung on perfect end-to-end transfer](https://arxiv.org/abs/quant-ph/0603179) and [Montanaro and Shao on polynomial approximation and tridiagonal matrix elements](https://arxiv.org/abs/2311.06999). Their observables and constraints differ from the several-time arrival probability here. The proof above is written mathematics awaiting independent review.
