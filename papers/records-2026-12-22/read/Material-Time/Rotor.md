[All studies](../../ORDER.md) · [Original source](../../collection/Material-Time/Rotor.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much does optimizing the preparation save?

[Guide](README.md) · [Preparation cost](Cost.md) · [Integer certificate](../../collection/Material-Time/rotor.py) · [Full bounds](../../collection/Material-Time/rotor.txt)

For visibility $v=0.5$ the optimum saves about **21%** of the leading cost of squeezing one Gaussian mode. At $v=0.99$ the saving is **0.0004241%**. The intervals below are rounded outwards. Savings are rounded estimates of $100(1-K/K_{\rm sq})$.

| $v$ | Rotor coefficient $K(v)$ | Single squeezed mode $K_{\rm sq}(v)$ | Saving |
|---|---|---|---|
| 0.50 | 0.142475050913 to 0.142475050914 | 0.180336880111 to 0.180336880112 | 20.99506% |
| 0.75 | 0.430115987329 to 0.430115987330 | 0.434507437097 to 0.434507437098 | 1.01067% |
| 0.90 | 1.185805793961 to 1.185805793962 | 1.186402697628 to 1.186402697629 | 0.0503121% |
| 0.99 | 12.437342565504 to 12.437342565505 | 12.437395309177 to 12.437395309178 | 0.0004241% |

## Check the normalization

Use $[Q,P]=i$ and phase $gQ$, where $g$ is the phase scale called $t$ in [Cost §1](Cost.md). Write $\ell=-\log v$. A centred squeezed Gaussian with $`\mathrm{Var}\,Q=2\ell/g^2`$ has visibility $|\langle e^{igQ}\rangle|=v$ and $`\mathrm{Var}\,P=g^2/(8\ell)`$. Thus
$$
 K_{\rm sq}=\frac1{8\ell},\qquad
 \langle N\rangle_{\rm sq}=\frac{g^2}2 K_{\rm sq}-\frac12+\frac{\ell}{g^2}.
$$
The table compares coefficients of $g^2$ in momentum squared, equivalently of $g^2/2$ in leading oscillator occupation. These conventions use the same relative savings.

For $`0<v<1`$ one also has
$$
 \frac{v^2}{4(1-v^2)}\le K(v)<\frac1{8\ell}.
$$
Indeed write $f(\theta)=\sum_n c_n e^{in\theta}/\sqrt{2\pi}$ for the normalized real even sequence in [Cost](Cost.md). Then $`m=\int\cos\theta\, f^2=\sum_n c_nc_{n+1}\ge v`$ and $\int|f'|^2=\sum_n n^2 c_n^2$. Integrate by parts and apply Cauchy–Schwarz to get $m^2\le4(1-m^2)\int|f'|^2$.

For the strict upper bound wrap a Gaussian density of variance $2\ell$ onto the circle, $p=\sum_j p_j$ with $p_j(\theta)=\exp[-(\theta+2\pi j)^2/(4\ell)]/\sqrt{4\pi\ell}$. Take $f=\sqrt p$. Its cosine mean is $v$ and
$$
 \int|f'|^2=\frac14\int\frac{(p')^2}{p}
 <\frac14\int\sum_j\frac{(p_j')^2}{p_j}=\frac1{8\ell}.
$$
The inequality is strict because the logarithmic derivatives differ between translates. Taking absolute values of the real Fourier coefficients preserves cost and can only increase overlap. The two bounds imply $K/K_{\rm sq}\to1$ as $v\uparrow1$.

## Certify the infinite problem with finite arithmetic

The script uses $t\ge0$ for its rational cosine multiplier and $\lambda$ for a trial eigenvalue lower bound. The Fourier matrix of $-\partial_\theta^2-t\cos\theta-\lambda$ has diagonal $n^2-\lambda$ and neighbors $-t/2$. Beyond $|n|=J=64$, each exterior block is bounded below by $B=(J+1)^2-\lambda-t>0$ times the identity. Completing squares on the exterior and then eliminating both halves towards zero gives the lower pivots
$$
 d_{J+1}=B,\qquad d_j=j^2-\lambda-\frac{t^2}{4d_{j+1}}\quad(J\ge j\ge1),
 \qquad d_0=-\lambda-\frac{t^2}{2d_1}.
$$
The central pivot includes both neighbors. The recurrence is increasing in the previous positive pivot, so rounding down at each step preserves the lower bound. Strict positivity certifies $K\ge\lambda+tv$ by testing any feasible sequence in the quadratic form.

Independently set $a_0=1$, take $a_j$ by rounding $a_{j-1}t/(2d_j)$ down, reflect evenly and set the exterior to zero. Divide both the overlap and the cost by $\sum a_j^2$. The script checks the overlap exactly against $v$ and uses the resulting feasible cost as an upper bound. Bisection only proposes candidates. The checks require no accuracy assumptions about that search.

All grids have step $10^{-30}$. To enclose $\ell$, put $z=(1-v)/(1+v)$ and sum $2z^{2j+1}/(2j+1)$ for $0\le j<40$. The remaining positive tail is at most $2z^{81}/[81(1-z^2)]$. The [replay](../../collection/Material-Time/rotor.txt) gives outward decimal endpoints using only integer and rational arithmetic.
