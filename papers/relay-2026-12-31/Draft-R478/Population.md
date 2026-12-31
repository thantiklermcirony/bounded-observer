# Reading many signs at a common unknown time

**R478 · [Main paper](Main.md) · [Two launch choices](Moments.md) · [A worst-case alternative](Read.md)**

Use $m$ independently prepared copies conditioned on the same static source and the same tick. Keep the tick uniform in an increasingly long consecutive window. Read one score $X=\pm1$ per device, as in [the two signals](Moments.md). Write $\bar X$ for the sample mean. The negative source gives independent fair signs even at a fixed tick. For the positive source the conditional mean is a nonzero trigonometric polynomial $f$ of a uniform vector of phases in the long-window limit.

## Convergence without delay groups

Answer positive for $|\bar X|>m^{-1/4}$. The negative-source error is at most $1/\sqrt m$ by the variance bound. At times where $|f|>2m^{-1/4}$ the conditional positive-source error has the same bound. The remaining times have limiting fraction tending to zero as $m$ grows.

To justify this last step, a nonzero trigonometric polynomial has a set of zeros of measure zero on the torus. Treat it as a Laurent polynomial in the last variable. Except where all the coefficient polynomials vanish it has finitely many roots in that variable. Induction on the number of variables and integration finish the proof. The same argument applies to level sets of our nonconstant functions. At fixed $m$ the conditional error is a polynomial in the probability of one sign, and the [uniform phase result](../Draft-R477/Angles.md) applies. First let the window length tend to infinity, then let $m$ grow. Both conditional error rates tend to zero in this order.

This conclusion fails for an adversarial common tick. At zero the two inputs give identical distributions. It also fails for one independent long-window time per device at fixed $m$. In that case the limiting channel factors into identical one-device channels for the two hypotheses.

## An explicit bound

For the [correlated launch](Moments.md) condition on the phase $\phi_0$ of the $-\sqrt6$ mode. The four remaining terms are independent shifted cosines of uniform angles, with radii
$$
 R_j=|c_j|\sqrt{\cos^2\phi_0+\rho_j^2\sin^2\phi_0}.
$$
The [interval checks](band.py) give $\rho_j>0.8$, with two $|c_j|>0.186$ and two $|c_j|>0.034$. The density of a cosine with radius $R$ is $1/(\pi\sqrt{R^2-x^2})$ on $(-R,R)$. Its $L^{4/3}$ norm is $R^{-1/4}J^{3/4}/\pi$ with
$$
 J=2\int_0^1(1-x^2)^{-2/3}dx
  =6\int_0^1(2-t^3)^{-2/3}dt<9/2.
$$
For the inequality, bound the convex function $(2-y)^{-2/3}$ by its chord on $[0,1]$ and set $y=t^3$. Pair the four densities. Young's convolution inequality bounds the $L^2$ norm of each pair by the product of its two $L^{4/3}$ norms. Cauchy–Schwarz then bounds the final density by
$$
 \frac{J^3}{\pi^4(\prod R_j)^{1/4}}
 <\frac{(9/2)^3}{3^4\cdot0.8\sqrt{0.186\cdot0.034}}<18 .
$$
Averaging over $\phi_0$ preserves that bound.

Given $F$, the probability of a positive sign is $(1+F)/2$. Its mixing density is at most 36. Each binomial mass function integrated over a uniform success probability gives $1/(m+1)$ by the beta integral. Thus each positive-sign count under the positive source has limiting probability at most $36/(m+1)$. For the threshold $\tau$ the two error bounds are
$$
 P_+(\text{error})\le \frac{36(\lfloor m\tau\rfloor+1)}{m+1},\qquad
 P_-(\text{error})\le 2\exp(-m\tau^2/2).
$$
There are at most $\lfloor m\tau\rfloor+1$ accepted counts for the negative decision. The exponential bound follows from $\cosh u\le e^{u^2/2}$ and Markov's inequality on both tails. This is a conservative rate for a synchronized group with no offsets. Its sample cost can be very large. The [finite construction](Read.md) uses additional information about relative ages to avoid dependence on exceptionally uninformative ticks.
