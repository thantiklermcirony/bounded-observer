# When the examiner can do more

**Daniel John Murray · Bounded Observer R447 · Written bounds for review**

[Fixed budget](Main.md) · [Unlimited interventions](../Draft-R446/Main.md) · [Rotating examiner](../Draft-R446/Witness.md)

Use the no-warning model and **scheduled** controls of the main theorem. Take $p_N=(1-e^{-2\lambda/N})/2$ with $\lambda>0$. Let $A_N\ge0$ bound total control cost. For $0<\epsilon<1$ choose $k$ by

```math
 T_k<\epsilon<T_{k-1},\qquad
 T_i=1-e^{-\lambda}\sum_{j=0}^i\lambda^j/j!,\qquad T_{-1}=1.
```

The strict gaps exclude the critical tolerances here. At sufficiently large $N$ there are constants $c,C>0$ depending only on $\epsilon,\lambda$ such that the optimal worst-case pure private dimension for error $\epsilon$ obeys
$$
 c\min(N,1+A_N)^k\le m_N\le C\min(N,(1+A_N)^4)^k.
$$
For bounded cost this gives a bounded dimension. For cost proportional to $N$ it recovers degree $k$. For unbounded intermediate cost and $k>0$ the lower bound forces growth, and the exact power generally remains open.

## Lower bound by grouping visits

For $k=0$ or bounded $A_N$ the constant lower bound is automatic. For large $M=\min(N,\lfloor A_N/2\rfloor)$ partition the $N$ visits into $M$ consecutive groups whose lengths $n_j$ differ by at most one. Use the [R446 permutation](../Draft-R446/Witness.md) at the start of each group and identity at all other visits. The cost is at most $2M$. Laboratory storage is a qubit and $\max(2M,M^k)$ labels. The control schedule is prescribed in this class. An autonomous implementation with its own clock would need to count the clock and specify how control cost is charged to unused clock sectors.

The parity in each group is an independent sign flip with probability
$$
 s_j=(1-e^{-2\lambda n_j/N})/2\le2\lambda/M .
$$
The total mean tends to $\lambda$ as $M\to\infty$, since the sum of squared group durations is $O(1/M)$. The probability of at least $k$ flips tends to $T_{k-1}$. The zero probability is $\prod_j(1-s_j)\to e^{-\lambda}$ by expanding the log. Divide the probability of exactly $l$ by the zero probability to get the $`l`$th elementary symmetric sum of $s_j/(1-s_j)$. For fixed $l$ its limit is $\lambda^l/l!$ by expanding the $`l`$th power of the sum and bounding terms with repeated indices by a constant times the maximum summand.

The rotating proof only uses an upper bound on individual weights of histories with at least $k$ events. Here that bound is $(2\lambda/M)^k$. Thus for one design the mass of those histories captured by rank $m_N$ is at most $\sqrt{(1+(2\lambda)^k)m_N/M^k}$. The fixed lower gap forces $m_N=\Omega(M^k)$ when $M$ is large. For the remaining bounded values of $M$, reduce the constant if necessary.

## Upper bound using a truncated script

Write $\gamma=(\epsilon-T_k)/3>0$. Take $B=\lceil C_0(1+A_N)^4\rceil$ with $C_0$ sufficiently large, including $B\ge k$. First suppose $B\le\eta N$ for a small constant $0<\eta<1$. Then $Lp_N\le2\lambda/B$. Choose $C_0$ so the rounding and fractional terms in [Main](Main.md) sum to less than $\gamma$ uniformly. Indeed $(1+4A+A^2)/(1+A)^2\le 2$ and $(2A+1)/(1+A)^4\le 1$.

For the conditioned script, $Bs\le\lambda(1+\eta)$. The binomial tail above $k$ is at most that of $B$ trials of probability $\lambda(1+\eta)/B$ for large enough $B$. Choose $\eta$ small enough that the corresponding limiting Poisson tail is less than $T_k+\gamma/2$, then increase $C_0$ so that the binomial bound is below $T_k+\gamma$ throughout this case. The total cost in probability is less than $\epsilon$. At most $\sum_{i=0}^k\binom Bi=O(B^k)$ private dimensions are needed.

If $B>\eta N$ use the [full-horizon cap](../Draft-R446/Device.md) at $k$, with error tending to $T_k$. It costs $O(N^k)=O(\min(N,B)^k)$ here. The original trace-distance proof works with arbitrary prescribed controls because the coupling is independent of the controls. This proves both bounds.

For example, at $\lambda=1$ and $\epsilon=0.01$ we have $k=4$. If $A_N=N^{1/8}$ the lower bound grows as $N^{1/2}$ and the upper as $N^2$. The powers leave a substantial gap. Neither the constant-budget result nor the unrestricted degree should be extrapolated across this range.
