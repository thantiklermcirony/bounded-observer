# When many signs carry one letter

A receiver trying to recover **every independent sign** encounters a sharp limit even if it may measure the entire field at once. At total $I=1$, 387 independent signs clear 99% joint success and 388 fail. Yet a sender using a **code** can send arbitrarily many distinct letters at the same $I$ and reliability if the number of available species can grow without charge. The two results hold in the same quantum benchmark, with the same classical pulse and the same classical metric.

The distinction concerns what the observer can distinguish. A bound on the strength of one pulse leaves the number of independent physical channels unspecified.

## What is held fixed

Take the compact pulse of the [wave calculation](../Wave/README.md). On the circle of length $2\pi$, at $t=1$, start with

```math
F(x)=\frac{64\pi}{5}\cos^6(x-\pi)\,\mathbf1_{\{|x-\pi|\le\pi/2\}},\qquad F_t=0 .
```

Use $m$ independent copies with signs $s_i=\pm1$, each with radius $r/\sqrt m$. Each copy obeys $\theta_{tt}+t^{-1}\theta_t-\theta_{xx}=0$. The classical sum of gradient stresses is independent of the signs and of $m$ because the sign squares to one and the $m$ squared radii sum to $r^2$. All codewords start with the same classical data near the receiver. We compare one preparation, no postselection, uniform labels, and probability of an entirely correct label.

In units $\hbar=1$ take $I=A r^2>0$ with $A$ the common transverse normalization. On a fixed background use the canonical nonzero modes of $`\sqrt{I/m}\sqrt t\,\theta`$ with momentum its time derivative after a boundary term is removed. Choose vacuum frequencies $n$ at launch. The rescaled wave equation contains $+1/(4t^2)$, so this choice differs from instantaneous Hamiltonian diagonalization. The common compact zero mode is in momentum state zero. The classical mean $\pm2\pi$ differs by whole turns. A momentum eigenstate supplies no localized absolute angle. Using noncompact position, a different vacuum, a detectable absolute reference, or extra label-dependent launch data changes the question.

We allow arbitrary global positive operator valued measurements on the signal. A label-independent evolution, restriction to a detector, or subsequent processing cannot increase optimal success since the measurement can be pulled back through that channel. Global attainability need not imply attainability in a finite region or time window.

## Normalization and an exact occupation

Write $`F_n=(2\pi)^{-1}\int F(x)\cos(nx)\,dx`$. The orthonormal real cosine basis is $\cos(nx)/\sqrt\pi$ for $n>0$. All sine amplitudes vanish. On one species

```math
q_n=s_i\,2\sqrt{\pi I/m}\,F_n,\quad p_n=q_n/2,\quad
\alpha_n=(n q_n+i p_n)/\sqrt{2n}.
```

Thus the mean nonzero-mode occupation per species is $N/m$, where

$$
N=C I,\qquad
C=2\pi\sum_{n\ge1}\left(n+\frac1{4n}\right)F_n^2
=2\pi\left(\frac{1513}{240}\pi^2+\frac{3383}{45}+\frac72\zeta(3)\right).
$$

This $C$ refers only to occupation. Its value is between 889.72799252366714190151 and 889.72799252366714190152.

To check the sum, the even coefficients at $n=0,2,4,6$ are $2\pi,3\pi/2,3\pi/5,\pi/10$ and all higher even terms vanish by the cosine power expansion. Twice integrating by parts on $[-\pi/2,\pi/2]$ gives the recurrence $(q^2-n^2)J_q=q(q-1)J_{q-2}$ for $`J_q=\int\cos^q u\cos(nu)\,du`$ on that interval and $q=2,4,6$. For odd $n$ this gives

$$
F_n=\frac{(-1)^n9216\sin(n\pi/2)}
{n(4-n^2)(16-n^2)(36-n^2)} .
$$

The summand before $2\pi$ for odd $n$ splits as

$$
\frac4{n^3}+\sum_{d=2,4,6}
\left[
a_d\left(\frac2n-\frac1{n-d}-\frac1{n+d}\right)
+b_d\left(\frac1{(n-d)^2}-\frac1{(n+d)^2}\right)
\right].
$$

The pairs are $(87/32,153/8),(609/100,117/20),(3977/7200,29/120)$. Clearing denominators leaves degree at most 14, checked at 15 distinct odd integers by exact fractions. The shifted sums telescope to $`2\sum_{0<j<d,\; j\text{ odd}}(a_d/j+b_d/j^2)`$. The cube term contributes $7\zeta(3)/2$. An independent tail bound and real-basis quadrature are in [the calculation](check.py).

### What localization costs

Classical coordinate launch energy for the signal, summed over species, is

$$
E=\frac I2\int |F'|^2=2\pi I\sum n^2 F_n^2
=\frac{1512}{25}\pi^3 I .
$$

This uses the original zero velocity. The rescaled momentum shift changes the oscillator energy. Neither quantity here is a gravitationally conserved total energy.

For any zero-velocity real lift with integral $4\pi^2$ and support in an interval of length $\ell$, vanishing at both ends, $E\ge96\pi^4 I/\ell^3$. Indeed $\varphi=x(\ell-x)/2$ on the translated interval gives $\int F=\int F'\varphi'$ and $\int|\varphi'|^2=\ell^3/12$. Cauchy–Schwarz gives the bound, sharp for a scaled parabola in the zero-boundary Sobolev space. With half-circle support it gives $96\pi I$.

There is also a shape-independent conversion at half-circle support. The fraction of $`\|F'\|^2`$ in the first harmonic is at most $1/2$, since any normalized first harmonic has exactly half its squared norm on that interval. Apply Cauchy–Schwarz to $F'$ and its normalized first projection. The occupation per unit launch energy in harmonic $n$ is $1/n+1/(4n^3)$, at most $5/4$ for the first harmonic and $17/32$ for the rest. Hence $N\le57 E/64$ for this class, including sine modes. For this particular pulse $N/E\simeq0.474456$.

## All independent signs

Two coherent states of opposite displacement have overlap $\gamma=\exp(-2N/m)$ by their normalized number expansions. Put $a^2=(1+\gamma)/2$, $b^2=(1-\gamma)/2$, with $a,b$ positive. In the normalized even and odd parity superpositions the alternatives are $(a,\pm b)$. Measuring in the basis $(1,\pm1)/\sqrt2$ gives conditional success $(a+b)^2/2$ for either sign.

This is optimal even against collective measurements on the whole word. For each sign density $\rho_\pm$,

```math
Y=\tfrac12(a+b)\mathrm{diag}(a,b),\qquad
Y-\rho_\pm/2=\tfrac{ab}2
\begin{pmatrix}1&\mp1\\\mp1&1\end{pmatrix}\succeq0 .
```

Tensor products preserve this order for positive factors. Thus $Y^{\otimes m}$ dominates every prior-weighted word state. Taking traces against the corresponding positive measurement effects and summing bounds success by $`(\mathrm{tr}\,Y)^m`$. Product measurement attains this for every word, so the uniform and worst-case optima coincide.

$$
P_{\rm all}(m,N)=
\left(\frac{1+\sqrt{1-\exp(-4N/m)}}2\right)^m .
$$

This strictly decreases in $m$ at fixed positive $N$. For reliability $s>2^{-m}$ the exact threshold is

$$
N_{\min}=-\frac m4\log\big[4s^{1/m}(1-s^{1/m})\big]
=\frac m4\big[\log m-\log(4\log(1/s))\big]+O(1)
$$

for fixed $`0<s<1`$. Hence at large $N$ the largest uncoded count is asymptotic to $4N/\log N$.

| Joint success required | Largest $m$ for $I=1$ | Largest $m$ for $I=2^{24}$ |
|---|---:|---:|
| 90% | 502 | 2,646,587,786 |
| 99% | 387 | 2,406,137,018 |
| 99.9% | 315 | 2,208,444,217 |
| 99.9999% | 200 | 1,770,521,510 |

Arb intervals in [the transcript](results.txt) certify both sides of every integer transition. The larger coupling is an idealized resource comparison.

For a comparison with a restricted receiver, suppose the [local quantum protocol](../Quantum/README.md) can be repeated on separate species with separate pointers, no cross-talk and the same background. At $I=2^{24}$ its single-copy bound is $`\beta=(1/8)^2(165/4)^2\,5/(8\pi I)`$. Replacing $I$ by $I/m$ multiplies the error bound by $m$. The union bound gives total error at most $m^2\beta$, certifying 178 signs at 99% joint success. This is a sufficient count with those detector assumptions. The bound crosses 1% at 179, leaving actual performance there undecided.

## Best possible code with unrestricted species count

Choose $M\ge2$ distinct sign rows $`x_i\in\{-1,1\}^m`$ as a codebook. The corresponding normalized states have Gram matrix

$$
G_{ij}=\exp[-N(1-x_i\cdot x_j/m)] .
$$

The following optimum is over all codes **and** species counts, at fixed $M,N$. Define

$$
\rho=\exp\left[-N\frac{M^2-(M\bmod2)}{M(M-1)}\right].
$$

Then the highest uniform success is

```math
P_*(M,N)=
\frac{\left(\sqrt{1+(M-1)\rho}+(M-1)\sqrt{1-\rho}\right)^2}{M^2}.
```

**Upper bound.** Every sign column has squared column sum at least $M\bmod2$. Summing gives a lower bound on the mean ordered off-diagonal dot product divided by $m$ of $((M\bmod2)-M)/(M(M-1))$. Jensen's inequality gives mean off-diagonal Gram entry at least $\rho$. Put $\mu=M^{-1}\sum_i\psi_i$, $u_i=\psi_i-\mu$ and $`\xi=\|\mu\|^2`$. Thus $\xi\ge[1+(M-1)\rho]/M$.

For measurement effects $E_i$ summing to the identity, split $E_i^{1/2}\psi_i$ into its two parts. The triangle inequality in the direct sum gives

$$
\sqrt P\le \sqrt{\xi/M}+\sqrt{(1-1/M)(1-\xi)}.
$$

Indeed $`\sum_i\|E_i^{1/2}\mu\|^2=\xi`$. For each $i$, the vectors $E_i^{1/2}u_j$ sum to zero over $j$. Cauchy–Schwarz bounds the squared norm of term $i$ by $M-1$ times the sum over the others, hence by $(1-1/M)$ times the sum over all terms. Sum over $i$ using $`\sum_j\|u_j\|^2=M(1-\xi)`$. The right side decreases for $\xi\ge1/M$ by differentiation. Substitution proves the bound.

**Attainment.** Use every sign column with exactly $\lfloor M/2\rfloor$ positive entries once. All column sums have minimum magnitude and all off-diagonal inner products agree by symmetry. The Gram eigenvalues are $1+(M-1)\rho$ once and $1-\rho$ with multiplicity $M-1$. In an orthonormal basis the states can be represented by the columns of $\sqrt G$, since this preserves their Gram matrix. Measuring in that basis gives success $`(\mathrm{tr}\,\sqrt G/M)^2`$ for each label by permutation symmetry, exactly the bound. For $M=2^b$ it suffices to take the $M-1$ nonconstant binary characters as columns, with entry $(-1)^{x\cdot y}$ for binary row $x$ and nonzero binary column $y$. Distinct rows have dot product $-1$.

**Consequence.** As $M\to\infty$ the sharp limit is $1-e^{-N}$. A reliability above it permits only finitely many letters regardless of the species count. At or below it, arbitrarily many letters are possible. For a particularly simple construction use **all** $M$ binary character columns, including the constant column. The normalized character transform on species is orthogonal. Applied at each frequency, it routes all signal to the species indexed by the chosen row. Counting excitations identifies that row unless the entire signal is vacuum. Guess uniformly on vacuum and success is

$$
1-e^{-N}+e^{-N}/M .
$$

Even 99% success therefore allows unbounded label counts when $I\ge\log(100)/C\simeq0.00517593042445$ and species are free. This consumes a growing bank of distinct modes and an appropriate receiver. Label count $M$ means $\log_2 M$ bits.

## How fast can the reliable alphabet grow?

There is a sharper result for a fixed **number** of species before taking a limit. Let $P_{\rm code}(m,M,N)$ optimize uniform success over the allowed subsets of $M\le2^m$ sign rows and measurements. Set

```math
p=(1-e^{-2N/m})/2,\quad J\sim\mathrm{Binomial}(m,p),\quad
d_j=\binom mj,\quad D_{<k}=\sum_{j<k}d_j .
```

For integers $1\le k\le m/2$,

```math
\Pr(k\le J\le m-k)\left(1-\frac{M-1}{d_k}\right)
\le P_{\rm code}
\le \left(\sqrt{D_{<k}/M}+\sqrt{\Pr(J\ge k)}\right)^2 .
```

The bounds may be clipped to $[0,1]$.

**Proof.** Expand each tensor product in the two parity basis vectors per species. The subset $S$ of species with odd parity has amplitude $a^{m-|S|}b^{|S|}\prod_{i\in S}x_i$. The squared weight in sector $|S|=j$ is precisely $\Pr(J=j)$ for every codeword. The span below $k$ has dimension at most $`D_{<k}`$. Split each state into low and high components and use the direct-sum triangle inequality as above. The low component projector of each unnormalized vector is bounded by the whole low-space projector, giving at most its trace divided by $M$. On high components each effect is at most identity, giving the second term.

For the lower bound, choose $M$ rows uniformly without replacement. Measure $j$ first. The normalized sector states are vectors of $d_j$ binary characters divided by $\sqrt{d_j}$. Distinct characters are orthogonal over the cube by sign cancellation. For two independent rows their expected squared inner product is $1/d_j$. Removing identical pairs changes this to $(2^m/d_j-1)/(2^m-1)\le1/d_j$.

For a given sector Gram matrix $G$ use the square-root measurement. Even when $G$ is singular, the representation by columns of $\sqrt G$ is an isometry on the state span. Compressing basis projections to the image gives valid effects. The conditional error is

```math
\frac1M\sum_{i\ne h}|(\sqrt G)_{ih}|^2
\le\frac1M\|\sqrt G-\mathbf1\|_F^2
\le\frac1M\|G-\mathbf1\|_F^2 ,
```

where $\mathbf1$ denotes the identity and the last step holds eigenvalue by eigenvalue. Its expectation is at most $(M-1)/d_j$. In the central range $d_j\ge d_k$. Averaging over all sectors and then codebooks guarantees a **single** code reaching the lower bound.

**Exact growth exponent.** For fixed $N$ write $Q_k=\Pr(\mathrm{Poisson}(N)\ge k)$. As $m\to\infty$, $mp\to N$ and the binomial probabilities at each fixed index tend to the Poisson probabilities. The upper tail above $m-k$ vanishes by bounded mean. For fixed integer $k\ge1$, whenever $M/m^{k-1}\to\infty$ and $M/m^k\to0$, the optimal success therefore tends to exactly $Q_k$.

More generally let $M_s(m)$ be the largest uniform code at success at least $s$. If $`Q_{k+1}<s<Q_k`$ then

$$
M_s(m)=\Theta(m^k),\qquad
\log_2 M_s(m)=k\log_2 m+O(1).
$$

For the lower bound take a sufficiently small fixed multiple of $d_k$ in the existence bound. For the upper bound apply the converse with cutoff $k+1$ and rearrange using the strict gap in square roots. For $k=0$ the single-letter code and the same upper argument suffice. The exponent is also exact for worst-case success. Take a code reaching a slightly higher uniform success $s'$ in the same strict interval. At least a fraction $(s'-s)/(1-s)$ of labels have conditional success at least $s$. Keep those labels and reassign the other outcomes arbitrarily. The upper bound already applies to the worst case.

Strict inequalities matter. This argument does not specify the transition constants at equality or the exact best finite code for every $m$.

| Fixed total mean $N$ | Growth exponent at 99% |
|---|---:|
| 1 | 0 |
| 5 | 1 |
| 10 | 3 |
| 20 | 10 |
| $C$ | 821 |
| $2^{24} C$ | 14,926,874,487 |

These are limits as $m$ grows **at fixed $N$**. The very large exponents need correspondingly extreme asymptotic regimes. Always $M\le2^m$. The last row uses a Poisson recurrence started more than ten standard deviations below the mean. For $X\sim\mathrm{Poisson}(N)$ and $a>0$, $\Pr(X\le N-a)\le e^{-a^2/(2N)}$ follows by applying Markov to $e^{-aX/N}$ and $e^{-u}\le1-u+u^2/2$ for $u\ge0$. The omitted mass is at most $e^{-50}$. [Arb enclosures](results.txt) separate the two adjacent tails from 99%.

## What could be checked

An optical analogue can compare equal-amplitude coherent sign patterns at calibrated total mean occupation, with the same phase and spatial profile. At $N=5$, $m=16$ the character transform and number detection give $`1-(15/16)e^{-5}=99.3683\ldots\%`$ success for 16 labels, while the most general global measurement for all 65,536 raw sign patterns at those settings reaches only $`27.4335\%`$ (rounded). The gain comes from encoding four bits instead of sixteen. For identical pure attenuation into vacuum with transmission $\eta$, replace $N$ by $\eta N$ at the receiver. A reproducible excess over the global bound after accounting for uncertainty would challenge the stated signal, prior, noise or measurement model. Low realized success would also be compatible with receiver inefficiency. No such experiment is reported here.

These are conditional predictions of coherent-state quantum mechanics. The energy, vacuum stress, reference standards, controllable species mixings, and detector resources of a full quantum gravitational apparatus are outside this calculation. In particular classical stress equality does not establish quantum backreaction equality across different field contents.

## Replay and scope of verification

Run `python check.py` with NumPy and python-flint. [The script](check.py) uses exact fractions and 240-bit Arb for the constant, count thresholds and tail comparisons. Quadrature, matrix diagonalization and small-code checks are separate floating-point cross-checks. [Saved numerical output](results.txt) records both.

Run `lean -j4 -DwarningAsError=true Letters.lean` with Lean 4.37.0-rc2 and matching Mathlib on the search path. [The Lean file](Letters.lean) checks 13 scalar steps, including the dual quadratic inequality, threshold inversion, harmonic bounds, centered estimate, monotonicity and eigenvalue error inequality. [The axiom transcript](Lean-log.txt) reports their dependencies. The field quantization, operator and code arguments and asymptotic limits are mathematical arguments in this note, outside those formal checks.
