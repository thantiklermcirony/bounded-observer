# A short quiet run can set the error exponent

**Daniel John Murray · Bounded Observer R441 · Written theorem for review**

[Guide](README.md) · [Construction and access model](Main.md) · [Exact process](../Draft-R438/Process.md)

Let $m_N$ be total device dimension for horizon $N$. Let $\epsilon_N$ be its worst trace distance on the **full flagged user state** over all allowed users and prefixes through $N$. In particular, a user can store every quiet output and supply fresh purifications on the allowed input space $S$. The private launch is pure, with no unobserved discards. Warning retention is exact. Logs are base two.

For the $q\ge1$ independent quiet maps $K_i:S\to A$, put

```math
D=I-\sum_i K_i^\dagger K_i,\qquad
(\sigma_\rho)_{ij}=\mathrm{Tr}(K_i\rho K_j^\dagger).
```

The trace of $\sigma_\rho$ includes the probability of quiet. Let $`H_*`$ be the largest entropy of $\sigma_\rho$ over inputs supported on $\ker D$, or zero if that space is empty. Write

```math
a=(1+t)^{-1},\qquad
F(t)=\max_\rho(1+t)\log\mathrm{Tr}\,\sigma_\rho^a,\qquad
G(t)=\max(0,F(t)).
```

**Claim.** If $`H_*<R<\log q`$ and $\limsup_N N^{-1}\log m_N\le R$, then

```math
\limsup_N -N^{-1}\log\epsilon_N
\ \le\ \mathcal E(R)=\max_{t>0}\{tR-G(t)\}.
```

The [construction](Main.md) attains this exponent with polynomial overhead. The converse uses one repeated preparation and one readout. It allows the user to choose the prefix and readout for the proposed device.

## Why the prefix matters

Suppose a one-dimensional input gives two orthogonal quiet alternatives of equal weight $p/2$, with $`0<p<1`$. The quiet state after $n$ calls is uniform on $2^n$ labels with total mass $p^n$. A simulator of dimension $m_N$ can occupy at most $m_N$ of these dimensions on the quiet branch, as proved below. Hence

```math
\epsilon_N\ge p^n(1-m_N/2^n)_+.
```

Here $F(t)=t+\log p$. For $`0<R<1`$ the sharp exponent is $R\log(1/p)$. Looking only at survival to the last tick gives mass $p^N$. A prefix just longer than $RN$ ticks gives the stronger obstruction.

## Optimize the spectrum

The possible environment matrices form a compact convex set. It contains a positive definite matrix $\sigma_0\ge cI$ for $c>0$, by taking the maximally mixed input on $S$ and using Kraus independence. For $t>0$ the maximizing **matrix** $`\sigma_*`$ is unique. Indeed $`\mathrm{Tr}\,\sigma^a`$ is strictly concave. Diagonalize the midpoint of two matrices and apply scalar concavity first to their diagonal entries and then to the spectral mixtures giving those entries. Equality requires identical diagonals and every basis vector to be an eigenvector of both matrices. Also $`\sigma_*`$ has full rank. Mixing a singular candidate with fraction $u$ of $\sigma_0$ loses at most $O(u)$ on its positive eigenvalues and gains at least $(uc)^a$ on a zero eigenvalue, by ordered eigenvalue monotonicity.

For fixed nonzero spectrum $s=(s_i)$ define
$$
f_s(t)=(1+t)\log\sum_i s_i^a,\qquad
\tau_i=\frac{s_i^a}{\sum_j s_j^a}.
$$
Direct differentiation gives $f_s'(t)=H(\tau)$, with zero entries omitted. At a positive $t$, maximizing matrices at nearby parameters converge to the unique maximizer by compactness and continuity of the power sum. Bounding the difference quotient using the two endpoint maximizers therefore gives $F'(t)=H(\tau)$ for the spectrum of $`\sigma_*`$. The maximizing input need not be unique.

At zero $G(0)=0$. If the maximum quiet probability is below one then $G$ vanishes near zero. Otherwise the maximizing inputs at zero are exactly those supported on $\ker D$. The same difference quotient bound gives $`G'(0+)=H_*`$ by taking a largest-entropy maximizer for the lower bound and a convergent subsequence of nearby maximizers for the upper bound. The fixed-spectrum derivative is continuous even at zero eigenvalues when the trace stays bounded away from zero.

Finally $F(t)/t\to\log q$ by using $\sigma_0$ below and $\sum_i s_i^a\le q$ above. Thus $tR-G(t)$ has a positive maximum at a finite $t>0$. Fix such a $t$ and its spectrum $s$. We cannot have $F(t)<0$ since the objective would be locally increasing. If $F(t)>0$, stationarity gives $H(\tau)=R$ and we take $\lambda=1$. If $F(t)=0$, the right derivative of $G$ gives $H(\tau)\ge R$ and we take $\lambda=R/H(\tau)$. In both cases
$$
\lambda H(\tau)=R,\qquad
\lambda D_{\rm rel}(\tau\Vert s)=tR-G(t),\qquad
D_{\rm rel}(v\Vert s)=\sum_i v_i\log(v_i/s_i).
$$
Indeed $D_{\rm rel}(\tau\Vert s)=tH(\tau)-F(t)$. Normalizing $s$ here would lose the survival cost.

## Count the dimensions a device cannot occupy

Fix any input with positive environment spectrum $s$. On each of $n\le N$ calls supply half of a fresh purification of that input, retaining the reference and all quiet outputs. The ideal all-quiet state has nonzero eigenvalues $\prod_{j=1}^n s_{i_j}$ by the Schmidt decomposition of one quiet dilation and independence. The simulator's all-quiet joint vector remains pure after the specified projective flags. Its external state has rank at most $m_N$ after tracing the private system.

For a frequency vector $v$ of denominator $n$, the strings with these counts span a subspace of dimension $L=n!/\prod_i(nv_i)!$ on which the ideal state acts by the scalar $2^{-n[H(v)+D_{\rm rel}(v\Vert s)]}$. Test for all quiet and project onto the part of this subspace orthogonal to the simulator's support. This intersection has dimension at least $`(L-m_N)_+`$. The simulator assigns it zero probability, so the difference in test probabilities gives

```math
\epsilon_N\ \ge\ (L-m_N)_+\,2^{-n[H(v)+D_{\rm rel}(v\Vert s)]}
```

using the full flagged state. No conditioning penalty or square root enters.

Take $n=\lfloor bN\rfloor$ with $`0<b\le1`$ and round counts so $v\to w$. If $bH(w)>R$, then $\log L=nH(v)+O(q\log(n+1))$ by the factorial estimate, so $m_N/L\to0$. Consequently
$$
\limsup_N -N^{-1}\log\epsilon_N\le bD_{\rm rel}(w\Vert s).
$$
For the optimizing spectrum, if $\lambda<1$ let $b$ decrease to $\lambda$ from above with $w=\tau$. If $\lambda=1$, take $b=1$ and mix $\tau$ with a vanishing positive fraction of the uniform distribution. This increases entropy strictly since $H(\tau)=R<\log q$. Full support of $s$ gives continuity of the cost. These limits prove the claim even with subexponential dimension overhead.

## Boundaries

For $R\ge\log q$ the exact construction fits the asymptotic rate, including $q=1$. For $`0\le R\le H_*<\log q`$ the optimal exponent is zero. If $\ker D$ is empty this case has $R=0$, so take $s$ from $\sigma_0$, $w$ uniform and $b\downarrow0$. Otherwise let $`s^*`$ maximize entropy on safe inputs. Mix its matrix with fraction $u$ of $\sigma_0$ to get ordered eigenvalues $`s_i\ge(1-u)s_i^*+uc`$. Take $b=1$ and $`w_i=(1-u)s_i^*+u/q`$. Then $H(w)>R$ and the log-sum inequality gives $D_{\rm rel}(w\Vert s)\le u\log(1/(qc))\to0$. When $`H_*=\log q`$, the safe uniform spectrum itself works for every $R<\log q$.
