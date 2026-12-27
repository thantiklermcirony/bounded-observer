[Reading edition](../README.md) · [R304 overview](../R304.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R304/Latch.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R304/index.html)

# How long can a closed device keep a new answer?

Daniel John Murray · R304 · 27 December 2026 UTC

[Guide](README.md) · [Rational check](../../../papers/relay-2026-12-28/Inside-R304/latch.py) · [Results](../../../papers/relay-2026-12-28/Inside-R304/latch.txt)

Start with a blank register. Ask for a correct record with probability at least $1-\epsilon$ at **every** inspection time from $a$ to $b$, under one time-independent finite Hamiltonian. The reader has no need to know the exact inspection time. Write $\Omega$ for **half** the occupied energy range divided by $\hbar$.

For arbitrarily long finite windows the sharp limiting cost in $\Omega a$ is

$$
 \boxed{\quad \mathrm{arcosh}(1/\sqrt\epsilon)
 \quad\text{or}\quad
 \sqrt{\mathrm{arcosh}^2(1/\sqrt\epsilon)+\pi^2/4}
 \quad}
$$

according as the same error is allowed at $a$ or the answer must be **certain** at $a$. A larger device may be required for each longer window. No one finite device does this forever.

For one per cent error and $b/a=10{,}000$ the following already hold. The [calculation](../../../papers/relay-2026-12-28/Inside-R304/latch.py) certifies the inequalities using rational arithmetic.

| Requirement at $a$ | Lower bound on $\Omega a$ | Achievable below | Levels sufficient per input label |
|---|---:|---:|---:|
| 99% | 2.99250 | 2.99330 | 9,531 |
| 100% | 3.37960 | 3.38040 | 10,766 |

These are widths for recording a label with freely designed couplings. Additional computational, spatial or control constraints may increase the cost. The lower bound applies without a clock lattice.

## 1. What counts as a record

A fixed success effect $0\le P\le I$ has expectation zero at launch. For a given input the success probability is at least $1-m^2$ on $[a,b]$, with $m=\sqrt\epsilon\in(0,1)$. At the first allowed time $a$ require the possibly smaller error $m^2\cos^2\beta$, with $0\le\beta\le\pi/2$. Each statement is about a single final inspection under undisturbed evolution. Intermediate measurements, renewed preparations or exported copies change this experiment.

Purify the launch state, leaving any reference stationary. Remove the center energy and measure time in units of $a$. The survival amplitude is

$$
 f(t)=\sum_k p_k e^{-i x_k t},\qquad |x_k|\le B=\Omega a,\qquad
 \sum_k p_k=1,\quad p_k\ge0 .
$$

The success effect kills the initial vector. Thus $I-P$ on the purified space dominates its rank-one projector. With $R=b/a$ we obtain

$$
 |f(1)|\le m\cos\beta,\qquad |f(t)|\le m\quad (1\le t\le R).
$$

Conversely any such finite distribution realizes a blank-to-written flag by starting in the vector with components $\sqrt{p_k}$ and marking its orthogonal complement as written. For different orthogonal classical inputs take disjoint copies, one per label. Keep the launch vectors in one blank sector and mark the complementary sectors by their respective answers. A static change of basis can identify these with prescribed orthogonal register sectors if the dimensions fit. This example does not erase the source or implement a specified sequence of gates.

## 2. An inequality for any finite horizon

Use any upper bound $B$ on the scaled half-width. Necessarily $B\ge\beta$, since for $B<\beta$ the real part at one would be at least $\cos B>m\cos\beta$. Put

$$
 Y=\sqrt{B^2-\beta^2},\qquad
 N\pi\le\sqrt{B^2(R^2-1)+\beta^2},\quad N\ge1 .
$$

Every such integer $N$ gives the necessary condition

$$
 \boxed{\displaystyle
 1\le m\cosh Y+
 (1-m)\frac{2\sinh Y}{Y}
 \frac{B^2}{N\big(\pi^2-\beta^2/(N+1)^2\big)} .}
$$

At $Y=0$ use $\sinh Y/Y=1$. Testing a proposed upper budget rules out **all** smaller widths when the right side is strictly below one. For other inputs an extra speed bound $B\ge\arccos(m\cos\beta)$ follows from the same real-part test.

**Proof.** Form the even entire function

$$
 H(z)=\sum_k p_k\cos\left(\frac{x_k}{B}\sqrt{z^2+Y^2}\right).
$$

The cosine series removes the square-root ambiguity. The imaginary part of the square root has magnitude at most $`|\mathrm{Im}\, z|`$, by $|z^2+Y^2|\le|z|^2+Y^2$. Therefore $`|H(z)|\le e^{|\mathrm{Im}\,z|}`$. We have $H(iY)=1$, $`H(\beta)=\mathrm{Re}\, f(1)`$, and $H(n\pi)$ samples the real part at times $\sqrt{n^2\pi^2+Y^2}/B$. Their absolute values are at most $m$ for $1\le n\le N$ and at most one thereafter.

For any even entire function with the same growth bound up to a constant,

$$
 \frac{z H(z)}{\sin z}
 =H(0)+2\sum_{n\ge1}(-1)^n\frac{z^2 H(n\pi)}{z^2-n^2\pi^2}.
$$

Indeed integrate $H(w)/((w^2-z^2)\sin w)$ around centered squares of half-side $(k+1/2)\pi$. The quotient $H(w)/\sin w$ stays bounded there, so the integral tends to zero. Summing the residues at $\pm z$ and the integer multiples of $\pi$ gives the formula, with limits at zero.

Subtract the formula at $\beta$ from that at $iY$. The result is

$$
 H(iY)=\frac{\sinh Y}{Y}
 \left[\frac{\beta H(\beta)}{\sin\beta}+
 2\sum_{n\ge1}(-1)^n c_n H(n\pi)\right],\qquad
 c_n=\frac{Y^2}{n^2\pi^2+Y^2}+\frac{\beta^2}{n^2\pi^2-\beta^2}.
$$

All $c_n$ are positive. Replacing $H$ on the right by $m\cos z$ gives exactly $m\cosh Y$. The original samples through $N$ can only reduce that value. The rest add at most $2(1-m)(\sinh Y/Y)\sum_{n>N}c_n$. Bound each $c_n$ by $B^2/[n^2(\pi^2-\beta^2/(N+1)^2)]$ on the tail and use $\sum_{n>N}n^{-2}\le1/N$. This proves the displayed inequality.

## 3. The sharp long-window limit

As $R$ grows, testing any fixed budget $B$ and taking $N$ to infinity gives $1\le m\cosh Y$. Hence the limiting lower bound is

```math
 B_*=\sqrt{L^2+\beta^2},\qquad L=\mathrm{arcosh}(1/m).
```

For a matching **finite** device at any $R>1$, take an integer $`n>B_*(R+1)/\pi`$ and use

```math
 B_n=n\arccos\!\left(\frac{\cos(\beta/n)}{\cosh(L/n)}\right),\qquad
 f_n(t)=m T_n\!\left(\cosh(L/n)\cos(B_n t/n)\right),
```

where $T_n(\cos u)=\cos(nu)$. Then $f_n(0)=1$ and $f_n(1)=m\cos\beta$. Also $`B_n\le B_*`$. Indeed integrating $\tan u\ge u$ gives $`\log\cos(B_*/n)-\log\cos(\beta/n)\le-L^2/(2n^2)`$, and $\log\cosh(L/n)\le L^2/(2n^2)$. For $1\le t\le R$, the cosine angle stays between $B_n/n$ and $\pi-B_n/n$. The argument of $T_n$ therefore remains in $[-1,1]$, giving $|f_n(t)|\le m$.

To see that these amplitudes are physical, expand $T_n((1+d)x)$ in powers of $d=\cosh(L/n)-1\ge0$ at $x=\cos u$. Each derivative has nonnegative cosine coefficients because differentiating $T_j$ gives $j\sin(ju)/\sin u$, a sum of exponentials with nonnegative coefficients. Iterating and multiplying by powers of $\cos u$ preserves this property. Only frequencies $-n,-n+2,\ldots,n$ occur by degree and parity. The weights sum to one at launch. This gives at most $n+1$ levels within the stated budget.

**Rigidity of the limit.** Center the occupied band and consider any sequence attaining $`B_*`$ in the limit as $R\to\infty$. Its scaled spectral measures converge weakly to the same probability law, with characteristic function

```math
 f_*(t)=m\cos\sqrt{B_*^2t^2-L^2}.
```

Indeed any weak limit exists along a subsequence by compact support and obeys the bounds at every fixed $t\ge1$. Equality in the positive sum above forces $H(\beta)=m\cos\beta$ and $H(n\pi)=(-1)^n m$ for all $n\ge1$. The interpolation formula then forces $H=m\cos$ everywhere, since the difference has all nonzero samples zero and its value at $\beta$ fixes the remaining constant. The imaginary part of the characteristic function on the real axis vanishes at all these samples as their real parts saturate the modulus bounds. Apply the same interpolation to its odd sine integral divided by time and composed with $`t=\sqrt{z^2+L^2}/B_*`$. This is even entire with the required growth by $`\sin u/u=\int_0^1\cos(su)\,ds`$. It vanishes identically. The real and imaginary parts thus determine the stated law by uniqueness of characteristic functions.

In particular the limiting law puts weight $m/2$ at **each band edge**. Its characteristic function differs from $`m\cos(B_*t)`$ by $O(1/t)$ at large positive $t$. Average against either edge phase from zero to a growing time and use bounded convergence to extract the corresponding atom. These masses describe a limit of designs and need not occur as identical discrete weights at finite $R$.

## 4. How much room must the answer occupy?

A separate bound applies to a register with orthogonal answer sectors $P_x$ and a common blank sector. Suppose label $x$ starts uniformly mixed on a rank-$`r_x`$ subspace $Q_x$ of the blank, with different initial subspaces orthogonal. The stated success guarantee holds for that mixture. Let $M=\lfloor b/a\rfloor$. Then

```math
 \mathrm{rank}\,P_x\ \ge\
 \left\lceil\frac{r_x M(1-\epsilon)^2}{1+(M-1)\epsilon}\right\rceil .
```

Write $Q_j=U(ja)Q_x U(ja)^\dagger$ for $1\le j\le M$. For $`j<k`$, $\mathrm{Tr}(Q_j Q_k)=\mathrm{Tr}(Q_x Q_{k-j})\le r_x\epsilon$ since $Q_x\le I-P_x$. Consequently $S=\sum_j Q_j$ has $`\mathrm{Tr}\,S^2\le r_x M(1+(M-1)\epsilon)`$ while $\mathrm{Tr}(P_x S)\ge r_x M(1-\epsilon)$. Trace Cauchy–Schwarz proves the bound.

In the table's example, each distinct label needs at least 98 orthogonal states in its answer sector even for pure launches. If 1,024 histories must remain separately readable, counting the blank gives at least **101,376 states** in the closed device. This is conditional on retaining every history. A protocol that supplies freshly blank registers and removes previous records spends a resource outside the single closed device. A stream whose only task is to report its latest answer need not store all histories.

Exact success on any open interval is impossible from a genuine blank by analyticity. For any fixed finite set of frequencies, arbitrarily late simultaneous returns of the relative phases near identity also forbid permanent success with any error below one. To see this, cover the phase torus by small boxes. An infinite sequence of integer-time visits shares one box and arbitrarily large differences give the returns. The limit in section 3 allows the device to change with the horizon.

## 5. Scope and prior work

The earlier programme study *Inside-Learner, Clock*, sections 4–5 and *Dimension*, gives a Chebyshev construction on a grid, launch bounds and logarithmic level growth for fixed precision with additional width budget. R64 addresses returning degrees of freedom, R293 and R294 use timed clock readings, and R300 asks for a later choice of question. The present criterion fixes the readout and allows the inspection time to vary continuously. The construction uses the [Dolph–Chebyshev window](https://doi.org/10.1109/JRPROC.1946.225956). [Chen and Wong, equations 12–13 and discussion](https://arxiv.org/pdf/2612.33926#page=3) analyze revival suppression, including a spectral-width exponent and a first-zero grid design. The argument here compares an arbitrary occupied spectrum with that construction at fixed accuracy, distinguishes the error at the first allowed instant and identifies the long-window limiting law. No priority or experimental claim is made.
