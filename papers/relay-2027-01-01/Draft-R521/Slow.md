# One ignored trial can suffice, yet a million readings can be too few

**R521 · Slowly switching classical memory · Written appendix**

For an ordinary stationary hidden Markov model whose hidden state stays put with probability at least one half in every state, one three-time comparison of probabilities detects any departure from a permanent mixture of independent binary readings. The threshold one half is sharp. The number of observations needed to resolve those probabilities is a different matter. In a two-state example with a switch chance of one in a million per step, even seeing the hidden states would require at least **2,944,439** consecutive readings to bound both errors by 5%. A small counter applied to noisy outputs comes within 235 readings of that limit.

[Integer bounds and numerical checks](slow.py) · [Output](slow.txt)

## 1. A sharp short test under a holding condition

Let $X_t$ be a stationary finite chain with row transition matrix $T$ and stationary weights $\pi$. Restrict attention to states of positive stationary weight. Conditional on the hidden path, the binary observations $Y_t$ are independent, with $P(Y_t=1\mid X_t=i)=p_i$. The transition law does not change when an output is ignored. This is the state-emission model. An instrument whose outcome and transition are drawn jointly need not satisfy this assumption.

Put $h=\max_i(1-T_{ii})$. Define the difference between using the next trial and ignoring it,

$$
g_1=P(Y_0=Y_1=1)-P(Y_0=Y_2=1)
=\langle p,(T-T^2)p\rangle_\pi .
$$

**For $h\le1/2$, $g_1=0$ if and only if the output law is a mixture of conditionally independent, identically distributed binary sequences with a permanent parameter.** Reversibility and a bound on the number of states are unnecessary for this finite-chain result.

Indeed $R=2T-I$ is stochastic with stationary weights $\pi$. Then

```math
g_1=\tfrac14\langle p,(I-R^2)p\rangle_\pi
=\tfrac18\sum_{ij}\pi_i(R^2)_{ij}(p_i-p_j)^2.
```

Zero implies $R^2p=p$, hence $T^2p=Tp$. The harmonic vector $Tp$ is constant on each closed irreducible class, by the maximum principle. Conditional on the class and the past through the current hidden state, the next binary reading therefore has a fixed success probability. This also holds for the first reading by stationarity. The class is chosen once and stays fixed. Conversely any such mixture gives equal pair probabilities at every positive lag.

The allowable probability of leaving a state cannot be increased uniformly. For $`0<u\le1/12`$ use the symmetric matrix

```math
T=\begin{pmatrix}
1/2-u&1/2&u\\
1/2&1/2-u&u\\
u&u&1-2u
\end{pmatrix},\qquad
p=\tfrac12{\bf 1}+\tfrac14[(1,-1,0)^\top+b(1,1,-2)^\top],\qquad
b^2=\frac{1+u}{9(1-3u)},\quad b>0.
```

The three probabilities are distinct. The two displayed contrast directions are orthogonal eigenvectors with eigenvalues $-u$ and $1-3u$. Their contributions to $g_1$ cancel exactly, but $\langle p,T^2(I-T)p\rangle_\pi>0$. Thus the next pair of lags separates the law from a permanent mixture. Here $h=1/2+u$ can approach the threshold arbitrarily closely.

**A longer delay without holding.** A deterministic cycle of $r\ge2$ hidden states with a uniform starting phase and one marked position already realizes the longer obstruction with exactly $r$ states. Emit with probability $a+c$ at the mark and $a$ elsewhere, for $a,c>0$ and $a+c<1$. In any $r$ consecutive slots the position of the exceptional bias is uniform, so ignoring one slot gives the same law as any other selection of the remaining positions. The first discrepancy occurs at total span $r+1$. Compare the first and last readings at lags $r-1$ and $r$, summing over intervening outputs. Their joint one probabilities differ by $c^2/r$. At lag $i+j+1$ the pair table for $`0\le i,j<r`$ is a constant positive matrix plus $c^2/r$ times the reversing permutation. It has rank $r$. Each entry sums prefix and suffix word probabilities of lengths $i+1$ and $j+1$, so predictive rank is at least $r$, and the hidden realization gives the matching upper bound. The unmarked states share one emission probability in this construction.

## 2. Amplifying a slow difference

Write $A=I-T$ and
$$
D=\langle p,Ap\rangle_\pi
=\tfrac12\sum_{ij}\pi_iT_{ij}(p_i-p_j)^2.
$$
Weighted Cauchy–Schwarz on the off-diagonal transitions gives $`\|Ap\|_\pi^2\le2hD`$. The same bound holds for $`A^*`$ since the stationary reversed chain has the same holding probabilities and the same $D$. Each $T^k$ is a contraction by Jensen's inequality. Expanding $I-T^m$ and telescoping each term gives, for $m\ge1$,

```math
g_m=P(Y_0=Y_1=1)-P(Y_0=Y_{m+1}=1),\qquad
|g_m-mD|\le h\,m(m+1)D .
```

Indeed the term $\langle p,T^j A p\rangle_\pi$ for $1\le j\le m$ differs from $D$ by the negative sum of $`\langle A^*p,T^k A p\rangle_\pi`$ over $`0\le k<j`$. Each summand has magnitude at most $2hD$. In particular $g_1\ge(1-2h)D$, with equality for the symmetric two-state flip chain. A lag satisfying $(m+1)h\le1/2$ guarantees $g_m\ge mD/2$.

**Four readings without a reset.** For the specific refresh chain $T=\rho I+(1-\rho){\bf 1}\pi^\top$, let $\mu$ and $v$ be the mean and variance of the $p_i$ under $\pi$. Then $g_m=\rho(1-\rho^m)v$. In a block of $m+3$ consecutive trials record

$$
Z=(Y_0-Y_{m+2})(Y_1-Y_{m+1}) .
$$

Even conditional on any starting state $i$,
$$
\mathbb E[Z\mid X_0=i]=\rho(1-\rho^m)[v+(p_i-\mu)^2].
$$
To check this, for $`t<s`$ the conditional centered pair mean is $\rho^{s-t}[v+\rho^t((p_i-\mu)^2-v)]$. Expand the two differences. The expression vanishes under any permanent mixture even conditional on the previous observations. No knowledge of $\mu$ is needed to form $Z$.

If the alternative guarantees $\rho(1-\rho^m)v\ge c>0$, take disjoint blocks and threshold their average at $c/2$. Given the past, each block score belongs to $[-1,1]$ with null mean zero and alternative mean at least $c$. The conditional exponential bound for a variable in this interval gives each error at most $\exp(-Bc^2/8)$ for $B$ blocks. A lag near $1/(1-\rho)$ keeps the guaranteed signal away from zero for fixed $v>0$ as switching slows. Four observed bits suffice per block, but the intervening steps still cost time.

## 3. A lower bound on the length of a single run

Compare the stationary chain to drawing the same initial hidden state and freezing it forever. Couple the initial draw and emission randomness until the first hidden change. For $n$ consecutive observations the total variation distance is at most

$$
1-\sum_i\pi_i(T_{ii})^{n-1}.
$$

For the symmetric two-state chain with flip probability $h$ at every step, put $\lambda=(1-h)^{n-1}$. Its output law contains the entire frozen law with weight $\lambda$, since the chance of no switch is independent of the starting state. If the false alarm probability is $\alpha$, the miss probability is at least $\lambda(1-\alpha)$. Both errors at most 5% therefore require $\lambda\le1/19$. Even a perfect readout of the hidden states cannot improve this necessity. With perfect readout the minimax error is exactly $\lambda/(1+\lambda)$ by always detecting a switch and randomizing when none occurred.

This lower bound charges for all elapsed steps, including ignored trials. It applies to any processing of that run. It makes no claim about independent restarts or a control that can accelerate the hidden transitions.

## 4. Nearly matching the bound on noisy readings

Take the symmetric chain with emission probabilities $1/4,3/4$. Preselect an odd window length $L$, a number $B$ of windows, and a fallback probability $u$. In each disjoint window record just the majority bit. Report switching if any majority differs from the first. If all agree, report switching with probability $u$. The randomized decision on ambiguous runs spends part of the permitted false alarm budget.

| Flip probability | Necessary readings | $L$ | $B$ | $u$ | Sufficient readings | False alarm at most | Miss at most |
|---:|---:|---:|---:|---:|---:|---:|---:|
| $10^{-4}$ | 29,444 | 65 | 456 | 0.046 | 29,640 | 0.049076 | 0.049977 |
| $10^{-5}$ | 294,444 | 65 | 4,533 | 0.019 | 294,645 | 0.049989 | 0.049991 |
| $10^{-6}$ | 2,944,439 | 81 | 36,354 | 0.0276 | 2,944,674 | 0.049999 | 0.050000 |

All six risk bounds are strictly below 0.05 before rounding. The last miss bound is 0.0499996263. The upper counts are constructive examples. They need not be minimal. At the largest horizon one can count within a window with two seven-bit counters and count windows with 16 bits, alongside the first label, one change flag and fixed control information.

**Certificate.** Let $D_1=\mathrm{diag}(p)$, $D_0=I-D_1$. Starting with $M_{0,0}=I$, propagate the two-by-two matrices

$$
M_{j+1,k}=M_{j,k}D_0T+M_{j,k-1}D_1T
$$

with absent entries zero. The coefficient gives the probability of $k$ ones and the next hidden state for each starting state. Set $`A_0=\sum_{k<L/2}M_{L,k}`$ and $A_1=\sum_{k>L/2}M_{L,k}$. The probability of unanimous window labels is $\pi^\top(A_0^B+A_1^B){\bf 1}$. Denote it by $s_0$ under the frozen law and $s_h$ under switching. The two errors are $1-(1-u)s_0$ and $(1-u)s_h$. The script builds exact integer window coefficients over a common denominator. It then rounds matrix powers outwards on a $10^{-24}$ grid. All matrices in those powers are nonnegative, so this bounds both errors without assuming independence of windows.

**Why the rates converge.** Take $n=BL$, $nh\to c>0$, $L$ growing like $32\log(1/h)$. In a pure window the majority error is at most $\exp(-L/8)$. The frozen chance of any wrong majority tends to zero by the union bound. If the first switch occurs between steps $t$ and $t+1$ with $L\le t\le n-L$, a complete window following it ends within $2L-1$ more readings. A switch before the first window is complete or a second switch before this later window ends costs at most $3(L-1)h$ in probability. Otherwise the initial window and the chosen later window have opposite underlying biases. Conditional on the hidden path their total classification error is at most $2\exp(-L/8)$. Consequently

$$
(1-h)^{n-1}s_0\le s_h\le(1-h)^{n-L}+3(L-1)h+2\exp(-L/8).
$$

Thus $s_0\to1$ and $s_h\to e^{-c}$. Taking $u=e^{-c}/(1+e^{-c})$ attains the limiting minimax lower bound. For 5% per side the minimum horizon times $h$ tends to $\log 19$. This conclusion concerns the specified two simple hypotheses.

The synthetic replay separately drew geometric switch times and binomial counts in each window. At $h=10^{-5}$ it recorded 211 false alarms and 207 misses in 4,096 runs per hypothesis. These sample proportions fluctuate around the calculated risks. The matrix bounds supply the guarantees. No physical observations were used.
