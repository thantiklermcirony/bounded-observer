# Equal charge still leaves a lasting difference

Take the exact **one-field, charge-balanced** preparation in [Load, section 4](../Load/README.md). Use the specified polynomial bumps, without the optional smoothing. The initial metric, extrinsic curvature, stress tensor and scalar shift charge agree. A gradient and a velocity can nevertheless interfere differently when the packets meet. Here that difference survives arbitrarily many trips around the torus.

**Result.** At every position the metric coefficient $A(t,x)$ has an asymptotic slope $S_\sigma$. Its two values differ by more than $0.00018513$. For this declared pair of preparations, compare a reading to **0.34592**. Above means plus, below means minus.

| Reading | Guaranteed range | Extra absolute error allowed in the reading |
|---|---|---:|
| $A/t$ at any point | $t\ge35000$ | $0.000006$ |
| $D/t$ at any point, with the common drift removed | $t\ge2048$ | $0.000006$ |
| $\int_T^{T+1}D(t,x)dt/(T+1/2)$ along any fixed-$`x`$ station | $T\ge7$ | $0.00003$ |

A practical difference between these bounds is the scale of the geometric rate being read. At $t=2048$ it is below $10^{-306}/2048$. A finite local read over $[8,9]$ works with the rate above $0.009$, one sample in each of 4096 equal bins and relative error $0.0001$. These are sufficient limits. They do not claim that such probes have been built or that the times are optimal.

## 1. Exact mean evolution

The metric and field equations used here are

$$
ds^2=e^{2A}(-dt^2+dx^2)+t(dy^2+dz^2),\quad
w_{tt}+w_t/t-w_{xx}=0,\quad
A_t=\tfrac t2(w_t^2+w_x^2)-\tfrac1{4t},\quad A_x=t w_t w_x .
$$

The unit-period spatial integrals are in $x$. Initially $t=1$, $w=A=0$, $w_t=H_\sigma$, where the single bump $`h(x)=(1-25x^2)_+^4`$ on $[-1/2,1/2]$ is extended periodically. With $h_c$ its fourfold compression at $3/4$ (one copy), use

$$
H_\sigma=h+\sigma[h(x-1/2)-4h_c],\quad
\mu=\int H_\sigma=\frac{256}{1575},\qquad
Q=\int H_\sigma^2=\frac{393216}{546975}.
$$

This is a joint change at two sites. Write $e=Q-\mu^2$, $\beta=\mu^2/2-1/4$ and define the calibrated quantity

$$
D=A+e/2-\beta\ln t.
$$

Let $`u=\sqrt t\,(w-\mu\ln t)`$, which has zero spatial mean and solves $u_{tt}-u_{xx}=-u/(4t^2)$. Set

$$
U(t)=\int u^2,\quad E(t)=\int(u_t^2+u_x^2)+U/(4t^2),\qquad
E(1)=e,\quad E'=-U/(2t^3).
$$

A useful exact cancellation is

$$
\boxed{\quad \bar D(t)=\frac t2 E(t)-\frac{U(t)}{4t}.\quad}
$$

Indeed $t\int(w_t^2+w_x^2)=\mu^2/t+E-U'/(2t)$. Differentiating the boxed expression gives $E/2-U'/(4t)$, the required derivative, and the initial values agree. The bar denotes coordinate mean. It enters the proof only.

## 2. The sign changes the energy remaining in the waves

For positive integer $n$, use $k_n=2\pi n$ and let $h_\nu$ denote the Fourier integral of **one** centered bump at any real frequency $\nu$. Then

$$
H_n=h_n+\sigma[(-1)^n h_n-i^n h_{n/4}],\qquad p_n=2|H_n|^2,\qquad \sum_{n\ge1}p_n=e .
$$

The factor $i^n$ is the translation through $3/4$ with Fourier kernel $\exp(-2\pi inx)$. For $k=k_n$, the original $w$ mode with unit initial velocity and zero displacement has response

$$
v_k(t)=\frac{\pi}{2}[J_0(k)Y_0(kt)-Y_0(k)J_0(kt)] .
$$

The normalization follows from the [NIST Bessel Wronskian, 10.5.2](https://dlmf.nist.gov/10.5#E2). The [derivative identities, 10.6.3](https://dlmf.nist.gov/10.6#E3) and [large-argument formulas for J](https://dlmf.nist.gov/10.17#E3) and [Y](https://dlmf.nist.gov/10.17#E4) give a sinusoid for $`\sqrt t\,v_k`$ of leading amplitude $\sqrt{\pi/(2k)}\sqrt{J_0(k)^2+Y_0(k)^2}$ and its quadrature derivative with amplitude multiplied by $k$. For fixed $k$ both remainders vanish. Thus

$$
S_\sigma=\frac{E(\infty)}2=\frac12\sum_{n\ge1}p_n F(k_n),
\qquad F(k)=\frac{\pi k}{2}\left[J_0(k)^2+Y_0(k)^2\right].
$$

Each modal energy starts at $p_n$ and decreases under the same energy identity. Its contribution to $U$ is at most $p_n/k_n^2$. This both justifies passage to the limit by summable domination and gives $0\le1-F(k)\le1/(4k^2)$ by integrating the energy loss. In particular one can sum the **loss** and subtract from the known $e$.

[The ball arithmetic check](check.py) uses 128 positive modes. It evaluates $h_\nu$ by expanding $(1-r^2)^4$ under $`(2/5)\int_0^1\cos(2\pi\nu r/5)\,dr`$ with the polynomial inside the integral. Two integrations by parts reduce each even moment to its predecessor. After the last mode, the missing mass $P=e-\sum_{n\le128}p_n$ is below $2.8\times10^{-11}$. The missing loss is bounded by $P/(4k_{129}^2)$. The same calculation encloses a useful inverse-frequency moment for both signs,

$$
\sum p_n/k_n^2 < B^2,\qquad B=0.08228 .
$$

It gives the following strict inequalities. The threshold has more than $0.000092$ clearance on each side.

```math
0.3460130770655<S_+<0.3460130770656,\qquad
0.3458279374656<S_-<0.3458279374657 .
```

Equal charge fixes the zero mode. Equal initial squared norm fixes the sum of nonzero modal weights. Neither fixes the frequency-dependent energy loss.

## 3. Uniform pointwise control

From the inverse-frequency bound, $U\le B^2$ and $0\le E(t)-2S_\sigma\le B^2/(4t^2)$. The two corrections in the boxed identity have opposite signs, so $|\bar D-tS_\sigma|\le B^2/(4t)$. The oscillation of a periodic function is at most half its total variation. Hence

$$
|D-\bar D|\le\tfrac12\int |A_x|\le\tfrac t4\int(w_t^2+w_x^2).
$$

Since $|\int u_tu|\le E/(4\pi)$ by the zero mean and Cauchy's inequality,

$$
|D(t,x)-t S_\sigma|\le C(t):=
\frac14\left(e+\frac{\mu^2+e/(4\pi)}{t}\right)+\frac{B^2}{4t}.
$$

The calibrated error $C(t)/t$ is below $0.00008454$ from $t=2048$. The raw error is bounded by $(C(t)+e/2-\beta\ln t)/t$, below $0.00008563$ from $35000$ and decreasing there. This proves the first two rows of the table and uniform convergence.

## 4. A single station can average away the traveling terms

To reach much earlier times, integrate over one coordinate light-crossing period at **fixed** $x$. Write $V_\pm=u_t\pm u_x$. Compatibility and periodicity give $\int u_tu_x=0$ since $\int A_x=0$. Let $P_0(t,x)$ be the zero-mean periodic primitive of $u_tu_x=(V_+^2-V_-^2)/4$. Integrating the momentum equation in space and using the boxed mean identity yields the exact local formula

$$
D=\tfrac t2 E+P_0+\mu u/\sqrt t-u^2/(4t).
$$

The spatial mean of $u^2$ has canceled. Below, $\langle\cdot\rangle$ denotes the integral in $t$ from $T$ to $T+1$ and spatial norms use unit period.

**Traveling flux.** Each $V_\pm$ obeys $(\partial_t\mp\partial_x)V_\pm=-u/(4t^2)$ and has spatial norm $`\|V_\pm\|_2\le\sqrt e`$. At time $T+s$ the difference from the translated initial value $V_\pm(T,x\pm s)$ has norm at most $sB/(4T^2)$ for $0\le s\le1$. At each $x$ the integrals over $s$ of the two translated squares agree because they sweep the same unit circle with equal squared norms. Applying Cauchy to the difference of each actual and translated square gives

```math
\|\partial_x\langle P_0\rangle\|_1
\le\frac14\int_0^1 2\,(2\sqrt e)\,\frac{sB}{4T^2}\,ds
=\frac{\sqrt e\,B}{8T^2}.
```

The zero mean and variation bound give $`|\langle P_0\rangle|\le\sqrt e\,B/(16T^2)`$.

**Displacement.** The Fourier Cauchy bound $`\|u\|_\infty\le M=\sqrt{e/12}`$ follows from $\sum_{n\ne0}(2\pi n)^{-2}=1/12$. Let $u_f$ be the free one-dimensional wave with the same data at $T$. The interval integral of the forcing in the wave formula gives

$$
|u(T+s,x)-u_f(T+s,x)|\le M s^2/(8T^2).
$$

At fixed $x$ the free wave has zero time mean and $\langle u_f^2\rangle\le B^2$. To see the latter, write the spatial sine and cosine coefficients of the initial displacement as the vector $a_n$, of the velocity as $b_n$. The temporal coefficients at $x$ are projections of $a_n$ and $b_n/k_n$ on a unit vector. Temporal orthogonality bounds the integral by $\sum_n(|a_n|^2+|b_n|^2/k_n^2)/2$, at most $\sum p_n/k_n^2$ by modal energy decrease. Thus

```math
\langle u^2\rangle^{1/2}\le B+M/(8T^2),\quad
|\langle u/\sqrt t\rangle|\le
\frac{B}{2\sqrt{12}\,T^{3/2}}+\frac{M}{24T^{5/2}} .
```

For the second inequality subtract the midpoint value of $1/\sqrt t$ inside the free-wave integral. The derivative bound is $1/(2T^{3/2})$ and the centered unit interval has second moment $1/12$. Integrating the pointwise remainder gives the second term.

**Total.** The energy correction $t(E-2S_\sigma)/2$ lies between zero and $B^2/(8t)$. Its sign opposes the $-u^2/(4t)$ term, whose integral has the larger upper bound. Combining gives

```math
\left|\frac{\langle D\rangle}{T+1/2}-S_\sigma\right|
\le \frac{1}{T+1/2}\left[
\frac{\sqrt e\,B}{16T^2}
+\frac{(B+M/(8T^2))^2}{4T}
+\mu\left(\frac{B}{2\sqrt{12}\,T^{3/2}}+\frac{M}{24T^{5/2}}\right)
\right].
```

This decreases with $T$. It is below $0.000060$ at $T=7$ and $0.00004414$ at $T=8$. Averaging along a moving trajectory would require its own bound.

## 5. Finite local read and the cost of waiting

Use the areal rate $r=2H_\perp=e^{-A}/t$, with orbit area $t$ and the normal frame as in [Load](../Load/README.md). Thus $D=-\ln r-(1+\beta)\ln t+e/2$. For $T=8$ choose 4096 equal bins over $[8,9]$. In each bin take one sample $\hat r_j$ anywhere inside and let $t_j$ denote the bin midpoint. Compute

$$
\widehat S=\frac{1}{8.5\cdot4096}\sum_{j=1}^{4096}
[-\ln\hat r_j-(1+\beta)\ln t_j+e/2] .
$$

* Over this interval $C(t)<0.176$ and $S_\sigma<0.347$. Therefore $A\le9(0.347)+0.176-e/2+\beta\ln 8$ and $r>0.009$.
* A relative rate error at most $10^{-4}$ costs at most $10^{-4}/(1-10^{-4})$ in log units. Using the midpoint adds at most $(1+\beta)/(2\cdot4096\cdot8)$. Their sum is below $0.00012$ per sample.
* The derivative $D_t=t(w_t^2+w_x^2)/2-\mu^2/(2t)$ is bounded below by $-\mu^2/(2T)$. Total variation at fixed $x$ is at most $D(9,x)-D(8,x)+\mu^2/8\le0.347+2C(8)+\mu^2/8<0.703$. Comparing each true sample with its bin integral costs at most the bin width times variation within that bin. The total cost is below $0.703/4096$.

The combined error is less than $0.00004414+(0.703/4096+0.00012)/8.5<0.000080$. The threshold therefore tolerates arbitrary signs and correlations of the specified sample errors. The proof requires assignment to the correct bin, known normalization and a station following the areal normal. It budgets no physical cost for holding that trajectory, resolving the orbit area, measuring the rate or storing the samples.

Waiting for a pointwise read avoids the averaging construction but requires extreme absolute sensitivity. Indeed $A(2048,x)>306\ln 10$ by section 3. The raw rate tends to zero on both branches. No fixed absolute rate resolution suffices forever, even though the normalized logarithmic readings remain distinct. The field equations here are classical assumptions and the discrimination applies to this particular pair of known preparations.

### Reproduce

Run `python check.py` with Python 3 and python-flint 0.9.0, assertions enabled. [The transcript](results.txt) reports Arb enclosures at 168 bits. The check certifies the numerical inequalities, including the infinite-tail allowance. The wave identities, one-period cancellations and bounds between sampled points use the analytic arguments above.
