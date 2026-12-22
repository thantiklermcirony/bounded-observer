[All studies](../../ORDER.md) · [Original source](../../collection/Material-Time/Cost.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The least reference occupation for a visible record

[Guide](README.md) · [Noise](Noise.md) · [Register](Visibility.md) · [Numerical enclosures](Rotor.md)

A clock sees a sum of incoming waves. For **one prescribed inspection pulse**, one collective canonical mode contains all the incoming uncertainty relevant to the register. Squeezing every spatial mode wastes resources. The sharp high-noise cost of retaining a given interference visibility reduces to a particle on a circle in a cosine potential, even though no circular configuration variable was assumed for the clock.

## 1. Which cost?

Take the unprimed oscillator widths in [Noise, section 3](Noise.md) as the reference for all metric and active clock pairs. Write $E$ for the expectation of the sum of their occupation numbers in that basis. This is a dimensionless budget **relative to a specified preparation**. It excludes the signal, detector gain, physical energy of the background and the cost of organizing correlations. It is not a gravitational energy condition.

Normalize every canonical pair to vacuum variances $1/2$. In those coordinates the integrated linear form $L_{N,H}$ has real coefficient vector of squared length $2V$, where $V=V_{N,H}$ is its variance in the reference product vacuum. An orthogonal symplectic rotation maps that vector to a single position axis. Indeed the unitary group of the complex mode coordinates acts transitively on the unit sphere and preserves total occupation. Thus in the rotated basis

```math
 L_{N,H}=\sqrt{2V}\,Q_c,\qquad
 |\langle e^{2i\lambda L_{N,H}}\rangle|
 =|\langle e^{itQ_c}\rangle|,\qquad t=2|\lambda|\sqrt{2V}.
```

The absolute value is unchanged if $\lambda<0$. In the scaling of [Quantization](Quantization.md), $|\lambda|=\rho$. The subscript $c$ denotes the collective mode, independent of the selected signal oscillator. Even when all the clock and geometry modes are entangled, tracing the other modes leaves this characteristic function unchanged and can only lower the counted cost. Conversely put all other modes in vacuum. Thus the optimum is exactly the single-oscillator optimum for $N_c=(P_c^2+Q_c^2-1)/2$.

For each fixed $H>0$ the coefficient vector is square summable after removing the cutoff, including the [point variant](Point.md). This construction is a finite-rank change of the reference preparation, unlike the full family of shears in Noise. Its resource cost is uniform in the spatial cutoff at fixed $H$, although it can grow without bound as $H$ tends to zero. It presumes knowledge of the inspection pulse. The result does not promise optimality for different readings at once.

## 2. Two different optimization problems

For minimum **variance** at fixed $E$, the answer is

```math
 \mathrm{Var}\,L_{N,H}\ \ge\
 V(\sqrt{E+1}-\sqrt E)^2 .
```

Indeed $v_Q v_P\ge1/4$ and $v_Q+v_P\le2E+1$ for the collective pair. A centred squeezed vacuum attains equality. For that state a specified visibility $`0<v<1`$ can be reached by taking $e^{-2r}=4|\log v|/t^2$ and $E=\sinh^2r$ when $t^2>4|\log v|$. The cost is $t^2/(16|\log v|)+O(1)$ as $t\to\infty$. When the vacuum already suffices, use it.

Minimum **occupation for a specified visibility** allows non-Gaussian preparations. Set

```math
 E_t(v)=\inf\{\langle N_c\rangle:\ |\langle e^{itQ_c}\rangle|\ge v\}.
```

Put $K(v)$ equal to the minimum of $\sum_{n\in\mathbb Z}n^2|c_n|^2$ over normalized real even nonnegative sequences with $\sum_n c_nc_{n+1}\ge v$. We will show
$$
 \boxed{\qquad (t^2K(v)-1)/2\le E_t(v)
 \le t^2K(v)/2+o(1)\quad (t\to\infty).\qquad} \tag{1}
$$
The lower bound holds for every $t>0$. The upper construction has real positive characteristic function. The proof applies to all finite-occupation states, including mixed states. The register formula extends to them at fixed $H,N$ by trace-norm approximation and unitarity in [Quantization](Quantization.md).

## 3. Why the circle appears

Let $e(u)$ be the lowest periodic eigenvalue of $-\partial_\theta^2-u\cos\theta$ on a circle of circumference $2\pi$. The kinetic term in the Fourier basis is $n^2$, and the potential couples nearest neighbors by $-u/2$. The angle and angular momentum problem and its Mathieu eigenfunctions are well established. See [Hradil and collaborators](https://arxiv.org/abs/quant-ph/0605137). The link here is the resource problem for the clock pulse.

The ground state is simple by the positive periodic ground-state theorem, including the constant solution at $u=0$. Its Fourier coefficients can be taken nonnegative by replacing them by their absolute values in the form. Reflection symmetry makes them even. At $u>0$ the three-term recurrence then makes every coefficient strictly positive. Bounded perturbation of the simple ground eigenvalue gives continuity of $m(u)=-e'(u)=\langle\cos\theta\rangle_u$. It is nondecreasing by concavity of $e$, with $m(0)=0$. A normalized bump of width $u^{-1/4}$ at zero gives $e(u)\le-u+O(\sqrt u)$, hence $m(u)\to1$. For any $`0<v<1`$ choose $u$ giving $m(u)=v$. The variational inequality and that eigenvector give the exact dual formula

```math
 K(v)=\sup_{u\ge0}\{e(u)+uv\}>0.
```

Positivity follows also from attainment and the fact that the zero kinetic state is constant.

## 4. A lower bound for every state on the real line

Choose a phase $\varphi$ so $\langle\cos(tQ_c-\varphi)\rangle=|\langle e^{itQ_c}\rangle|$. For a pure wavefunction $f(q)$ on the line put $g(q)=g_u(tq-\varphi)$ using the strictly positive periodic ground function $g_u$. Integration by parts on compactly supported smooth $f$ gives
$$
 \int\left(|f'|^2-t^2[u\cos(tq-\varphi)+e(u)]|f|^2\right)dq
 =\int g^2|(f/g)'|^2dq\ge0 .
$$
By form closure the inequality extends to finite kinetic energy, and it holds with the same $\varphi$ for every term of a mixture. The mixed expectation therefore obeys $\langle P_c^2\rangle\ge t^2(e(u)+uv)$ for every $u\ge0$. Optimizing and using $\langle Q_c^2\rangle\ge0$ proves the first part of (1). This derivation needs no periodicity of a physical clock position.

## 5. Nearly attain it with one collective mode

Use the real even minimizing coefficients $c_n$ of section 3. In momentum space let $\zeta_t$ be a normalized, even, smooth vacuum Gaussian cut off inside $(-t/2,t/2)$ and unchanged up to normalization on $[-t/4,t/4]$. Its oscillator energy tends to $1/2$. Prepare

```math
 \widehat f_t(p)=\sum_{n\in\mathbb Z}c_n\,\zeta_t(p-nt).
```

The translates have disjoint supports. Translation by $t$ overlaps precisely neighboring copies, so $\langle e^{itQ_c}\rangle=\sum_n c_nc_{n+1}=v$ exactly. The derivative norm is unchanged from one packet. Its momentum second moment gains $t^2 K(v)$ by evenness. Thus the occupation is $t^2 K(v)/2+o(1)$, proving the second bound.

## 6. The price of compensating weak curvature

At fixed $\rho>0$ let the cutoff tend to infinity after the finite-dimensional quantum limit. The reference variance obeys $H^2 V_H\to\mathcal C>0$ by [Noise](Noise.md). With $t^2=8\rho^2 V_H$, equation (1) yields the sharp leading law
$$
 \boxed{\lim_{H\downarrow0} H^2 E_{2\rho\sqrt{2V_H}}(v)
       =4\rho^2\mathcal C K(v).}
$$
Equivalently the upper and lower bounds squeeze the same coefficient along cutoff sequences tending to infinity in the linear observable. No sequence of preparations of bounded total **reference** occupation can retain a fixed nonzero visibility at this normalization. This includes mixtures, correlations between modes and non-Gaussian states independent of the signal, within the limiting overlap problem. Preparing one collective mode suffices at the displayed leading price. The [enclosures](Rotor.md) compare this coefficient with the squeezed-Gaussian cost.

Another choice is to reduce $\rho$ in proportion to $H$ and keep the unprepared reference state. Then $t$ stays bounded. This transfers the cost to apparatus normalization. These two options are physically different. Neither argument prices gravitational energy, the time or spatial access needed for preparation, or a change to the underlying commutator or dynamics. The lower bound applies to states fixed in the rescaled variables as $x\to0$ at each $N,H$. It does not assert convergence for arbitrary families with unbounded fluctuations in that first limit.
