# What if a cell favours one end?

**Daniel John Murray · The Bounded Observer · R316 · Mathematical argument for review**

[Guide](README.md) · [Energy and speed identity](Ledger.md) · [Timing](Clock.md) · [Calculation](tilt.py) · [Results](tilt.txt) · [Lean algebra](Ledger.lean)

The symmetric bound uses the fact that a face spanning two layers has to blur a vertex clock reading. A one-sided sampler can remove that blur entirely. Yet it moves the effective clock away from the centre of the face. That displacement can excite the vacuum. The following calculation optimizes the two effects together.

Use the [same model, error definitions and conventions](Ledger.md), including the fixed subtraction. The six linear responses have nonnegative normalized weights on vertex samples at fixed finite offsets, independent of $L$. The new result requires **no reflection symmetry**. One can allow different rules for every orientation. Put

$$
 t=\frac{\langle \omega n_1^2 n_2^2\rangle}{e},\qquad
 d_i(p)=2\sin(p_i/2),\quad \omega=|d|,\quad n=d/\omega,\quad e=\langle\omega\rangle,
$$

where brackets are the normalized Brillouin-zone integral. The value of $n$ at zero is immaterial. Then

$$
 \boxed{\lim_{L\to\infty}
 \frac{\delta-6E/e_L}{k^2}\ \ge\
 \frac{1-9t}{16(1-3t)}\ >0,\qquad k=2\pi/L.}
$$

The constant is about **0.01792859**, compared with **0.5** under reflection symmetry. It is sharp if offsets can be selected independently in different directions. The result concerns the displayed **combination** of errors, even when the individual terms have no limit.

## 1. The small-wave-number limit

Write $\alpha_i$ and $\beta_i$ for the mean offsets on $E_i$ and $B_i$ respectively, measured from each cell's own centre along direction 1. Let $V$ be the sum of the variances of the four tangential samplers $E_2,E_3,B_2,B_3$. Direct expansion of their Fourier factors gives $D/k^2\to V$.

Here is a derivation of the second term. At reciprocal momentum $p$ set $q=k\hat e_1-p$, $n=d(p)/\omega_p$, $m=d(q)/\omega_q$. Keep that lift in the sines when a momentum crosses a zone boundary. Use $\Pi_n=I-nn^\top$ and $J_n x=n\times x$. Put $U,W$ equal to the diagonal matrices of the electric and magnetic Fourier factors $G_c(k)$. With zero-frequency pairs omitted the transition cost per site is

```math
 R_L=\frac{1}{8L^3}\sum_p
 \frac{\omega_p\omega_q}{\omega_p+\omega_q}
 \left\|\Pi_n U\Pi_m+J_n^\top W J_m\right\|_F^2 .
```

For clarity, plane waves use the physical centre of each link and face in their Fourier phases. A difference on opposite sides of the face gives $i d_j$ in the curl. At flat lapse the physical basis for each nonzero $p$ is an orthonormal pair perpendicular to $d(p)$. The electric momentum creates a photon with factor $i\sqrt{\omega_p/2}$ times a polarization, while the curl creates it with factor $-i\sqrt{\omega_p/2}$ times the crossed polarization. Each square in the Hamiltonian has weight one half. Thus the ordered pair creation coefficient is $-\sqrt{\omega_p\omega_q}/4$ times the bilinear polarization entry and the source Fourier amplitude. Summing the squared entries over both polarizations gives the Frobenius norm above. The two contractions of the creation and annihilation operators give a factor of two, also for coincident modes. The two real-profile Fourier powers sum to one. The energy denominator is the sum of the frequencies. Conjugating all the Fourier factors by choosing the opposite Fourier convention leaves the cost unchanged.

For $U=W=I$ the two polarization singular values of the amplitude are $1+n\cdot m$. Choose one direction perpendicular to both wave vectors and complete each transverse frame by crossing. The degenerate parallel cases follow by continuity. Since $|d(p)+d(q)|\le k$, this factor is bounded by $2k^2/\max(\omega_p,\omega_q)^2$. Also $`U=I+ik\,\mathrm{diag}(\alpha)+O(k^2)`$ and analogously for $W$.

Away from the zero frequency the matrix divided by $ik$ therefore tends to

```math
 \Pi_n\,\mathrm{diag}(\alpha)\,\Pi_n-J_n^\top\mathrm{diag}(\beta)J_n .
```

For a direct limit bound, put $r=\max(\omega_p,\omega_q)$. At each retained pair $r$ is at least a constant times $k$. The frequency factor is at most $r$. Thus after division by $k^2$ the summand is bounded by a constant times $r+k^2/r^3$. The contribution from $r$ below a small radius $\rho$ is bounded by a constant times $\rho^4+k^2(1+\log L)$ by counting shells of the grid about the origin. Away from that region ordinary Riemann convergence applies. For centred first moments the linear part is zero, so directly $R_L=O(k^4(1+\log L))$. These estimates also apply to a fixed signed filter with unit sum and bounded coefficients.

## 2. A quadratic cost for moving the clocks

The limit of $6R_L/(e_L k^2)$ is $3/(8e)$ times the integral of $\omega$ times the squared Frobenius norm of the last matrix. Call this limit $Q$. Under the probability measure weighted by $\omega/e$ the mean of $n_i^2$ is $1/3$, that of $n_i^2n_j^2$ for $i\ne j$ is $t$, and that of $n_i^4$ is $1/3-2t$. Thus $`0<t<1/9`$. For the strict upper bound average the sum of squared differences between the three squared components. It has mean $2-18t$ and is positive on an open set.

In the electric square the coefficients come from $`(\Pi_n)_{ij}^2`$, giving $2/3-2t$ on the diagonal and $t$ off it. The magnetic square is the same because $J_nJ_n^\top=\Pi_n$. The cross term uses $`(J_n)_{ij}^2`$, zero on the diagonal and $1/3$ off it after averaging. Hence

```math
 8Q=\sum_{i\ne j}(\alpha_i-\beta_j)^2
  -3t\sum_{i<j}\big[(\alpha_i-\alpha_j)^2+(\beta_i-\beta_j)^2\big].
```

The desired limit is $V+Q$. For symmetric samplers $Q=0$ and the two transverse magnetic variances alone already total at least $1/2$.

## 3. A sharp lower bound

Write $\alpha=(a,u+h,u-h)$ and $\beta=(b,v+r,v-r)$, with $r$ now a transverse displacement parameter. Let $S=(\alpha_2-\beta_3)^2+(\alpha_3-\beta_2)^2$. Completing squares gives the [checked identity](Ledger.lean)

```math
 \begin{aligned}
 8(1-3t)Q-(1-9t)S={}&
 2((1-3t)a-v+3tu)^2+2((1-3t)b-u+3tv)^2\\
 &+(1+27t^2)(h+r)^2+(1-3t)(1-9t)(h-r)^2 .
 \end{aligned}
```

Each electric tangential offset is an integer. Each magnetic tangential offset is a half-integer. Take an independent draw from each sampler in a crossed pair. The expected squared difference is the square of the mean difference plus the two variances, and is at least $1/4$. This is a mathematical product of distributions, with no independence assumption on two physical clocks. Summing over the two crossed pairs gives $V+S\ge1/2$. Since $0<(1-9t)/(8(1-3t))<1$, the bound on $V+Q$ follows.

**Attainment.** Put $\alpha_2=\alpha_3=0$ and $\beta_2=\beta_3=1/2$ by deterministic sampling. For the two normal directions use

$$
 \alpha_1=\frac{1}{2(1-3t)},\qquad
 \beta_1=-\frac{3t}{2(1-3t)} .
$$

These are approximately $0.67829$ and $-0.17829$. Interpolate the electric offset between $1/2$ and $3/2$ and the magnetic offset between $-1$ and $0$. The normal variances do not enter $V$. Every square above vanishes, $S=1/2$, and $V=0$. This construction singles out direction 1. It attains a bound for the given experiment and makes no claim to give a universal, rotation-independent law.

## 4. An escape and its price

Use deterministic centred sampling at integer centres. For every half-integer centre take weights $9/16$ on each of the two nearest vertices and $-1/16$ on each of the next two. The weights sum to one and both the first and second moments vanish. These are the usual cubic interpolation coefficients at a midpoint. The common Fourier response there is

$$
 G(k)=\frac{9\cos(k/2)-\cos(3k/2)}8=1-\frac{3}{128}k^4+O(k^6).
$$

Use these linear multipliers for small lapse perturbations, where all are positive. Then $H=0$, every individual speed excess is $O(k^4)$ and $E=o(k^2)$. Even a globally positive extension is possible by exponentiating the weighted mean of the logarithms. For this extension $\bar h_c=(|G_c|^2-1)/2$ by expanding the logarithm and exponential, again $O(k^4)$. Neither construction is monotone in all vertex clocks. The [clock calculation](Clock.md) identifies a time cost for the linear version.

The [replay](tilt.txt) compares the full matrix pair formula with its two-polarization reduction and direct real-space singular frequencies on the small lattices. It checks 6,000 asymmetric filters and follows the three constructions to $L=256$. The lower bound uses the algebra and the continuum integral. The numerical checks alone cannot prove the limit.
