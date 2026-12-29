# What if the observer can leave with only a memory?

**Daniel John Murray · R395 · Working argument, 29 December 2026**

[Previous theorem](../Draft-R394/Pairs.md) · [Small quantum systems](memory.py) · [Log](memory.txt)

The strongest short-deadline test in R394 reads a clock together with its recorder. Here the final inspection touches **one reader qubit only**. The source is unavailable. One idle bit may instead monitor a source that is already paired with a reader. This one extra connection can be arbitrarily weak in integrated strength. No additional qubits and no switching are required. It is an allowance in the geometry of the test.

## 1. The result

Use precisely the source, product reader, deadline and fixed strength cap of [R394 Pairs, section 1](../Draft-R394/Pairs.md), with $B=-G\sum Z_{R_i}$. Write $T=T_n$, $\eta T_n/n\to a$ and $\log(1+T_n)=o(n)$. In addition to ordinary disjoint contacts, allow a setting in which one unused reader bit $R_j$ is reassigned from its own source, leaving $S_j$ untouched by the reader. Its only new term is
$$
 (\lambda/T) Z_{S_i} Z_{R_j},\qquad j\ne i .
$$
It may share $S_i$ with the usual contact. Include $|\lambda|/T$ in the same sum of half-widths. The source law stays the same under every setting. Preparation choices and the stopping time may vary between fresh launches. Take any fixed upper allowance $\lambda_{\max}>0$ for $|\lambda|$, however small. A passing sequence has supremum discrepancy $\epsilon_n\to0$ for binary measurements of one reader bit only, over all permitted designs and times. It also suffices to require agreement of the smaller family in the proof.

**Claim.** The infimum of the lower limiting price per source site remains exactly

```math
 Gq_*-I(q_*),\qquad q_*=\min(\tanh G,pF(a)).
```

Here $I(q)$ is the binary divergence from a fair sign, $F$ the concave envelope of $\sin^2 x$ up to $\pi/2$ and constant one afterwards. For $p=\tanh G$ only the monitoring bit needs a nonthermal preparation, at bounded cost. The passive idle bits need no adjustment. This is a family of tests using independently selectable preparations, terminal axes and times. No fixed finite sample claim follows from vanishing discrepancies.

**Upper bound.** With the reference source every source spin belongs to an independent group with its own reader, or has no contact, except possibly one group with two readers. The latter can change the mean sign sum by at most one extra unit compared with ignoring that group. The signs still have product probabilities across source sites. The upper proof of R394 therefore applies with mean bound $npF(\eta T/n)+1$. In particular the rare-sign rival defeats even unrestricted final measurements. This uses the global strength cap and the reference product structure.

## 2. A weak contact reads the time integral, uniformly over rival energies

Use $v=t/T\in[0,1]$. Fix one ordinary exchange experiment and a site $i$ to monitor. Keep at least two sites idle so an unused $j\ne i$ can always be chosen. Put $R_j$ in $(I+rX)/2$ for any fixed $`0<r\le p`$. At zero monitoring strength this idle reader factors from the rest. Altering its state cannot change the unmonitored dynamics of any source, even when the rival links all sources. At the final time measure $Y_{R_j}$ in the frame co-rotating with its known bare Hamiltonian. This is a choice of a terminal axis, with no pulse during evolution.

Let $z_i(v)$ be the unmonitored source expectation of $Z_{S_i}$. In the interaction picture the monitor term in normalized time is $\lambda Z_{S_i}(v)Z_{R_j}$. First-order expansion of the monitor mean gives

```math
 y_j(v,\lambda)=2r\lambda\int_0^v z_i(w)\,dw+e,\qquad
 |e|\le2\lambda^2 v^2 .
```

Indeed $i[Z,Y]=2X$. Iterate the integral equation for the density matrix once. Each commutator has trace norm at most twice that of its argument, the exact density matrix has norm one in trace norm and the ordered integration region has area $v^2/2$. **No norm of the unknown source appears**.

Use $\Delta$ for rival minus reference. Since the difference in outcome means is at most $2\epsilon_n$, for any fixed permissible $\lambda>0$,

```math
 \sup_v\left|\int_0^v\Delta z_i(w)\,dw\right|
 \le d=\epsilon_n/(r\lambda)+2\lambda/r . \tag{1}
```

The inequality is uniform in the selected experiment and site. We need only the integrals. The instantaneous source polarization of a very fast rival may still be poorly estimated.

## 3. The other correlation is the rate of change of a reader bit

Take a uniformly random subset $X$ of $k\le n-2$ active pairs. Use exchange strength $\theta/T$ on each, with $k\theta+\lambda_{\max}\le\eta T$ and $0<\theta\le\pi/2$. All ordinary reader bits have initial state $\omega_r=(I+rZ)/2$, $`0<r\le p`$, $r<1$. The extra transverse preparation above is only for the monitor runs. For each $v$ write

```math
 s(v)=\sin^2(\theta v),\qquad q(v)=r(k/n)s(v),\qquad h_x=\mathrm{atanh}\, x .
```

Let $R_i(v)$ denote the unmonitored reader sign mean. On active pairs define $C_i=(Y_{S_i}X_{R_i}-X_{S_i}Y_{R_i})/2$ using Pauli matrices. The exact Heisenberg equation in either installation is
$$
 R_i'(v)=-2\theta\langle C_i\rangle_v ,
$$
because the source Hamiltonian and the bare reader field commute with $Z_{R_i}$. Passing implies $|\Delta R_i(v)|\le2\epsilon_n$. The accumulated discrepancy in $C_i$ is therefore small even when its pointwise derivative representation is ill-conditioned.

In the R394 observable the ideal conjugate of the initial reader sign is
$$
 L_i(v)=(1-s(v))Z_{R_i}+s(v)Z_{S_i}+\sin(2\theta v) C_i
$$
on active sites. On idle sites use $L_i=Z_{R_i}$. The witness is $W_i=h_r L_i-G Z_{R_i}-h_{q(v)} Z_{S_i}+K_i$. All three terms other than $K_i$ can now be compared by measuring readers.

## 4. Integrate the price inequality before taking the limit

Fix $0<\delta\le1$. Integrate R394 equation (2), in its mean-observable form, on $[1-\delta,1]$ and divide by $\delta$. For a continuously differentiable weight $f$ put

```math
 B(f)=2\|f\|_\infty+\int_0^1 |f'(v)|\,dv .
```

A function with a primitive bounded by $d$ starting at zero contributes in absolute value at most $d B(f)$ before division, by integration by parts. Let $b(v)$ be $s(v)$ on an active pair and zero otherwise. Define

```math
 D_s=\max_{b\in\{s,0\}} B(h_r b-h_{q(\cdot)}),\quad
 D_c=B(h_r\sin(2\theta\,\cdot)).
```

Then (1), the reader mean bound and integration by parts on the current term give

```math
 \frac{C(A)}n\ge
 \frac1\delta\int_{1-\delta}^{1}[Gq(v)-I(q(v))]\,dv
 -\frac{\log(n+1)+2\eta}{n}
 -2\epsilon_n(h_r+G)
 -\frac{d D_s+(\epsilon_n/\theta)D_c}{\delta}. \tag{2}
```

The $2\eta$ term safely discards the interaction discrepancy. All other terms are averages of bounds uniform in the subset and the inspected site. No assumption about absence of correlations in the rival is used.

For positive limiting exposure and $p>0$, take the R394 allocation with a fixed reserve $\lambda_{\max}$, capping $k$ at $n-2$. This changes the limiting fraction by zero. Use the earlier optimized angle, bounded away from zero for a fixed nontrivial target. At fixed $r<1$ the two weight bounds stay uniformly finite since $q(v)\le r$ and $\theta\le\pi/2$. Take the lower limit in $n$ with $\delta,\lambda$ fixed, then $\lambda\downarrow0$ and finally $\delta\downarrow0$. The averaged gain approaches its endpoint by uniform continuity. If $p=1$ take $r\uparrow1$ last. For zero exposure or polarization the lower bound is just nonnegativity. This proves the claim.

## 5. What changed, and what did not?

The source disappears at inspection. Information about it reached a removable bit through a second, weak physical contact. The terminal axis must still be synchronized, the charges and source labels must be calibrated, and repeated settings are crucial. With fixed experimental errors one cannot take the weak coupling arbitrarily small, as the $1/\lambda$ term in (1) shows. An upper allowance tending to zero with $n$ is a different problem unless an error rate is specified. The theorem permits any **fixed** positive allowance and uses a sequence of successively smaller constants in the proof.

The strict version with immutable one-to-one pairing and no shared clock contact remains open for memory-only readout at partial transfer. So does a terminal record that can be read indefinitely after detachment. The mathematics concerns a first inspection in a finite quantum model. It does not identify the universe's dynamics.

## 6. A more stable bound using several fixed strengths

The error estimate (1) loses precision when the monitor is weak. We can do better without increasing the largest allowed coupling. Let $L=\lambda_{\max}$. At any time $v$ use the difference of the rival and reference means as a function $f(\lambda)$ on $[-L,L]$. It is odd. Conjugation on the probe by $Z$ reverses the coupling in the interaction picture, changes the transverse preparation from $r$ to $-r$ and flips the sign of the measured $Y$. The maximally mixed preparation has no transverse signal because the evolution preserves the two $Z$ sectors. Therefore $y_j(v,-\lambda)=-y_j(v,\lambda)$ in each installation.

For **any odd integer** $m\ge1$ one may replace $d$ in (2) by
$$
 d_m=\frac{m}{rL}\left[\epsilon_n+\frac{(2L)^{m+1}}{(m+1)!}\right]. \tag{3}
$$
This requires only $(m+1)/2$ positive monitor strengths at each time and setting. In this estimate it is enough to bound the discrepancies at those strengths.

**Proof.** Iterate the commutator equation to order $m$ with the last density matrix kept exact inside the remainder. The time-ordered region has volume $v^{m+1}/(m+1)!$. The degree-$`m`$ Taylor polynomial $P(x)$ of $f(Lx)$ at zero is odd and differs from $f(Lx)$ on $[-1,1]$ by at most $2(2L)^{m+1}/(m+1)!$. This bound uses the full unitary problem at real coupling and is uniform over the entire spectral range of the rival. Put
$$
 x_j=\sin((2j+1)\pi/(2m)),\qquad 0\le j\le(m-1)/2 .
$$
Write $P(x)=x Q(x^2)$. In Lagrange interpolation for $Q(0)$ on increasing nodes $x_j^2$, the coefficient at index $j$ has sign $(-1)^j$. Therefore among data with $|P(x_j)|\le1$ the greatest absolute derivative at zero is attained by alternating signs. The polynomial $\sin(m\arcsin x)$ realizes these values and has derivative $m$ at zero. It is an odd polynomial by the multiple-angle identity for odd $m$. Apply this bound after rescaling by $2\epsilon_n+2(2L)^{m+1}/(m+1)!$. Finally $P'(0)=2rL\int_0^v\Delta z_i$. This gives (3) using couplings $Lx_j/T$.

For fixed $r,L$ and small positive $\epsilon_n$, an odd $m$ of order $\log(1/\epsilon_n)/\log\log(1/\epsilon_n)$ makes the factorial term at most $\epsilon_n$. For instance choose the next odd integer above twice that ratio and use $j!\ge(j/e)^j$. The integral error then grows over $\epsilon_n$ only by this slowly varying factor. At $L=0.4$, $r=0.65$, $\epsilon=10^{-4}$, $m=7$ uses four positive strengths. The [numerical log](memory.txt) compares bounds and also checks the signed weights. These are error estimates conditional on probability precision. They do not count the number of launches needed to achieve it.

Recovering the derivative with respect to coupling at zero is possible here because the coupling operator itself is known and bounded. Inverting the time dependence of the unknown Hamiltonian by an assumed bandwidth would require additional physics. This method avoids such an assumption.
