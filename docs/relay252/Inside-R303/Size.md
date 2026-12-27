[Reading edition](../README.md) · [R303 overview](../R303.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R303/Size.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R303/index.html)

# A crossing at 64.65 percent, and what crosses

Daniel John Murray · Bounded Observer · R303 · 27 December 2026 UTC

[Guide](README.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R303/size.py) · [Results](../../../papers/relay-2026-12-28/Inside-R303/size.txt)

The size calculation in *Count the telling* has a genuine large-body limit. Its cumulative conditional binary entropy overtakes the remaining size when **64.6496%** of the initial size remains, up to fluctuations. The two proposed single-piece sums have expectations below **0.458** and **0.814** bits for every initial size. These results concern the specified stochastic model. The crossing alone does not date the onset of correlations in a quantum state.

## 1. Exact process

Let $L=\ln 2$, start at $n_0=N>1$ and cycle the six settings $e=1,1,3,3,5,5$. At current size $n>1$, put

$$
 g=n\max(0,1-e/(2nL))^2,\quad
 \Delta=n-g,\quad D=2^n,\quad d=2^g,\quad p=d/(D+d).
$$

With probability $p$ move to $g$, otherwise stay at $n$. Use fresh randomness and advance the setting on **every** attempt. Stop at $T$, the first time $n_T\le1$. Let $H_t$ be the sum through $t$ attempts of the pre-attempt binary entropies $h_2(p)$ in bits. Define $C$ as the first time $H_t>n_t$. For small starting sizes the process may stop without a crossing. For all sufficiently large $N$ it must cross.

Here $n$ is a real size parameter. The formal dimensions $D,d$ need not be integers. We analyze the mathematical formulas without overflow caps. Omitting nonnegative single-piece terms above size 40, as in the numerical calculation, preserves our upper bounds.

## 2. Rates, finite-size corrections and fluctuations

A bar means the average over the six settings. Write $p_e=(1+\exp e)^{-1}$, $k_e=e^2/(4L^2)$ and

```math
\begin{aligned}
 A&=\overline{h_2(p_e)}, & B&=\overline{p_e e/L}, &
 V&=\overline{p_e(1-p_e)(e/L)^2},\\
 A_1&=-\overline{k_e e p_e(1-p_e)},&
 B_1&=\overline{k_e p_e(e(1-p_e)-1)} .
\end{aligned}
```

Set $u=1/B$, $v=1/(A+B)$. As $N$ grows,

$$
 \frac{(T,H_T,C,n_C)}{N}\longrightarrow
 (u,Au,v,Av)
 \simeq (4.6762304,1.8288244,1.6530649,0.6464963)
$$

in mean absolute error. In particular $H_T/(N-1)$ has the same limit $A/B$. The crossing occurs about $`B/(A+B)=35.3504\%`$ of the way through the attempts. More precisely,

```math
\begin{aligned}
 \mathbb E T&=uN-B_1 B^{-2}\ln N+O(1),\\
 \mathbb E H_T&=AuN+(A_1/B-AB_1/B^2)\ln N+O(1),\\
 \mathbb E C&=vN+O(1),\qquad \mathbb E n_C=AvN+O(1).
\end{aligned}
```

The two log coefficients are $-5.25034$ and $-3.87617$. For 2560 initial bits the leading attempt count is 11971.15. The log correction takes it to 11929.95 before the bounded remainder.

**Proof.** Every success drops at least $0.9$ and at most $5/L$. The probability is bounded below by $p_5>0$. Each unit-size interval therefore costs at most two geometric waits of bounded mean in expectation. In particular $\mathbb ET=O(N)$, and the expected sums of $1/n$ and $1/n^2$ over all pre-attempt sizes are $O(\log N)$ and $O(1)$. Each entropy increment is at least $h_2(p_5)>0$. Since $T\ge(N-1)L/5$, for large $N$ we have $H_T>1$. Also $C\ge N/(1+5/L)$ and the crossing overshoot is at most $1+5/L$. Thus $n_C\ge C h_2(p_5)-(1+5/L)$ is of order $N$. The crossing takes at most $N/h_2(p_5)+1$ attempts, so the reciprocal sum through $C$ is bounded independently of $N$.

Write $Y_j=n_{j-1}-n_j$, $\mu_j=p\Delta$ at that step, $M_t=\sum_{j\le t}(Y_j-\mu_j)$ and $R_t=\sum_{j\le t}1/n_{j-1}$. At large size $\Delta=e/L-k_e/n$ exactly. Taylor expansion of $h_2(p)$ and $p\Delta$ in $1/n$ gives the terms under the bars in $A,A_1$ and $B,B_1$, respectively. Remainders are uniformly $O(n^{-2})$ by enlarging the constant on bounded sizes. Replacing a periodic coefficient by its mean costs $O(1)$ in a sum with weights one or $1/n$, by bounded partial sums and monotonicity. Consequently for $t=T,C$,

$$
 N-n_t=Bt+B_1R_t+M_t+O_{L^1}(1),\qquad
 H_t=At+A_1R_t+O_{L^1}(1).
$$

Here the remainders have bounded expected absolute value. Stopped centered increments are orthogonal with mean zero and bounded conditional variances, giving $\mathbb E M_t^2=O(N)$. To evaluate $R_T$, telescope $\ln n_{j-1}-\ln\max(1,n_j)=Y_j/n_{j-1}+O(n_{j-1}^{-2})$. The sum of centered increments divided by $n_{j-1}$ has bounded second moment by the reciprocal-square estimate. The remaining drift gives $\ln N=BR_T+O_{L^1}(1)$. Insert this and $0\le n_T\le1$ in the two equations. At $C$ use the bounded overshoot and bounded $R_C$ instead. This proves both assertions.

**Joint limiting fluctuations.** Subtract $N(u,Au,v,Av)$ from the four quantities and divide by $\sqrt N$. The result converges in distribution to

$$
 (-uZ_u,-AuZ_u,-vZ_v,-AvZ_v),\qquad
 \mathrm{Cov}(Z_s,Z_t)=V\min(s,t)
$$

for centered jointly Gaussian $Z_u,Z_v$. In particular the limiting standard deviation scale for $n_C/N$ is $0.60730/\sqrt N$.

To see this, implement the steps with independent uniforms. Replace each centered drop in $M_t$ by $`(e/L)({\bf1}_{U_j\le p_e}-p_e)`$ using the same uniform. The expected absolute cost per active step conditional on the past is $O(1/n)$, hence $O(\log N)$ altogether. Move the stopped endpoints of these new sums to $\lfloor uN\rfloor,\lfloor vN\rfloor$ respectively. Each change has mean square at most a constant times the expected absolute time change, $O(\sqrt N)$ by the preceding estimates. This follows by orthogonality since the indicators of which steps to include are known before the corresponding uniforms. The independent six-step blocks have variance $6V$. The ordinary central limit theorem on the two disjoint segments gives the claimed law.

## 3. Two sums bounded independently of size

For each attempted binary outcome define the two rewards from the size calculation, written as $p$ times a cost per success,

$$
 r_{\rm low}=p\frac{2(D-d)}{L(D+d)(D+1)},\qquad
 r_{\rm draw}=p\frac{f(D)+f(d)-f(D+d)}{Ld},\qquad
 f(z)=z(\psi(z+1)-\ln z).
$$

Here $\psi$ is the logarithmic derivative of the gamma function. The second expression follows by expanding $h_2(p)$ in the original digamma formula. The first is the proposed lower estimate, not a measured amount of information. For integral dimensions the second equals $h_2(p)-\mathbb E h_2(Q)$ for a beta $(d,D)$ random probability $Q$, by differentiating the beta integral. Neither expression by itself gives the information about a particular starting word in a repeated coherent device.

**Uniform bounds.** For any starting phase and any $N>1$,

$$
 \mathbb E\sum_{j=1}^T r_{{\rm low},j}<0.458,\qquad
 \mathbb E\sum_{j=1}^T r_{{\rm draw},j}<0.814.
$$

There is no finite deterministic bound on these realized sums. Any finite string of failures at a fixed active size has positive probability, and the per-attempt rewards are positive.

**Elementary enclosures.** For $z\ge1$,

$$
 \tfrac12-\frac1{12z}\le f(z)\le
 \tfrac12-\frac1{12z}+\frac1{120z^3}.
$$

Both bounds increase with $z$. Indeed $\psi(z+1)-\ln z$ is the integral against $`e^{-zt}\,dt`$ on $(0,\infty)$ of $1/t-1/(e^t-1)$. The integral and the function have identical differences at $z$ and $z+1$, namely $\ln(1+1/z)-1/(z+1)$, by the gamma recurrence and elementary integration. Both tend to zero. For the latter use $\psi(z+1)=\mathbb E\ln X$ for $X$ of gamma shape $z+1$ and unit rate, and Jensen on $X$ and $1/X$ to bound the difference between zero and $\ln(1+1/z)$. The integrand lies between $1/2-t/12$ and $1/2-t/12+t^3/720$. Multiply by $t(e^t-1)$ and compare series. Starting at degree five the coefficients of the two nonnegative differences, multiplied by the degree factorial, are $(j-3)(j-4)/12$ and $(j-4)(j-5)(j-6)(j+8)/720$. Lower degrees cancel. Integration gives the bounds.

**Large sizes.** In expectation a sum of $p$ times a predictable cost equals the sum of that cost at successes, by conditional expectation. For $n>18$ we have $d/D<1/2$. Both costs $r/p$ are bounded by $2(1/d-1/D)$. For the first divide by $1/d-1/D$ to obtain $2pD/[L(D+1)]$. For the second use $5/12\le f\le1/2$ to bound the ratio by $7/[12L(1-d/D)]$. Summing over successful jumps telescopes. The first entry below or at 18 from above still has size greater than 10, so the large-size contribution is below $2/1024$ for each reward.

**Finite range certificate.** The [integer calculation](../../../papers/relay-2026-12-28/Inside-R303/size.py) covers all real sizes through 18 by bins $((j-1)/256,j/256]$. At sizes through one the value is zero. For higher bins the success image is entirely in earlier bins. The code encloses $g$ by monotonicity in size and $L$, then $D,d$ by outward grid powers. It brackets $L$ by the series for $2\mathrm{arctanh}(1/3)$ and the power-grid multiplier by raising its rational endpoints to power 256.

For each phase $i$ let $A_i$ bound $r/p$ plus the largest previously certified continuation in any possible success bin at phase $i+1$. The formulas above give $r/p$ bounds by using upper endpoints in positive numerator terms and lower endpoints in denominators and subtracted terms. Let $[l_i,h_i]$ contain all possible $p$ in the bin. Start each of six phase bounds $V_i$ at $\max A_i$, valid by waiting for the first success. Replace each in reverse cyclic order by an upward rounding of

```math
 V_{i+1}+\max_{q\in\{l_i,h_i\}}q(A_i-V_{i+1}).
```

Conditioning on the next attempt proves that every replacement preserves an upper bound. Twelve sweeps only tighten it. There is no convergence assumption. The largest grid bounds are $0.455672649221$ and $0.811549251020$. Adding the large-size allowance proves the claim.

## 4. What this crossing cannot decide

The expectation of $H_T$ is the Shannon entropy of the stopped binary transcript. Its negative log probability is the sum of the realized conditional surprisals, whose conditional expectations give the displayed increments. A particular path's $H_T$ is neither that realized surprisal nor a sum of unconditional marginal entropies.

An initially pure joint state of retained light and a remaining body of dimension $R$ does give the light von Neumann entropy at most $\log_2 R$. To compare that ceiling with a sum of single-piece entropies one must justify purity, the remaining dimension, and the individual quantum states in the same unmeasured experiment. For example a product of pure qubits with squared amplitudes $1-p,p$ has measured entropy $h_2(p)$ per piece and zero joint von Neumann entropy. A preparation reference, measurement records or a control register choosing later settings must be counted on the relevant side. A random path size does not supply a deterministic Hilbert-space dimension. The proved 64.65 percent crossing is therefore a property of the conditional calculation, not a universal quantum deadline.
