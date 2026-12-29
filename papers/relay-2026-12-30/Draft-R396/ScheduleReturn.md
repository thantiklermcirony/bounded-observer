# The list threshold with a single reader bit at the deadline

**Daniel John Murray · R396 · Addendum to [Schedule](Schedule.md) and [Return](Return.md) · Written proof**

How many distinct launches must a one-bit return experiment be able to perform? The exponential rate from the pair experiment survives. At rate zero it matters whether one allows a linear number of settings or literally one setting.

## 1. What counts

Use the matched-pair preparations, strength, source price $C(A)$ and deadlines of [Return, section 1](Return.md). One elementary setting specifies the whole input, all contacts, the one reader bit inspected at $T_n$ and its binary measurement. Count **every** choice of mark, contact sign and oriented axis separately. Publish the finite list and its probabilities before the rival is chosen. One Hermitian $A_n$ must explain the list. Passing means that the difference of the **one averaged success probability** from the reference tends to zero in absolute value. No setting-conditioned accuracy is assumed.

For $h\ge0$ take the supremum over such experiments with $\limsup n^{-1}\log L_n\le h$, where $L_n$ counts elementary settings, of the infimum of $\liminf C(A_n)/n$ over passing sequences. With $I$ as in [Schedule](Schedule.md), the value is

```math
 \boxed{V(h)=\max_{\substack{0\le f\le1,\ 0\le\theta\le\pi/2\\ f\theta\le a}}
 \{Gfx-\max(I(fx),fI(x)-h)\},\qquad x=p\sin^2\theta.}
```

The same value holds under maximum discrepancy across settings. For $h>0$ even the literal cap $L_n\le\lfloor e^{nh}\rfloor$ suffices. At $h=0$, $O(n)$ settings suffice. **Any $o(n)$ elementary settings give value zero**, including a literal cap of one. Indeed copy $A_0$ on the sites whose reader is ever inspected and put zero on all others. The pairs then evolve independently and all listed probabilities agree exactly, at cost at most $L_n\log\cosh G$.

The upper bound for general $h$ is [Schedule, section 3](Schedule.md). Its one rival approximates every listed setting even under joint readout, so also any average. The mesh count still works with $\limsup n^{-1}\log L_n\le h$. For $p=0$ or $a=0$ this and nonnegativity suffice.

## 2. Counted construction and exact returns

Take a maximizing $f,\theta$ with $f\theta>0$. Put $\theta_n=\min(\theta,\eta T_n/(nf))$, $\lambda_n=\min(1/8,\theta_n/2)$ and $r_n=p$ for $p<1$, $r_n=n/(n+1)$ for $p=1$. Work at sufficiently large $n$, so $\lambda_n$ is bounded away from zero. For $h>0$ use the block table in [Schedule, section 4](Schedule.md) with
$$
 b\to\infty,\quad b=o(n),\quad B_n=\lfloor n/b\rfloor,\quad
 h_n=h-\log(12n^2)/n,\quad M=2^{\lfloor bh_n/\log2\rfloor}.
$$
Choose one of its $M$ entries independently per block. This selects $k=B_n\lfloor fb\rfloor$ active sites. Apply one uniform cyclic shift of **the whole pattern** among all $n$ shifts. Thus every site can occur, including any leftover sites. The shift permutes the source law and averaging shifts cannot increase its moment of order $1+s$ relative to the uniform law, by convexity.

For each subset $X$ so obtained use [Return, section 2](Return.md) with $r_n,\theta_n,\lambda_n$. Choose a uniform mark in $X$, a uniform contact sign and one of six oriented axes uniformly. Use the matching bare-advanced axis at inspection. The two strength bounds hold since $\lambda_n\le\theta_n$ and $k\theta_n\le\eta T_n$. There are at most
$$
 12 k n M^{B_n}\ \le\ 12n^2e^{nh_n}=e^{nh}
$$
elementary settings. Repeated patterns may be merged with their probabilities. Ordinary comparison runs and the lower polarizations used below are never installed.

For $h=0$ instead take $k=\lfloor fn\rfloor$ and $\lceil n/k\rceil$ cyclic intervals of length $k$, starting at $0,k,2k,\ldots$ modulo $n$, with equal weights. They cover all sites and require at most $12k\lceil n/k\rceil$ elementary settings. Again $k/n\to f$.

Write $g_n=P_A-P_0$ for the average return gap, $P_0=(1+r_n\cos^2\lambda_n)/2$. The two-sided contact estimate of [Return, equation (2)](Return.md) holds separately after the sign and axis average at each $X,i$. Hence with the **actual** pattern weights and a uniform active mark,
$$
 0\le\bar V_n=\mathbb E_X k^{-1}\sum_{i\in X} V_{Xi}
 \le 3g_n/(r_n\lambda_n^2).
$$
Passing implies $\bar V_n\to0$. Exact equality $g_n=0$ forces every positively weighted marked orbit to be constant on the purified input. Full rank at the installed $r_n<1$ upgrades that statement to operator equality. Since every site is marked with positive probability, the commutator argument of Return gives precisely $A=A_0+cI$ at each size using this construction.

## 3. Transfer from a time window to the table at its endpoint

Let $\rho_X(v)$ be the ordinary rival comparison run of [Return, section 4](Return.md) at normalized time $v$ with polarization $r_n$. Let $\sigma_{X,r}(v)$ be its reference counterpart at fixed comparison polarization $r=pj/(j+1)$, $j\ge1$. Put $d_v=\mathbb E_X D(\rho_X(v)\Vert\sigma_{X,r}(v))/n$. For $0<\delta\le1$ denote the normalized average over $[1-\delta,1]$ by brackets. With $`h_r=\mathrm{atanh}\,r`$,
$$
 d=\langle d_v\rangle\le D(\omega_{r_n}\Vert\omega_r)
 +\frac{2h_r(1+r_n)\theta_n^2 k}{n\delta}\bar V_n .
 \tag{1}
$$
Indeed the relative entropy for each pattern equals $`nD(\omega_{r_n}\Vert\omega_r)+h_r\sum_i(r_n-\mathrm{Tr}\,\rho_X(v)L_i(v))`$ by unitarity and the reference log density. The idle terms vanish. Bound each active difference in absolute value by $2(1+r_n)e_i(v)^2$ and integrate using Return (3). Only the orbit error incurs $1/\delta$. This comparison keeps the bound useful as $r_n\to1$.

Let $P_r(v)$ denote the pattern-averaged reference source law and $\bar\rho(v)$ the corresponding averaged rival source. Ordinary SWAP gives active reference mean $x_r(v)=r\sin^2(\theta_n v)$ and zero elsewhere. Each one-bit log probability varies by at most $r\theta_n\delta/(1-r)$ on the terminal interval. Multiplying probabilities and then averaging with the same weights yields
$$
 P_r(v)\le e^{n c_r\delta}P_r(1),\qquad c_r=\pi r/[2(1-r)].
$$
The two laws are diagonal. Data processing and log comparison therefore give $D(\bar\rho(v)\Vert P_r(1))/n\le d_v+c_r\delta$. For fixed $s=1/i$, $i\ge1$, define

```math
 m_n=\frac1{ns}\log\mathrm{Tr}\,P_r(1)^{1+s}U^{-s},\qquad U=2^{-n}I .
```

The tilted-density bound of [Schedule, section 5](Schedule.md) gives
$$
 \langle D(\bar\rho(v)\Vert U)/n\rangle
 \le (1+1/s)(d+c_r\delta)+m_n .
$$
By Schedule (5) and the shift argument, with $w_r=r\sin^2\theta$,

```math
 \limsup m_n\le \max\{I(fw_r), fI(w_r)-h\}+Cs .
```

For the zero-rate intervals this follows directly by convexity from the single-pattern moment $A_s(x_r(1))^k$ and $I(fw_r)\le fI(w_r)$.

Finally the mean source energy drop per site in the rival comparison run is at least $G[(k/n)x_r(v)+r_n-r]-G\sqrt{2d_v}-2\eta/n$ by the pair marginal and energy argument of Return (5). The extra term $G(r_n-r)$ accounts for the actual initial reader polarization. Subtract the averaged entropy deficit above, using the same source generator at every pattern and time. This gives
$$
 \frac{C(A)}n\ge G[(k/n)\langle x_r(v)\rangle+r_n-r]
 -G\sqrt{2d}-2\eta/n-(1+1/s)(d+c_r\delta)-m_n .
$$
Take the lower limit in $n$ at fixed $s,r,\delta$. Then let $\delta\downarrow0$ **before** $r\uparrow p$, and finally $s\downarrow0$. Equation (1) leaves no entropy error in these limits. The result is $V(h)$. In particular the [address threshold](Schedule.md) survives a single terminal reader-bit score, with the extra settings counted explicitly. This proof makes no claim of a sample count needed to estimate that score.
