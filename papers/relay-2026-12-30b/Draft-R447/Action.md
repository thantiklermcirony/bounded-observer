# A linear error bound for the fractional clock

**Daniel John Murray · Bounded Observer R447 · 30 December 2026 · Written refinement for review**

[Main theorem](Main.md)

A state vector can change by an amount of order $\sqrt{s}$ when an event has probability $s$. In the clock construction the observer can measure only the laboratory. The terms that are first order in the change of state then admit a stronger estimate. Here is a bound proportional to $s$, uniform over terminal visits and laboratory dimensions.

## 1 · Assumptions and claim

The port is a qubit. At tick $j$ the laboratory applies a prescribed unitary $V_j$ on the port and its workspace, leaving all private registers alone. Put

```math
 \delta_j=\|V_j-I\|,\qquad \sum_{j=1}^N\delta_j\le A
```

in operator norm. All working memory is included in the laboratory. The initial laboratory state is arbitrary and independent of the private script. The terminal measurement can be any effect on the laboratory. No external operation or intermediate disposal is allowed.

Take $B\ge1$ script positions, $L=\lceil N/B\rceil$ ticks per block, and let $s$ be the probability of an odd number of flips in $L$ independent trials of probability $p$. Thus
$$
 s=\frac{1-(1-2p)^L}{2}\le Lp.
$$
The private script distribution $\pi$ on binary words of length $B$ is invariant under cyclic rotation, and each bit has marginal probability at most $s$ of being one. This includes independent Bernoulli bits of parameter $s$ and their law conditioned on at most $k$ ones when that condition has positive probability. For the latter assertion, a specified bit equal to one makes the conditioning event weakly less likely than a zero does, by independence of the remaining bits.

Launch the script in $\sum_x\sqrt{\pi_x}|x\rangle$ on the support of $\pi$. The unitary $W$ applies $Z^{x_1}$ to the port and rotates the script left by one. Compare two devices using the same initial state.

* The **block device** applies $W$ immediately after the laboratory control at each multiple of $L$, with no private action on the other ticks.
* The **fractional device** applies $W^{1/L}$ after every control. Use the spectral phases of $W$ in $(-\pi,\pi]$ for all powers, so $L$ repetitions give $W$ exactly.

For any terminal tick, including an incomplete block, the absolute difference of any laboratory event probabilities is at most
$$
 \boxed{\displaystyle C(A)s,\qquad
 D=1+2A,\quad P=2+D,\quad
 C(A)=\frac56 D P(P+2)+D^2(P+1)^2 .} \tag{1}
$$
The constant is a sufficient bound. It can be conservative. The proof makes no assumption about implementation cost or locality of a fractional power.

## 2 · Ideal trajectories in the script basis

It suffices by linearity to start the laboratory in a pure state. Write a vector as $\xi=\sum_x\sqrt{\pi_x}|x\rangle\xi_x$. Use

```math
 \|\xi\|_{r,\pi}=\left(\sum_x\pi_x\|\xi_x\|^r\right)^{1/r},
 \qquad r=1,2,\qquad
 \|\xi\|_{\infty,\pi}=\max_{\pi_x>0}\|\xi_x\|.
```

The case $r=2$ gives the Hilbert norm. Both $W$ and $W^{-1}$ preserve all these norms by rotation invariance. Let $G=W-I$. On the initial vector $\psi$ the coordinates are identical, so $`\|G\psi\|_{r,\pi}\le2s^{1/r}`$.

For any laboratory contraction $T$ and $`\|\xi\|_{\infty,\pi}\le1`$,

```math
 \|[W,T]\xi\|_{r,\pi}\le 2s^{1/r}.
```

Indeed the commutator vanishes on head bit zero and has norm at most two on head bit one before rotation. If a contraction $V$ is $I+\delta T$ with $`\|T\|\le1`$, the commutator bound for $V$ gains the factor $\delta$. For a general contraction take weight $\delta=1$ and use $T=V$ directly. Consequently any trajectory from $\psi$ computed with exact $W^{\pm1}$ gates and laboratory contractions of total weight $a_0$ satisfies

```math
 \|\xi\|_{\infty,\pi}\le1,\qquad
 \|G\xi\|_{r,\pi}\le 2(1+a_0)s^{1/r}. \tag{2}
```

Apply $GV=VG+[W,V]$ at each laboratory gate. The other gates commute with $G$. This works unchanged on reversed products of adjoints. It will be used only for ideal trajectories.

## 3 · One conjugated gate

Set $F=W^u-I$ for $0\le u\le1$. Spectral calculus gives

```math
 \|F\xi\|_{2,\pi}=\|F^\dagger\xi\|_{2,\pi}\le\|G\xi\|_{2,\pi},
 \qquad F=uG+R,\qquad |R|\preceq\tfrac13 |G|^2 .
```

For phase $\theta\in(-\pi,\pi]$, the first bound follows from monotonicity of sine on $[0,\pi/2]$. For the second, the error of linear interpolation of $e^{iu\theta}$ between $0$ and $1$ has modulus at most $u(1-u)\theta^2/2$. This follows by Taylor expansion of both endpoints about $u$ with the second derivative bounded by $\theta^2$. Since $|e^{i\theta}-1|\ge2|\theta|/\pi$, the resulting coefficient is at most $\pi^2/32<1/3$. In particular

```math
 |\langle\chi,R\xi\rangle|\le
 \tfrac13\|G\chi\|_{2,\pi}\|G\xi\|_{2,\pi}
```

by Cauchy–Schwarz in the spectral decomposition.

Let $V$ have weight $\delta$ as above and let $K=W^{-u}VW^u-V$. In either representation of $V$,
$$
 K=\delta(F^\dagger T+TF+F^\dagger TF).
$$
Suppose $\xi,\chi$ obey (2) with coefficients $`p_*,q_*`$ in place of $2(1+a_0)$ respectively. The vector $T\xi$ obeys the same estimates with $`p_*+2`$, and $T^\dagger\chi$ with $`q_*+2`$. Grouping $TF+F^\dagger TF=W^{-u}TF$ gives

```math
 \|K\xi\|_{2,\pi}\le2\delta(1+p_*)\sqrt{s},\qquad
 \|K^\dagger\chi\|_{2,\pi}\le2\delta(1+q_*)\sqrt{s}. \tag{3}
```

In the scalar pairing with $TF$, the part $uTG$ is bounded by $`p_*s`$ using the weighted first norm against $`\|T^\dagger\chi\|_{\infty,\pi}\le1`$. The remainder is bounded by $`(q_*+2)p_*s/3`$. Similarly the pairing with $F^\dagger T$ costs $`q_*s+(p_*+2)q_*s/3`$. The last term costs $`p_*q_*s`$ by the two Hilbert norms. Summing yields

```math
 |\langle\chi,K\xi\rangle|
 \le \tfrac53\delta s(p_*+q_*+p_*q_*). \tag{4}
```

This step uses the absence of direct access to the private script.

## 4 · From one gate to any terminal event

Write $S=W^{1/L}$. In a block of $\ell\le L$ visits, locally renumbering the controls,
$$
 S V_\ell\cdots S V_1
 =S^\ell (S^{-(\ell-1)}V_\ell S^{\ell-1})\cdots(S^{-1}V_2S)V_1 .
$$
For a full block the left factor is exactly $W$. At the terminal partial block the remaining $W^{\ell/L}$ conjugates the terminal observable. For an effect $E$ use the contraction $2E-I$, so the probability difference is half the difference of expectations of this observable.

Consider the entire product for that expectation, with forward evolution, the observable, then reversed adjoints. Between the two devices the exact $W^{\pm1}$ gates agree. Each changed gate is a conjugation of the form in Section 3, including the reversed controls and the central observable. The control weights occur twice and the observable has weight one. Their sum is at most $D$.

Number the gates in application order. At position $i$ let $\xi_i$ be the ideal prefix acting on $\psi$ and $\chi_i$ the adjoint of the ideal suffix acting on $\psi$, both excluding gate $i$. Put

```math
 p_i^*=2\left(1+\sum_{\ell<i}\delta_\ell\right),\qquad
 q_i^*=2\left(1+\sum_{\ell>i}\delta_\ell\right)
```

using weights in this full product and zero for exact common gates. Equation (2) applies. For $i\le j$ we have $`p_i^*+q_j^*\le2P`$ and $`p_i^*q_j^*\le P^2`$.

Expand the difference of the products once with ideal prefixes and actual suffixes. In each resulting term expand the difference between the actual and ideal suffix with actual gates up to its changed position and ideal gates after it. This gives exactly the single terms $\langle\chi_i,K_i\xi_i\rangle$ and the pair terms

```math
 \langle K_j^\dagger\chi_j,\ U_{j-1}\cdots U_{i+1}K_i\xi_i\rangle,\qquad i<j,
```

where the intervening $U$ are actual contractions. The singles cost at most $(5/3)Ds(2P+P^2)$ by (4). Each pair costs at most $4\delta_i\delta_j s(1+P)^2$ by (3) and the arithmetic–geometric mean inequality. Since $`\sum_{i<j}\delta_i\delta_j\le D^2/2`$, dividing the total by two proves (1).

## 5 · Comparison with independent flips

For completeness, move each flip in a complete block to its last tick. Moving one flip past a control costs at most $`\|[Z,V_j]\|\le2\delta_j`$ in operator norm and hence at most that much in event probability. At most $L$ independent opportunities for a preceding flip occur in the block of each control, so the expected cost is at most $2ALp$. Discarding flips in the terminal incomplete block costs at most $Lp$ by a union bound. There are at most $B$ complete blocks. Their independent parities give precisely the unconditioned block device after tracing the rotated script. Conditioning the script on at most $k$ ones changes any block-device probability by at most the excluded probability.

Thus the fractional device with that conditioning has total error at most

```math
 (2A+1)Lp+C(A)s+\Pr\{\mathrm{Bin}(B,s)>k\}.
```

Omit the last term for the full script. In particular for $p=\lambda/N$, fixed $A$ and no truncation, the upper bound is at most $(2A+1+C(A))\lambda(1/B+1/N)$. This is a sufficient accuracy estimate in the stated access model. It uses no approximation to a fractional power on the whole joint space.
