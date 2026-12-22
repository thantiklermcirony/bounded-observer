[All studies](../../ORDER.md) · [Original source](../../collection/Chronological/Clock.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When does a sign require a physical clock?

[Chapter guide](README.md) · [Earlier comparison](../Finite-Memory/README.md) · [Calculation](../../collection/Chronological/clocktest.py)

An oscillator turned through half a period changes sign. A finite pulse with several frequencies generally has **no single time shift that reverses it**. That difference changes the resources required to read a bit without an external phase standard.

Impose one precise restriction. The final effect must commute with total free energy, including any clock supplied to the receiver. States have known relative preparations but no supplied origin of time. A fixed change of basis within a degenerate energy sector is allowed. This is a symmetry test. It does not impose a deadline, spatial locality or bounded interaction complexity.

* For one resonant oscillator with a clock occupying $m+1$ consecutive energy levels, the best sign error is asymptotic to $m!/[4(4x)^m]$ at large mean signal occupation $x$ and fixed $m\ge1$. A fixed number of clock energies, even with arbitrary gaps, cannot support exponentially small error.
* For a compact doublet from the [previous experiment](../Finite-Memory/Meter.md), an energy-conserving measurement without any extra phase clock achieves exponentially small error and positive mean output flux. Both optical survival tests hold at area proportional to $x$. This requires global control of the energy sectors. It shows why the resonant obstruction cannot be transferred to this pulse by assuming that sign reversal is always a time translation.

## 1. A finite clock with one resonant signal

Use the equal-prior coherent states $|\pm\sqrt{x}\rangle$ at frequency $\omega$. The reference is independent of the sign, with energies $0,\hbar\omega,\ldots,m\hbar\omega$ and pure-state energy probabilities $q_j$. A mixture cannot improve the optimum over pure preparations since success for a fixed test is linear in the reference state. Extra degeneracy at each energy also does not change the result for a pure clock.

Write $p_n=e^{-x}x^n/n!$, zero at negative integers. In the subspace of total energy $n\hbar\omega$ the two projected vectors have common squared norm $S_n$ and real inner product $(-1)^n D_n$ where
$$
 S_n=\sum_{j=0}^m q_jp_{n-j},\qquad D_n=\sum_{j=0}^m(-1)^j q_jp_{n-j}.
$$
Diagonalizing the difference of their two rank-one projectors gives eigenvalues $\pm\sqrt{S_n^2-D_n^2}$ on their span, with zero difference in the collinear case. The optimal energy-invariant test acts in each sector. Thus
$$
 \epsilon=\frac12\sum_n\big(S_n-\sqrt{S_n^2-D_n^2}\big),\qquad
 \frac H4\le\epsilon\le\frac H2,\qquad H=\sum_{S_n>0}D_n^2/S_n .
$$
When $m=0$ the sign is wholly inaccessible.

For $m\ge1$ define
$$
 C_k(n)=\sum_{j=0}^k(-1)^j {k\choose j}
          \frac{n(n-1)\cdots(n-j+1)}{x^j}.
$$
Their generating function $\sum C_k(n)t^k/k!=e^t(1-t/x)^n$ gives
$\mathbb E_p[C_k C_l]=1_{k=l}k!/x^k$ by multiplying two series and taking expectation. In the expansion $D_n/p_n=\sum_{k=0}^m a_k C_k(n)$ we have $q_j=\sum_{k\ge j}{k\choose j}a_k$, so $\sum 2^k a_k=1$. Therefore
$$
 \sum_n D_n^2/p_n=\sum_{k=0}^m a_k^2 k!/x^k
 \ge\left(\sum_{k=0}^m(4x)^k/k!\right)^{-1}.
$$
On $|n-x|\le x^{2/3}$, $S_n/p_n=1+o(1)$ uniformly for all $q$ at fixed $m$. Outside this range both $\sum S_n$ and $\sum D_n^2/p_n$ are negligible to every power of $x^{-1}$. Indeed $|D_n/p_n|\le S_n/p_n\le 1+(n/x)^m$ with uniformly bounded fourth moment for $x\ge1$, and the Poisson tail is at most $2\exp(-c x^{1/3})$ for large $x$ by the exponential generating function. These facts give the stated asymptotic lower bound.

Choose the clock probabilities $q_j=2^{-m}{m\choose j}$. This uses mean clock energy $m\hbar\omega/2$. Now $D_n/p_n=2^{-m} C_m(n)$ and $D_n/S_n=o(1)$ uniformly in the central range. Expanding the square root and using the same tail bound gives
$$
 \boxed{\inf_q\epsilon\sim m!/[4(4x)^m].}
$$
For varying $m$, $S_n\ge 2^{-m}p_n$ gives the direct upper bound $\epsilon\le m!/[2(2x)^m]$ for this preparation. Taking $m=\lfloor x\rfloor$ suffices for exponential accuracy. The resonance example is an oscillator energy comparison. A monochromatic field is not an exact compact pulse.

### Arbitrarily spaced clock levels

Let the reference have $d=m+1$ distinct energies $E_j$. Set $f(t)=\sum q_j e^{-i E_jt/(\hbar\omega)}$. Invariance allows a translation of the entire minus input alone by the dimensionless time $t$ without changing its error. The unrestricted two-vector overlap bound for that translated pair yields
$$
 \epsilon\ge \tfrac14 |f(t)|^2\exp[-2x(1+\cos t)].
$$
For $0<\delta\le1$ there is a $t$ within $\delta$ of $\pi$ with $|f(t)|\ge(\delta/C)^m$, $C=8e(\pi+2)$. To see this choose $N=\lceil\pi m/\delta\rceil$ and form $s_k=f(\pi-k\pi/N)$. This sequence is a sum of $d$ powers $z_j^k$ with $|z_j|=1$. Multiplication of its generating series by $\prod_j(1-z_j z)$ leaves a polynomial of degree at most $m$ whose coefficients have magnitude at most $2^d\max_{0\le k\le m}|s_k|$. The inverse product has degree-$`n`$ coefficient of magnitude at most $\binom{n+m}m$. Since $s_N=1$,

```math
 1\le d\,2^d{N+m\choose m}\max_{0\le k\le m}|s_k|
 \le (C/\delta)^m\max_{0\le k\le m}|s_k|.
```

All these first $m+1$ samples lie inside the desired interval. For $1\le m\le x$ take $\delta=\sqrt{m/x}$, giving
$$
 \epsilon\ge\tfrac14\left(\frac{m}{eC^2x}\right)^m.
$$
Consequently $m=o(x)$ cannot achieve $\epsilon\le e^{-cx}$ for any fixed $c>0$ as $x\to\infty$. The bound prices distinct energies available to the reference. An additional sign-independent system with energy coherence would also count as part of the reference.

## 2. A compact pulse that carries its own relative phase

Use $s=u/L$, dimensionless frequency $k=L\omega$ and the [coherent channel normalization](../Live-Relay/Quantum.md). Define
$$
 b(s)=\frac{1_{[1,2]}(s)-1_{[3,4]}(s)}{\sqrt2},\qquad
 \widetilde b(k)=\int b(s)e^{iks}ds,\qquad
 J=\int_0^\infty |\widetilde b(k)|^2\frac{dk}{k}.
$$
The two coherent currents have means $`\pm\sqrt{I/L}\,b(u/L)`$. Their mean occupation is $x=ILJ/(\pi\hbar)$. The normalized one-photon frequency density and its mean are
$$
 \mu(k)=\frac{|\widetilde b(k)|^2}{kJ}
       =\frac{8\sin^2(k/2)\sin^2 k}{J k^3},\quad k>0,
 \qquad \bar k=\pi/J .
$$
The pulse has no zero-frequency step. It does have sharp edges. Its mean energy is finite, but its second energy moment diverges.

The coherent state has Poisson photon counts. Conditional on $n$ photons their frequencies have product density $\mu^{\otimes n}$. The two signs differ by $(-1)^n$. Consequently the total energy in units $\hbar/L$ has probability measure $S_x$ and the parity-weighted difference measure is $D_x$ where

```math
 S_x=e^{-x}\sum_{n=0}^\infty\frac{x^n}{n!}\mu^{*n},\qquad
 D_x=e^{-x}\sum_{n=0}^\infty\frac{(-x)^n}{n!}\mu^{*n}.
```

Here $`\mu^{*0}`$ is a unit atom at zero. At a fixed positive total frequency $k$, the squared norms in the even and odd photon sectors are the densities $r_e,r_o$ of $(S_x\pm D_x)/2$. The vectors are orthogonal by photon number. One photon and two photons can carry the same total energy. Their relative phase survives all common time translations.

### A stationary readout

Attach a blank two-state register with degenerate free energies. At each positive total energy, map the normalized even input vector with the blank to a **single photon of that total energy** with register state $|0\rangle$. Map the normalized odd vector to the same single photon with register state $|1\rangle$. Use common spectral phase $e^{iks_0}$ with $s_0=5/2$ in the chosen preparation frame. Leave the vacuum with register $|0\rangle$ unchanged. The normalized parity vectors are independent of sign and depend on the design occupation $x$.

Formally in each photon sector change variables to the sum $k$ and the fractions $k_i/k$, with the usual Jacobian $k^{n-1}$. This realizes the positive-energy space as a direct integral with measurable input vectors. The two orthogonal mappings extend to unitaries on the fibers, for example by completing both pairs using a fixed countable basis and Gram–Schmidt, skipping zero remainders. Their direct integral commutes with total energy. Translating a pulse multiplies both vectors by the same phase, just translating the output. This operation uses only the assumed symmetry. It is not a construction by local gates.

The two outgoing register amplitudes at each positive frequency are thus $e^{iks_0}(\sqrt{r_e(k)},\pm\sqrt{r_o(k)})$. Read in the sum and difference basis. This gives the optimal energy-invariant error, by the same two-vector calculation as above, now integrated with respect to $S_x$,

```math
 \epsilon=\tfrac12\int\left(1-\sqrt{1-(dD_x/dS_x)^2}\right)dS_x,\qquad
 \frac12 e^{-x}\le\epsilon\le\frac12\|D_x\|_{\rm TV}.
```

The lower bound is the vacuum event. Here the variation norm is the integral of absolute mass. Already $`\|D_1\|_{\rm TV}<1`$ since the one- and two-photon densities overlap on a positive interval. Convolution gives $`D_{x+y}=D_x*D_y`$, so $`\|D_x\|_{\rm TV}\le\|D_1\|_{\rm TV}^{\lfloor x\rfloor}`$. The same reasoning works for any spectrum with even and odd sums overlapping in measure. Without overlap the phase restriction makes the error exactly one half.

### A quantitative rate for this waveform

Let $\phi(t)=\int e^{itk}\mu(k)dk$. The signed measure has transform $\exp[-x(1+\phi(t))]$. For a uniform bound $1+\Re\phi(t)\ge\gamma$ with $0<\gamma\le1$, remove the vacuum atom and call the remaining density $f$. Integrating the exponential along the segment from $0$ to $\phi(t)$ gives
$$
 |\widehat f|\le x e^{-\gamma x}|\phi|,\qquad
 |\partial_t\widehat f|\le x e^{-\gamma x}|\phi'|.
$$
Plancherel and Cauchy–Schwarz with weight $1+k^2$ bound $`\|f\|_1`$ by
$`x e^{-\gamma x}\sqrt{\pi\int(1+k^2)\mu^2\,dk}`$. From $|\widetilde b|\le\sqrt2\min(k,1)$ one has $\mu,k\mu\le2/J$. Thus the square root is at most $\sqrt{2\pi(1+\bar k)/J}<2.67$.

For the remaining real-part bound use $h(t)=t^2\log|t|$, $h(0)=0$,
$$
 U(t)=\tfrac12[h(t+1)+h(t-1)-2h(t)]-\tfrac32,\qquad
 K(t)=\tfrac12[U(t+2)+U(t-2)]-U(t).
$$
The [logarithmic kernel](../Live-Relay/Quantum.md) for the pulse and its translate gives $K=J\Re\phi$ by integrating the two rectangles. In particular $`U(t)=\int_0^1\int_0^1\log|t+v-w|dv\,dw`$ and $J=K(0)=(9\log3-8\log2)/2$. For $t\ge5$, $|U''|$ on $[t-2,t+2]$ is at most $(t-3)^{-2}$, hence $K(t)\ge-2/(t-3)^2$. On $[0,5]$, [the check](../../collection/Chronological/clocktest.py) encloses the logs on a grid of step $1/200$ by rational series with a geometric remainder. The Lipschitz constant of $\Re\phi$ is at most $\bar k$, giving a correction of $\bar k/400$ at the closest grid point. Evenness then yields $\gamma=0.65$ on the whole line. The arithmetic uses the alternating series for $\pi=16\arctan(1/5)-4\arctan(1/239)$ for an upper bound. We obtain

```math
 \boxed{\epsilon\le\tfrac12\big[e^{-x}+2.67x\,e^{-0.65x}\big].}
```

## 3. Pay for both optical profiles

Use [the two separate initially parallel sections](../Finite-Memory/Threshold.md) with $\mathcal A=R^2/(4\pi G_{\rm N}\hbar)$, $y=r/R$, and dimensionless excess flux $P(s)=L^2 j_{\rm physical}(Ls)/\hbar$. Require $y\ge1/2$ through $s=5$ and use
$$
 -y''=\frac{P}{\mathcal A y}.
$$
Here the initial limit is $y(-\infty)=1$, $y'(-\infty)=0$ to include output tails. This changes the finite-window test. The input flux $P_{\rm in}=x\bar k b^2$ has mass $x\bar k$, mean time $s_0$ and normalized time variance $V=13/12$. These means and variances concern flux as a weight on time.

The outgoing state contains only the vacuum and one-photon sectors. The normal-ordered quadratic stress has no two-annihilator expectation. The remaining mean is nonnegative,

```math
 P_{\rm out}(s)=\frac1{2\pi}\sum_{a=e,o}
 \left|\int_0^\infty \sqrt{k\,r_a(k)}e^{-ik(s-s_0)}dk\right|^2 .
```

The integrals are understood as $L^2$ Fourier transforms. By Plancherel the total is $x\bar k$ and the profile is symmetric around $s_0$. It is independent of the bit value.

**The output time spread is bounded even after combining photons.** For a frequency density $g$ put
$$
 B(g)=\int_0^\infty |(\sqrt{k g(k)})'|^2dk .
$$
The functional is subadditive on nonnegative mixtures by the derivative bound for a vector norm. For $`g_n=\mu^{*n}`$,
$$
 B(g_n)\le n B(\mu).
$$
Indeed in the simplex coordinates of §2, $\sqrt{k g_n(k)}$ is the norm over the fractions $t_i$ of $\prod_i\sqrt{k\mu(kt_i)}$. Write $a(v)=1+v\mu'(v)/\mu(v)$ away from density zeros. Differentiating the product, bounding the derivative of its norm and reverting to $n$ independent frequencies $k_i$ gives
$$
 B(g_n)\le \tfrac14\mathbb E\left[\frac{(\sum_i a(k_i))^2}{\sum_i k_i}\right]
 \le \tfrac14\mathbb E\left[\sum_i a(k_i)^2/k_i\right]=nB(\mu).
$$
The zeros are harmless since $\sqrt{k\mu}=|\widetilde b|/\sqrt J$ has a square-integrable weak derivative and vanishes at zero. The displayed bound justifies the product differentiation in the weak sense on compact subsets of $k>0$ and gives a finite norm on the whole half-line. The traces at zero vanish for the finite convolutions by $\mu(k)=O(k)$. The mixture bound passes to the infinite sum by convergence of the square roots in $L^2$ and weak lower semicontinuity, preserving zero trace.

Removing the phase $e^{iks_0}$ from $\widetilde b$, using the norm derivative inequality again, and applying Plancherel gives $B(\mu)\le\bar k V$. Consequently

```math
 \int(s-s_0)^2 P_{\rm out}(s)\,ds
 =B(r_e)+B(r_o)\le x B(\mu)\le x\bar k V.
```

For either profile, put $d=5-s_0=5/2$. The first moment relevant to focusing obeys

```math
 M=\int(5-s)_+P(s)\,ds\le
 \tfrac12 x\bar k\big(d+\sqrt{d^2+V}\big),
```

using $u_+=(u+|u|)/2$. Until a hypothetical first crossing of $1/2$, double integration gives $1-y\le2M/\mathcal A$. More explicitly, when $\mathcal A>4M$ the integral map $y\mapsto1-\int_{-\infty}^s(s-t)P(t)/(\mathcal A y(t))dt$ is a contraction on continuous functions in $[1/2,1]$ up to the deadline, with Lipschitz constant at most $4M/\mathcal A$. This also proves existence with the prescribed past limit. Hence a sufficient condition for both sections is

```math
 \boxed{\mathcal A>2\bar k (d+\sqrt{d^2+V})x\simeq15.07158\,x.}
```

At $x=16$ a sufficient normalized area is 241.168 and the error upper bound is 0.000651 to upward rounding. The correction is for the entire mean outgoing beam, including arbitrarily early tails. The binary decision has no proved finish time. This area is **not** an operating comparison at the fixed deadline of the previous chapter.

## 4. What the counterexample buys and what it spends

The resonant theorem forces a large phase reference in one model. In the second, equal total energy can arise in different photon-number sectors. A relative phase between those sectors can be read without a clock setting the absolute origin. Requiring conservation of photon number as well would erase this route.

The stationary transformation is unrestricted within each energy sector. It processes the entire temporal mode, rearranges many photons into one of increasing frequency, and allows output tails before the input begins. An operation specified this way may fail causality as a real-time local scatterer. It has no demonstrated coupling to a finite apparatus with gravitational loading. Even the mean-source rule can be unreliable for a single outgoing photon with large stress fluctuations. The two optical calculations are separate tests, with no common spacetime through the interaction established. What fails is the inference that requiring energy symmetry alone prices a physical clock in the same way for every waveform.

The [script](../../collection/Chronological/clocktest.py) checks the rate by rational arithmetic and evaluates the remaining examples numerically. Its clock rows use binomial probabilities and truncated Poisson sums. The output comparisons are calculations from assumed laws.

