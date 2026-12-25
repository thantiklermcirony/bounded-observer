# Checking an exponentially small circumference signature

**R180 · Finite enclosures and the first correction**  
[Guide](README.md) · [Layer reconstruction](Layer.md) · [Integer interval arithmetic](length.py) · [Recorded run](length.txt)

At depth three the predicted change at the point has scale $s^{-8}e^{-Ts}$. In one check below the exponential alone is $e^{-5120}$. Computing two ordinary floating-point impedances and subtracting them would lose the entire effect. We propagate a **positive difference** and take out the predicted scale before summation.

## 1. What is measured in the calculation?

Use the finite chains of [Layer §§1–2](Layer.md). Write $T_i=L_i/c_i$. Change just $L_j$ to a longer $`L'_j`$, with $`T=T_j<T'=T'_j`$. Primes denote the longer chain. Put $r=j-1$ and define

```math
 A_j=\frac{\kappa_j^2}{c_j}
       \prod_{i<j}\frac{\kappa_i^2}{c_i\sqrt{2\pi T}},\qquad
 R(s)=\frac{(f'_0(s)-f_0(s))s^{1+7r/2}e^{Ts}}{A_j}.
```

The predicted limit is one. Choose unit kinetic densities, $m_0=1$, and use the first $D$ entries of
$$
 (T_i)=(3/4,1,5/4),\quad(c_i)=(3/4,2/3,4/5),\quad
 (\kappa_i)=(2/3,3/4,5/6),\quad(m_i)=(3/4,5/4,4/3).
$$
Set $T'=3T/2$. The [replay](length.txt) encloses the full infinite-harmonic expression at 25 settings. At $s=4096$ it gives the following outward intervals.

| Depth $D$ | Changed coordinate $j$ | Enclosure of $R$ |
|---:|---:|---:|
| 1 | 1 | $[0.9997315187,0.9997315188]$ |
| 2 | 2 | $[0.9987997604,0.9987997605]$ |
| 3 | 3 | $[0.9978138990,0.9978138991]$ |
| 3 | 1 | $[0.9996628526,0.9997315188]$ |
| 3 | 2 | $[0.9986981500,0.9987997605]$ |

The last two tests retain further layers beyond the altered coordinate. Their wider intervals reflect a bound on an entire spectral distribution. These are model calculations. They do not supply an instrument capable of resolving the unscaled difference.

## 2. A positive formula and finite bounds

For outer Fourier indices $n\in\mathbb Z^r$ put $h_i=2\pi/T_i$, $t_0=s$ and

```math
 t_i^2=s^2+\sum_{\ell\le i} h_\ell^2 n_\ell^2,\qquad
 w=\sqrt{t_r^2+\lambda},\qquad
 B_i=1+\kappa_i S_i(t_{i-1}),\qquad B'_i=1+\kappa_i S'_i(t_{i-1}).
```

Use the probability measure $\sigma_j$ of [Layer (3)](Layer.md), the same in both chains. Define
$$
 I_s(\lambda)=\frac{s}{w}e^{-T(w-s)}
   \frac{1-e^{-(T'-T)w}}{(1-e^{-Tw})(1-e^{-T'w})}.
$$
At the changed layer the difference of the two cotangents gives this kernel after scaling. Propagate it through each earlier layer by differencing reciprocals exactly. The result is

```math
 R(s)=
 \prod_{i<j}\frac{\sqrt{2\pi T}}{T_i\sqrt{s}}\,
 \sum_{n\in\mathbb Z^r}
 \frac{\displaystyle\prod_{i<j}\frac{s^4}{f_i(t_i)f'_i(t_i)}}
      {\displaystyle\prod_{i\le j}B_i B'_i}
 \int I_s(\lambda)\,d\sigma_j(\lambda).                             \tag{1}
```

For $r=0$ there is just one empty index. Every factor is positive. In particular the sign of the short-minus-long impedance is negative. The code evaluates $w-s$ as $(t_r^2-s^2+\lambda)/(w+s)$ using the sum of squared frequencies directly.

**Unresolved harmonics.** Put $\kappa_{D+1}=0$. For each $S_i(t)$ clamp the full sum between
$$
 \frac{\coth(T_i\sqrt{t^2+\mu}/2)}{2c_i\sqrt{t^2+\mu}}
 \quad\text{at}\quad
 \mu=m_i^2+\kappa_{i+1}\ \text{and}\ \mu=m_i^2
$$
in that order, with primed times for the other chain. This uses $t^2+m_i^2\le f_i(t)\le t^2+m_i^2+\kappa_{i+1}$. The code combines adjacent factors as $f_{i-1}(t) B_i=(t^2+m_{i-1}^2)B_i+\kappa_i$ at $t=t_{i-1}$. It never needs a difference of two full sums.

The measure $\sigma_j$ has support above $\min_{d\ge j}m_d^2$ and mean $\bar\lambda=m_j^2+\kappa_{j+1}$. These follow from positivity of the spatial and spring energies and the stiffness form on the unit point vector of the remaining chain. No second moment is used. The kernel $I_s$ is decreasing and convex in $\lambda$. Indeed, after division by $s e^{Ts}$ it equals

```math
 \sum_{a=1}^\infty\int_{aT}^{aT'} e^{-v\sqrt{t_r^2+\lambda}}\,dv ,
```

a sum of decreasing convex functions. Jensen's inequality gives a lower bound by evaluating at the mean. The support floor gives the upper bound. For $D=j$ they agree.

**Outer lattice tail.** For $r=1,2$ set $`h_*=\min_{i<j}h_i`$ and $`\phi(m)=T(\sqrt{s^2+h_*^2 m^2}-s)`$. At maximum index magnitude $m$ there are $2$ or $8m$ lattice points, respectively. The rational factors outside the kernel in each summand are at most one. For a retained box of radius $N$ use convexity of $\phi$ and put $q=e^{-\phi'(N)}$. The tail of the sum in (1) is at most

```math
 \frac{e^{-\phi(N)}}{(1-e^{-Ts})(1-e^{-T's})}
 \begin{cases}
 2q/(1-q),&r=1,\\
 8q[N/(1-q)+1/(1-q)^2],&r=2.
 \end{cases}
```

The script chooses $\phi(N)\ge36$ and checks that after the prefactor the omitted part is below $10^{-12}$ in each case. This bound concerns the outer tail only. The displayed intervals also include the spectral bounds and rounding.

All scalar endpoints use integers in units of $10^{-42}$, rounded outwards. Integer square roots enclose radicals. Alternating arctangent series enclose $\pi$. For $z<100$ use $(1-z/l)^l\le e^{-z}\le(1+z/l)^{-l}$ with $l=2^{64}$ and repeated squaring. Above 100 use $0\le e^{-z}\le2^{-100}$. No binary floating-point values enter those comparisons.

## 3. An independent next-order check

Equation (1) also gives a coefficient beyond the leading signature. With the assumptions of Layer,
$$
 R(s)=1-\frac{C_j}{s}+o(s^{-1}),\qquad
 C_j=\frac{T\bar\lambda}{2}+
        \sum_{i=1}^j\frac{\kappa_i}{c_i}
        +\frac{r(7r+10)}{8T}.                                     \tag{2}
$$

To verify it, scale $x_i=h_i n_i/\sqrt{s}$, $X_i=\sum_{\ell\le i}x_\ell^2$, $X=X_r$. The prefactor turns the sum into a Riemann sum with density normalization $(T/(2\pi))^{r/2}$. At fixed $x,\lambda$ the leading integrand is $e^{-TX/2}$. The coefficient of $1/s$ multiplying it is

```math
 -\frac{X}{2}-\frac{T\lambda}{2}+\frac{TX^2}{8}
   -2\sum_{i<j}X_i-\sum_{i\le j}\frac{\kappa_i}{c_i}.
```

The first three terms come from $s/w$ and the exponential. The next term comes from the stiffness denominators, and the last from $S_i(t_{i-1})\sim 1/(2c_i s)$ and its primed counterpart. Gaussian averaging uses $\mathbb E X_i=i/T$, $\mathbb E X^2=r(r+2)/T^2$. This gives (2).

For control of the expansion, $w-s\ge\sqrt{1+X}-1$ for $s\ge1$ and

```math
 s\,|w-s-X/2|\le\lambda/2+X^2/8.
```

The latter follows by first setting $\lambda=0$ and rationalizing, then bounding its incremental effect by $\lambda/(2s)$. Also $s(1-s/w)\le(X+\lambda)/2$ and $s(1-s^2/f_i(t_i))\le X_i+m_i^2+\kappa_{i+1}$. The cotangent geometric factors differ from one by uniformly exponentially small terms. These estimates dominate the difference from the leading Gaussian multiplied by $s$ by a constant times $(1+\lambda+X^2)e^{-T(\sqrt{1+X}-1)}$. The bound remains integrable on replacing grid points by their surrounding cells, whose half-widths are bounded. The pointwise expansions hold along grid points tending to each fixed $x$. Dominated convergence therefore applies to the scaled difference.

The leading Gaussian lattice sum itself has error $o(1/s)$. In one dimension with mesh $a$ its midpoint correction is $a^3\sum_n F''(na)/24+O(a^4)$ for Gaussian $F$, by Taylor expansion in each cell and summability of the fourth derivative bounds. Since $a\sum_n F''(na)\to\int F''=0$, this is $o(a^2)$. Multiply the one-dimensional estimates and use $a=h_i/\sqrt{s}$. For $r=0$ no grid approximation occurs.

For $D=j=3$, (2) predicts $C_3=269/30$. At $s=4096$ the code encloses $s(1-R)$ between $8.95426950$ and $8.95426956$. The first correction explains why a comparison to the leading term alone still misses by about two parts in a thousand even at this setting.
