# Can the same measurements distinguish two causes?

**R364 · Separate gravity calculation · Conditional linear response**

[Previous optical limit](../Draft-R363/Light.md) · [Diagnostic](response.py) · [Checks](response.txt) · [Guide](README.md)

## 1. A blind spot in the measurement

Suppose a spectral analysis fits four contributions to a signal. The columns are block count $n$, excess degree $d$, a curvature proxy $Kr$ and a degree gradient $Kd$. Here $r$ is a Fourier coefficient of volume and $K$ is squared wavenumber, applied mode by mode. A common coefficient on each column is assumed across the fitted range.

Can the fit distinguish the effect of excess degree from curvature? Stack weighted observations, splitting real and imaginary parts into real observations. Project the columns $d,Kr$ orthogonally off the span of $n,Kd$. Call the residual pair $D$. Minimizing over the nuisance terms simply removes their span. Thus the two coefficients are identifiable exactly when $D$ has column rank two. A unit change along its weakest right singular vector has visible size $\sigma_{\min}(D)$ after optimal adjustment of the nuisance terms. This distinguishes scale from shape. With nonzero residual norms and normalized columns, the smaller singular value becomes $\sqrt{1-|\rho_{\rm fit}|}$ where $\rho_{\rm fit}$ is their cosine. Report both norms as well.

**Counterexample for unrestricted fields.** Place 17 equally spaced sites on a circle. Use the first five positive frequencies with $K=k^2$. Increase degree by one at site 0 and decrease it by one at site 1, relative to a common mean. Set the nonzero volume coefficients in the fitted range to $r_k=d_k/k^2$ and their conjugates at the negative frequencies. Add a sufficiently large positive constant in real space. The fields give identical $d$ and $Kr$ columns. Even perfect data at all these frequencies can only recover the sum of their coefficients. The [script](response.py) uses mean volume 2 and verifies positivity. This construction allows the fields to vary freely. Whether such a relation occurs in a particular dynamical network requires checking that network.

## 2. The cost of the two changes can itself be correlated

For each mode let $z=(\theta,\beta)$ represent degree change and bend. Let $a=(p,g)$ represent their contributions to a measured balance $m$. Suppose the cost is quadratic with positive definite compliance

```math
\Sigma=\begin{pmatrix}s&h\\h&v\end{pmatrix},\qquad
C=\tfrac12 z^T\Sigma^{-1}z+\tfrac12 e^2,\qquad
a^Tz+\sqrt\delta\, e=m .
```

Here $\delta=0$ imposes exact balance. Positive $\delta$ allows a residual with penalty $1/(2\delta)$ times its square. A Lagrange multiplier gives $`z=\Sigma a\,m/(a^T\Sigma a+\delta)`$ when the denominator is positive. Strict convexity proves uniqueness. For $gm\ne0$ define

$$
x=\frac{p\sqrt{s}}{g\sqrt v},\qquad
\rho=\frac{h}{\sqrt{sv}},\qquad
y=\frac{\delta}{g^2v}.
$$

The bend contribution relative to the source is exactly

$$
F=\frac{g\beta}{m}=\frac{1+\rho x}{1+2\rho x+x^2+y},\qquad
1-F=\frac{x^2+\rho x+y}{1+2\rho x+x^2+y}.
$$

A contribution can be negative or exceed one because the other channel can compensate it. The correlation here describes *physical compliance*. The fit cosine above measures *distinguishability of columns*. Neither generally estimates the other.

* If $|\rho|\le r_0<1$, the denominator is at least $(1-r_0)(1+x^2)+y$. Hence $F\to0$ when $x^2+y\to\infty$.
* With bounded $x,y$ and this same separation from degeneracy, full response $F\to1$ is equivalent to $x^2+\rho x+y\to0$. Under strict balance this includes $x=-\rho$ as well as $x=0$. A full response by itself cannot prove that the degree coefficient vanishes.
* If the response must tend to one uniformly including the possibility $\rho=0$, then $x\to0$ and $y\to0$ are necessary and sufficient. In particular if $v$ scales as $K^2$ with $s$ of order one, one needs $p=o(|g|K)$ and $\delta=o(g^2 K^2)$. A small fixed leftover in the degree coefficient can dominate at long wavelengths. Near cancellation of $g$ makes this requirement stricter.

These statements restrict candidate models. They supply neither an action for gravity nor a reason that a physical system must minimize this cost. The next useful measurements are the residual singular values and, separately, a controlled estimate of the compliance matrix and residual penalty across scales.
