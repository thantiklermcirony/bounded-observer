# A finite clock launched at one site

**R249 · Analytical proof for review**

[Apparatus](Apparatus.md) · [Deadline law](Deadline.md) · [Matrix checks](clock.py) · [Finite certificate](Finite.md) · [Formal scope](Checks.md)

The readout problem needs a high probability of being anywhere past a particular edge for an interval of times. That is weaker than exact transfer to the last site at one instant. It allows an explicit front estimate with a single-site launch.

## 1 · Clock and claim

Work on $0,\ldots,M$ with position operator $X$. Remove the constant energy and rephase alternate positions so the Hamiltonian $J$ has positive off-diagonal entries $g_j\le1$ and zero diagonal. Launch at position zero. Set $p_j(t)=|\psi_j(t)|^2$ for $\psi(t)=e^{-itJ}|0\rangle$. The symbol $X$ in probabilities denotes the position measurement. Units are $\hbar=1$ and bulk hopping one.

**Theorem.** For $L\ge8$ put

```math
 M=4L,\qquad a=L^{-1/3},\qquad
 g_0=a,\quad g_1=\sqrt a,\quad g_j=1\quad(2\le j<M).
```

For every inspection time $`L/2<t\le L`$,

```math
 \Pr_t(X<L)\ \le\ \min\left(1,\frac{150 L^{1/3}}{2t-L}\right).
```

Thus any margin above $L/2$ growing faster than $L^{1/3}$ makes the failure probability tend to zero, uniformly until time $L$. The constant is deliberately conservative. The bound concerns one inspection at any chosen time. It does not refer to a monitored trajectory. [Finite calculations](Finite.md) use tighter direct bounds and another choice of the two entrance couplings.

## 2 · Nothing appreciable can arrive much earlier

For any such path with $0\le g_j\le1$ and $\theta>0$,

$$
 \Pr_t(X\ge m)\le\exp[-\theta m+4t\sinh(\theta/2)] .
$$

Indeed differentiating $F=\sum_j e^{\theta j}p_j$ produces edge currents bounded by $2g_j(e^{\theta(j+1)}-e^{\theta j})|\psi_j\psi_{j+1}|$. With $b_j=e^{\theta j/2}|\psi_j|$, the sum is at most $4\sinh(\theta/2)\sum b_j b_{j+1}\le4\sinh(\theta/2)F$. Integrate from $F(0)=1$ and use Markov's inequality. The same proof works for adjacent blocks of norm at most one, with any within-layer self-adjoint generators.

For $0\le\theta\le1$ the power series gives $4\sinh(\theta/2)\le2\theta+\theta^3/10$ (sum the positive coefficients at one). If $m=2t+d$ with $`0<d\le t`$, choose $\theta=\sqrt{d/t}$ to obtain an exponent at most $-0.9 d^{3/2}/\sqrt t$. For $d\ge t$ take $\theta=1$. Thus an advance over $2t$ by much more than $t^{1/3}$ has vanishing probability.

For our finite path, $p_M(s)\le e^{-3L}$ for $0\le s\le L$, using $\theta=2$ at $M=4L$. Also, taking $\theta=L^{-1/3}$ and integrating the tail above $2t$ gives

```math
 \mathbb E_t(X-2t)_+\le e^{0.1}L^{1/3},\qquad
 \mathbb E_t(X^2-4t^2)_+\le12 L^{4/3}.
```

The last inequality uses $X+2t\le6L$.

## 3 · How long does the launch stay near the entrance?

Write $A|j\rangle=g_j|j+1\rangle$, with $g_M=g_{-1}=0$. Then $J=A+A^\dagger$ and $V=i[J,X]=i(A^\dagger-A)$, with $`\|V\|\le2`$. The identities

$$
 i[J,V]=2(A^\dagger A-AA^\dagger),\qquad
 V^2=2(A^\dagger A+AA^\dagger)-J^2
$$

give the first two moment accelerations. Since $\langle J^2\rangle=a^2$ at all times they are

$$
 \frac{d^2}{dt^2}\langle X\rangle =
 2[a^2p_0+(a-a^2)p_1+(1-a)p_2-p_M],
$$

$$
 \frac{d^2}{dt^2}\langle X^2\rangle =
 8-2a^2-(8-4a^2)p_0-8(1-a)p_1+
 4(1-a)p_2-4(M+1)p_M .
$$

In particular the far endpoint term cannot be dropped with a favorable sign. For direct verification, the second derivative is $2V^2+X i[J,V]+i[J,V] X$. The [matrix calculation](clock.txt) compares both commutators with these formulas on seven finite paths.

Put $`I_j=\int_0^t p_j(s)\,ds`$. The initial velocity is zero. Integrating the first acceleration and using the endpoint estimate gives

$$
 a^2I_0+(a-a^2)I_1+(1-a)I_2\le1+t e^{-3L}\le2 .
$$

Hence $a I_1\le4$ and $I_2\le4$. A direct bound on $I_0$ from this inequality alone would be too large. Differentiate $\mathrm{Im}(\bar\psi_0\psi_1)$ to obtain $`a(p_1-p_0)-\sqrt a\,\mathrm{Re}(\bar\psi_0\psi_2)`$. Its initial value is zero and its absolute value never exceeds one half. Therefore

$$
 a I_0\le a I_1+\sqrt{a I_0 I_2}+\tfrac12
 \le a I_1+\tfrac12(a I_0+I_2)+\tfrac12 .
$$

This gives $I_0+I_1\le17/a$. The coherence between the first two sites is what improves the estimate. [Lean](Record.lean) checks this scalar implication in entrance_residence.

## 4 · From moments to a reading window

Integrating the second acceleration twice and using zero initial moment and derivative yields

$$
 \langle X^2\rangle_t\ge4t^2-a^2t^2-136t/a-2(M+1)t^2 e^{-3L}.
$$

The final term in magnitude is at most $L^{4/3}$ for $L\ge8$ and $t\le L$. Consequently $4t^2-\langle X^2\rangle_t\le138 L^{4/3}$. Combine this with the overshoot estimate to obtain

```math
 (4t^2-L^2)\Pr_t(X<L)
 \le \mathbb E_t(4t^2-X^2)_+\le150 L^{4/3}.
```

Finally $4t^2-L^2\ge L(2t-L)$. This proves the theorem. The constants apply to the exact finite path before the chosen cutoff, with no infinite-line substitution or rotating-wave approximation.

## 5 · A separate clock with an exact return

If return matters more than the earliest arrival, choose $M=2L$, $C=(M+1)/2$ and

$$
 g_j=\sqrt{(j+1)(M-j)}/C .
$$

These strengths are at most one. In the symmetric subspace of $M$ two-state systems the generator is the sum of the bit flips divided by $C$. In the basis of normalized equal sums at fixed occupation $j$, counting the possible flips gives precisely these adjacent entries. Starting from all zero, evolution is a product of identical rotations, so the position has the binomial law with $M$ trials and parameter $\sin^2(t/C)$.

For $\pi C/3\le t\le2\pi C/3$ the chance of missing the write edge is at most the lower binomial tail at parameter $3/4$. At $L=577$ it is below $10^{-70}$ by [integer summation](resources.py). This is **only the clock's** miss probability. The port can still fail. At $t=\pi C$ the entire uninspected machine returns to its initial state up to phase, including the qubit and its correlations. The destination is blank again. A persistent exported record changes the system and is outside this return statement.

The quick clock in sections 1–4 and this exactly returning clock are alternatives. No single choice here is claimed to attain both performances. A finite unitary machine cannot keep a record perfectly forever after starting blank. In finite dimension each output probability is real analytic in time, so exact constancy on a nonempty open interval implies constancy at all times. Recurrence also limits approximate storage on an unbounded interval.

## 6 · Precedents and scope

The history construction goes back to Feynman and Peres. [Kay's review, page 17](https://arxiv.org/pdf/0903.4274#page=17) describes the gate-weighted hopping rule. [De Falco and Tamascelli](https://arxiv.org/abs/quant-ph/0504024) analyze clock dispersion and additional storage. [Caha, Landau and Nagaj](https://arxiv.org/abs/1712.07395) study clocks with idle time and pulse shaping. The second clock is a standard spin rotation, related to [Christandl et al.](https://arxiv.org/abs/quant-ph/0309131). [Yung's perfect-transfer limit](https://arxiv.org/abs/quant-ph/0603179) assumes exact endpoint transfer. The fast clock instead uses a whole region after the write.

The entrance exponents $-1/3,-1/6$ have direct precedent in [Apollaro et al.](https://arxiv.org/abs/1203.5516), who optimize two pairs of bonds for ballistic transfer. Here we use a single tuned entrance with a uniform remainder and prove a finite uniform bound on occupancy beyond the write. We make no claim of priority. The argument takes a continuous time parameter, a prepared source and static strengths as inputs.