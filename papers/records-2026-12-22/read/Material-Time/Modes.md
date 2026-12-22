[All studies](../../ORDER.md) · [Original source](../../collection/Material-Time/Modes.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Which wavelengths supply the clock noise?

[Guide](README.md) · [Variance formulas](Noise.md) · [Visibility](Visibility.md) · [Calculation](../../collection/Material-Time/modes.py) · [Run log](../../collection/Material-Time/modes.txt)

For the smooth compact pulse defined below, the independent preparation has limiting coefficient $\mathcal C\simeq266.58102$. The correlated preparation in [Noise, equation (6)](Noise.md) has limiting variance $`V^{\rm corr}_0\simeq12.390745`$. In clock units the incoming standard deviations are therefore approximately

```math
 16.3273\,\frac{\sqrt\eta}{H}
 \qquad\text{and}\qquad
 3.52005\,\sqrt\eta
```

at small positive $H$, after the coefficient limits described in [Noise](Noise.md). The two calculations use the same inspection pulse. The different dependence on $H$ comes from the initial correlations.

## 1. An explicit pulse

Let $R=3/32=0.09375$ and $r_j=R/2^j$ for $j\ge1$. Write $U_r$ for the uniform probability density on $[-r,r]$ and $B_r$ for the uniform probability density in the three-dimensional ball of radius $r$. Use the infinite convolutions

```math
 k(s)=(U_{r_1}*U_{r_2}*\cdots)(s-7),\qquad
 h(y)=(B_{r_1}*B_{r_2}*\cdots)(y).
```

Equivalently take the distributions of sums of independent variables drawn from the indicated intervals or balls. The series converge absolutely because $\sum r_j=R$. This defines deterministic weights of unit integral. The time pulse is symmetric about seven, and the radial spatial weight fits inside the central ball of radius $0.1$. Periodize it with period 48. Both densities are positive at their centres because the remaining sum after the first term lies in the interior of the first support with probability one.

With the Fourier convention $e^{-i\xi\cdot y}$, define the transforms of the centred pulses by

```math
 \begin{aligned}
 K(\kappa)&=\int k(s)\cos(\kappa(s-7))\,ds
 =\prod_{j\ge1} U(\kappa r_j),\\
 F(\kappa)&=4\pi\int_0^R h(r)\,r^2\frac{\sin(\kappa r)}{\kappa r}\,dr
 =\prod_{j\ge1} B(\kappa r_j),\\
 U(t)&=\frac{\sin t}{t},\qquad
 B(t)=3\frac{\sin t-t\cos t}{t^3}.
 \end{aligned}
```

Both factors equal one at zero by continuity. Their absolute values are at most one. Keeping any fixed number of factors gives a bound on the full transform that decays by at least that many inverse powers of frequency. Hence both transforms decrease faster than any inverse power, giving smooth densities by Fourier inversion. This choice avoids numerical quadrature of narrow edges.

## 2. Sum over shells of the torus

For a squared integer radius $m$ put

```math
 g_m=\#\{n\in\mathbb Z^3:n_1^2+n_2^2+n_3^2=m\},
 \qquad \kappa_m=\frac{2\pi}{48}\sqrt m,\qquad
 \omega_m=\sqrt{1+\kappa_m^2}.
```

The weight of shell $m$ is $W_m=g_m |F(\kappa_m) K(\kappa_m)|^2/48^3$. For a nonzero pair $\pm n$, the sine projection of the radial spatial weight vanishes and the cosine projection has the factor $\sqrt{2/48^3}$. Thus counting both integer vectors gives exactly the real orthonormal normalization. The constant mode is counted once.

At $H=0$ the time averages of the position and velocity propagators are $K(\kappa)\cos(7\kappa)$ and $K(\kappa)\sin(7\kappa)/\kappa$. Substitution in [Noise, equations (4) and (6)](Noise.md) gives

```math
 \begin{aligned}
 \mathcal C
 &=\sum_m W_m\,\frac{\kappa_m^2\sin^2(7\kappa_m)}{16\omega_m},\\
 V^{\rm corr}_0
 &=\sum_m W_m\left[
  \frac{\cos^2(7\kappa_m)}{2\omega_m}
  +\frac{9\omega_m}{8}\left(\frac{\sin(7\kappa_m)}{\kappa_m}\right)^2\right].
 \end{aligned}
```

Use the limit seven in the last quotient at zero. The constant mode contributes zero to $\mathcal C$ and $55.625/48^3\simeq0.000503$ to $`V^{\rm corr}_0`$. The spherical cutoff used to evaluate these absolutely convergent sums has the same infinite limit as the cubical cutoff in the evolution. Their partial sums at equal cutoff index generally differ.

## 3. Where the signal-to-noise penalty accumulates

The table reports increments in the two coefficients and percentages of their running totals relative to the final computed sums. The first band includes the constant mode. Each subsequent band excludes the lower endpoint. Frequencies are angular spatial frequencies in the sampling units.

| Integer radius $\lvert n\rvert$ | Upper $\kappa$ | Added $\mathcal C$ | Added $`V^{\rm corr}_0`$ | Cumulative $\mathcal C$ | Cumulative $`V^{\rm corr}_0`$ |
|---|---:|---:|---:|---:|---:|
| 0–64 | 8.38 | 1.839 | 1.407 | 0.69% | 11.36% |
| 64–128 | 16.76 | 21.119 | 3.287 | 8.61% | 37.89% |
| 128–192 | 25.13 | 59.906 | 3.543 | 31.08% | 66.48% |
| 192–256 | 33.51 | 80.944 | 2.485 | 61.45% | 86.54% |
| 256–320 | 41.89 | 62.960 | 1.198 | 85.07% | 96.20% |
| 320–384 | 50.27 | 30.964 | 0.392 | 96.68% | 99.37% |
| 384–512 | 67.02 | 8.457 | 0.0767 | 99.85% | 99.99% |
| 512–1024 | 134.04 | 0.3925 | 0.00165 | 99.99998% | >99.99999% |
| 1024–3072 | 402.12 | $4.42\times10^{-5}$ | $5.02\times10^{-8}$ | 100% | 100% |

The band from $\kappa\simeq16.76$ to $41.89$ supplies about **76.45%** of $\mathcal C$. These wavelengths are roughly $0.15$ to $0.375$ in sampling units. The curvature term in the initial velocity weights shorter wavelengths more heavily. The correlated case has already accumulated half its variance by $\kappa=25.13$, where the independent coefficient is only about 31% complete.

For the visibility factor $\exp(-2\rho^2 V_H)$ with $\rho=\sqrt\eta/|D|$, the independent preparation gives half visibility at $\rho/H\simeq0.03606$ in the small-$`H`$ limit. The correlated preparation gives half visibility at $\rho\simeq0.16724$. These numbers refer only to the incoming Gaussian factor. A finite preparation cost and all the other experimental tolerances are separate questions.

## 4. Reproduction and error checks

Run [modes.py](../../collection/Material-Time/modes.py) with Python 3, NumPy and SciPy. The [log](../../collection/Material-Time/modes.txt) gives full bands and checks. Shell counts through radius $N=3072$ come from cubing the polynomial $1+2\sum_{i=1}^N z^{i^2}$ by a zero-padded fast Fourier transform. Its coefficients through degree $N^2$ are the required full shell counts. The computation rounds to the nearest integer. It checks the total count $(2N+1)^3$ in the full cube, parity and a separate integer convolution through radius 256. The largest distance from an integer in this run was below $8\times10^{-11}$.

| Radial cutoff $N$ | $\mathcal C$ at 32 factors | $`V^{\rm corr}_0`$ at 32 factors |
|---:|---:|---:|
| 512 | 266.188431263 | 12.389090438 |
| 1024 | 266.580975616 | 12.390745103 |
| 1536 | 266.581019586 | 12.390745153 |
| 2048 | 266.581019789 | 12.390745154 |
| 3072 | 266.581019789 | 12.390745154 |

At the final radius, increasing the product length from 16 to 32 changes the two sums by about $1.02\times10^{-7}$ and $2.52\times10^{-9}$. We can bound the two mathematical truncations separately.

* **Product tail.** The variance along one axis of the unit interval is $1/3$ and of the unit ball is $1/5$. The cosine inequality gives $1-U(t)B(t)\le4t^2/15$. For the squared product after retaining $J$ terms, the missing weight is at most $(32/45)t_1^2 4^{-J}$ times the retained weight, with $t_1=\kappa R/2$. This follows by summing the bounds on $1-(UB)^2$. The factor is below $1.4\times10^{-17}$ for the retained shells at $J=32$.
* **Lattice tail.** For $t\ge1.2$, $|U(t)B(t)|\le4/t^3$ by $|\sin t-t\cos t|\le\sqrt{1+t^2}$. Write $`\kappa_*=2\pi N/48`$ for the frequency at the cutoff radius. For $|n|>N$ use the first four factors to bound the squared transform by $B_N(N/|n|)^{24}$, where $`B_N=\prod_{j=1}^4 [4/(\kappa_* r_j)^3]^2`$. The respective coefficients multiplying the squared transform are bounded by $\kappa/16$ and $2/\kappa$ before the volume factor. With $d=\sqrt3/2$ and $p>3$, integration on unit cubes centred at the lattice points gives
$$
 \sum_{|n|>N}(N/|n|)^p
 \le L_p=\frac{4\pi(N-d)^3}{p-3}\left(\frac{N+d}{N-d}\right)^p .
$$
Indeed $|y|\le |n|(1+d/N)$ on such a cube and their union lies outside radius $N-d$. The two tails are therefore bounded by $`B_N\kappa_* L_{23}/(16\cdot48^3)`$ and $`2B_N L_{25}/(\kappa_*\cdot48^3)`$, respectively. At $N=3072$ these bounds evaluate to about $4.67\times10^{-9}$ and $8.40\times10^{-13}$.

The shell arithmetic, trigonometric evaluations, near-zero series and reported numerical values use binary64. The analytic tail bounds control omitted terms in the exact sums. The calculation is a numerical convergence check without a full roundoff certificate.
