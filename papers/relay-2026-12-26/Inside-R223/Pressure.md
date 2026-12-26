# A pressure ratio with two possible answers

**R223 · A finite test on one population at one drift**

[Guide](README.md) · [Two possibilities](Product.md) · [Thermodynamic derivation](Clocks.md) · [Code](pressure.py) · [Log](pressure.txt)

Use the weaker three-dimensional comparison assumptions of Product. A transitive observer family, elastic coverage, a count change and positively spanning small swaps have already restricted the possible energy surface. We do **not** assume the angular test, or that the velocity front is round. What could an instrument reading a gas of those carriers actually distinguish?

For **one** species with fixed activity in the ideal dilute equilibrium of [Clocks](Clocks.md), at a fixed admissible drift $v$, take three weighted integrals of its pressure $P(t)$ as a function of inverse temperature $t$. Define

```math
 I_k=k\int_0^\infty t^{k+3} P(t)\,dt,\qquad
 R=\frac{I_2 I_{18}}{I_{10}^2}.
```

The exact possibilities are

| Surface | $R$ | Second cold coefficient of Clocks |
| --- | ---: | ---: |
| Massive square root | $1764/5=352.8$ | $15/8$ |
| Positive product | $(21/5)^4=311.1696$ | $7/8$ |

Both the overall pressure gain and a constant multiplier of temperature cancel. At the end we give a **39-temperature** version with bounded errors. The conditions include a rough bracket for the unknown activation energy. The integrals sample a wide range of temperatures. Pressure offsets, varying activities, several species, nonclassical statistics, changes in the dispersion or inaccurate temperature ratios require a new analysis. The interaction that permits a number-changing reaction can itself affect the gas. This is a limiting ideal-gas prediction with independent assumptions on the ensemble.

## 1 · From a gas to a volume

For $Y=(p,e)$ use the calibrated linear reading $l(Y)=e-v\cdot p$ positive in every nonzero direction of the closed recession cone. Take $f=\min_{Y\in K} l(Y)>0$, where $K$ is the epigraph. Integrating first in $e$ gives exactly

```math
 P(t)=g\int_K e^{-t l(Y)}\,d^4Y
```

with the pressure convention of Clocks. Let $C$ be the open cone filled by rays through the shell. Linear changes to canonical cone coordinates affect only the constant volume multiplier. Scaling by $t$ gives

```math
 t^4P(t)=C_0\,\Pr\{Z\ge tf\}.
```

Here $C_0=g\int_C e^{-l(Y)}d^4Y$ and $Z$ is the radial scale times $f$ in the probability distribution on $C$ with density proportional to $e^{-l(Y)}$. The radial scale of $Y$ is the positive number $s$ for which $Y/s$ belongs to the shell. The region $K$ consists exactly of the points of scale at least one. In both models $Z\le l(Y)$. By integration of the nonnegative tail, $I_k=C_0 f^{-k}\mathbb E Z^k$.

**Massive case.** In Lorentz coordinates take $l(Y)=\lambda Y^0$ by a change of rest frame. If the shell has radius $m$, then $f=\lambda m$. In units scaled by $\lambda$ the time coordinate $x$ has density $x^3 e^{-x}/6$ on the positive axis, and the spatial part conditional on it is uniform in the ball of radius $x$. Thus $Z=x\sqrt{1-u^2}$ with $u$ independent of $x$ and density $3u^2$ on $[0,1]$. Integrate to get

$$
 \mathbb E Z^k=2^k\Gamma(2+k/2)\Gamma(1+k/2).
$$

**Product case.** Put the product level at one, so $l(Y)=\sum_i c_iY_i$ with $c_i>0$. By arithmetic and geometric means $f=4(\prod_i c_i)^{1/4}$. Under the cone density the $x_i=c_iY_i$ are independent exponentials with mean one. Then $Z=4(\prod_i x_i)^{1/4}$ and

$$
 \mathbb E Z^k=4^k\Gamma(1+k/4)^4.
$$

Substitution gives the table. The different probability representations concern the integrals. Neither requires observations of individual momenta or access to four separate thermal reservoirs.

## 2 · A finite schedule and its error

Assume the scale has been bracketed so that $1/32\le t_0 f\le1/16$. Take $t_j=t_0 e^{j/5}$, $j=0,\ldots,38$. With $h=1/5$ replace $I_k$ by

$$
 \widehat I_k=k h\sum_{j=0}^{38} t_j^{k+4}P(t_j).
$$

The relative deterministic quadrature error is below $0.0006$ for each of the three moments in both models. The bound concerns ideal readings. Here is a derivation that includes the missing tails.

For the full infinite log grid, integrate the positive mixture of exponential kernels in section 1. At fixed $l(Y)=y>0$, the log integrand is $\exp(su-ye^u)$ with $u=\log t$, $s=k+4$. Its Fourier transform is $y^{-s+i\omega}\Gamma(s-i\omega)$. Shifting the contour in $u$ by angle $\theta$ with the decaying sign gives a modulus relative to zero frequency at most $(\cos\theta)^{-s}e^{-\theta|\omega|}$. The shifted integrals converge for $0<\theta<\pi/2$. Summing nonzero harmonics of the periodization of this smooth rapidly decaying kernel bounds the relative grid error by
$2(\cos\theta)^{-s}/(\exp(2\pi\theta/h)-1)$. The bound is uniform in $y$ and the starting log offset. Use $\theta=0.8$.

In units $\beta=tf$, the omitted low grid sum without the factor $k$ is at most $h(1/16)^k/(\exp(kh)-1)$ since the tail probability is at most one. For large $\beta$, $Z\le l(Y)$ and in either case the latter variable has the shape-four gamma density given above. Thus the omitted high grid sum is at most

```math
 \sum_{j=0}^3\frac{1}{j!}\int_{60}^\infty
     x^{k+j-1}e^{-x}\,dx .
```

Indeed $\beta_{38}>60$ and each upper envelope $x^{k+j}e^{-x}$ decreases on that tail, so the integral in log coordinates dominates the right endpoint sum. Multiply both omitted bounds by $k/\mathbb E Z^k$ and add the grid error. [pressure.py](pressure.py) evaluates these elementary bounds and checks the schedule at three starting scales by separate numerical integrations.

If every pressure has at most 1 percent relative error after removal of a common gain, positivity of the weights gives total relative moment errors below $0.011$. For each exact $R$, multiply and divide by $((1+0.011)/(1-0.011))^2$ for an enclosure. Rounding outwards gives **337.61 to 368.68** and **297.77 to 325.17** respectively. These intervals are disjoint. A value in the gap rejects at least one assumption of the full comparison, calibration or gas model. This is a deterministic budget. Simultaneous statistical intervals for all readings would have to be established independently.

The endpoints differ by a factor near 2,000 in temperature, and the cold pressures can be extremely small. This calculation makes no claim that one real gas, apparatus or detector achieves the assumptions over that range. [Web](Web.md) gives a different, purely kinematic discriminator.
