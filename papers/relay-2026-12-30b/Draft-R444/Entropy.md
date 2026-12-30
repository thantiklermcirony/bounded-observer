# A single laboratory tests the whole launch spectrum

**Daniel John Murray · Bounded Observer R444 · Written lower bound for review**

[Main theorem](Main.md) · [One laboratory in R443](../Draft-R443/Code.md) · [Budget duality](../Draft-R442/Dual.md) · [Finite scalar proofs](Tail.lean) · [Lean report](Tail-log.txt)

A mixed private launch can give a reversible device more ways to leave distinct records. The number of available directions matters. So does the probability concentrated in each direction. Different prefix tests put simultaneous constraints on those probabilities.

## 1 · Claim and access

Use the [R443 closed laboratory](../Draft-R443/Room.md) with the port, clock, program and all other working registers counted. The binary target has quiet maps

```math
 K_{i,N}=\sqrt{p_{i,N}}\,|i\rangle\langle i|,\qquad
 p_{i,N}=2^{-d_i/N},\qquad i=0,1,\quad d_i\ge0 .
```

The visible time flag begins quiet. The final effect can select quiet and a laboratory subspace at any chosen prefix. All event probabilities include the flag probability. The replacement uses a private space of dimension $m_N$ with initial density matrix $\sigma_N$, independent of the laboratory and common to all its programs. Its evolution is closed. No party has access to an extra purifying register.

Write $h_2$ for binary entropy, $d(z)=(1-z)d_0+zd_1$, and

```math
 R_u=\max_{0\le x,z\le1,\ xd(z)\le-\log_2 u} x h_2(z),
 \qquad g(u)=\min(b,R_u),\qquad 0<u<1 .
```

Here $b\ge0$ is the allowed laboratory log dimension rate. Let $a$ be an upper bound on $\limsup_N N^{-1}\log_2 m_N$. One sequence of fixed laboratory designs forces the following inequalities whenever the upper limit of the worst event error $\epsilon_N$ is at most $0<\epsilon<1$.

```math
 \boxed{\displaystyle
 2a\ge g(\epsilon),\qquad
 \liminf_N\frac{S(\sigma_N)}N\ \ge\
 \int_\epsilon^1 [g(u)-a]_+\,du .}
```

In particular any upper entropy budget $s$ in bits per visit must be at least the displayed integral. We use $`[y]_+=\max(y,0)`$. The terminal effect may depend on the proposed replacement.

## 2 · A finite test with equal quiet eigenvalues

Use the simultaneous program construction of [R443](../Draft-R443/Code.md). Complete dephasing permits deterministic lists. The programs are pairs $(n,k)$ with $1\le n\le N$ and $0\le k\le n$. With a label register of dimension $L$, select
$$
 L_{nk}=\min\left(L,\binom nk\right)
$$
distinct words of length $n$ containing exactly $k$ ones, for example the first such words in the [rank ordering](Rank.lean). The lab starts in the chosen program, clock zero, port zero and a uniform pure superposition over these $L_{nk}$ labels. Pad unused labels and trailing word positions by zeros.

At position $j-1$ of an $N$-cycle clock, flip the port if the current word bit $w_j$ differs from $w_{j-1}$, taking $w_0=0$. Advance the clock. This is one fixed permutation controlled by program and label, including on unexpected port inputs. The lists specify its action. There is no separate memory supplied during a run. With $J=\sum_{n=1}^N(n+1)$ programs, the total visible dimension including the time flag is $2(N+1)NJL$. For $b>0$ choose $L=\lfloor2^{bN}/(2(N+1)NJ)\rfloor$ for sufficiently large $N$. Thus $\log_2 L/N\to b$. Gate synthesis cost is outside the model.

Stop at tick $n$. Every word in the selected list has the same quiet probability
$$
 q_{nk}=2^{-[(n-k)d_0+kd_1]/N}.
$$
Any two distinct words disagree at some tick, where complete dephasing removes their mutual coherence. The target quiet block is therefore $q_{nk}/L_{nk}$ times a projection of rank $L_{nk}$. This calculation includes any final port bit and the known clock and program.

Write $m=m_N$ and list the launch eigenvalues $\lambda_1\ge\cdots\ge\lambda_m\ge0$, including zeros. For each of the first $K$ launch eigenvectors the entire experiment begins pure. Projection onto the terminal quiet flag leaves one possibly unnormalized joint vector. Its laboratory support has dimension at most $m$ by tracing out the private register. The span of these supports has dimension at most $mK$. Test for quiet and the complement of that span. The reference event has probability at least $`q_{nk}(1-mK/L_{nk})_+`$. Only the remaining eigenvectors can contribute to the replacement event. Thus for every $0\le K\le m$,

```math
 \boxed{\displaystyle
 \sum_{j>K}\lambda_j\ \ge\
 \max_{n,k}\left[q_{nk}\left(1-\frac{mK}{L_{nk}}\right)-\epsilon_N\right]_+.} \tag{1}
```

No eigenvector is measured or selected in the device. This is a linear decomposition of its statistics. All programs constrain the very same spectrum.

**Finite entropy certificate.** If the right side of (1) is positive at $K=m$, that dimension is impossible. Otherwise denote the right side by $f(K)$ and raise $f(0)$ to one. It is decreasing in the weak sense and convex on the integer grid, being a maximum of decreasing affine functions and zero. Raising the left endpoint preserves convexity. Then
$$
 \nu_j=f(j-1)-f(j),\qquad 1\le j\le m
$$
is a decreasing probability list. Its first $K$ entries sum to $1-f(K)$, at least the sum of the first $K$ launch eigenvalues. Consequently $S(\sigma_N)\ge H(\nu)$. To see this directly, for any $t$ the sum $`\sum_j(\lambda_j-t)_+`$ is the maximum over $K$ of the first $K$ entries summed minus $Kt$. This is at most the corresponding sum for $\nu$. Integrate this inequality against $dt/(t+\eta)$ on $[0,1]$ and let $\eta\downarrow0$. The integrated scalar function differs from $(y+\eta)\ln(y+\eta)$ by an affine function of $y$, whose contributions cancel. This proves the entropy inequality including zero entries.

## 3 · How much probability must remain below each threshold?

Assume $b>0$ and put $`r_*=\min(b,1)`$. For $0\le r\le1$ define
$$
 C(r)=\min_{0\le x,z\le1,\ xh_2(z)\ge r} xd(z).
$$
It is nondecreasing and continuous in the interior by [budget duality](../Draft-R442/Dual.md). At zero it is right-continuous since $0\le C(r)\le r d(1/2)$.

For any $x>0,z$ choose $n/N\to x$ and $k/n\to z$. The type count gives $\log_2 L_{nk}/N\to\min(b,xh_2(z))$ and $q_{nk}\to2^{-xd(z)}$. The count follows, for example, from
$$
 (n+1)^{-1}2^{n h_2(k/n)}\le\binom nk\le2^{n h_2(k/n)}
$$
by noting that $k$ is a mode of the binomial law with parameter $k/n$.

If $`2a<g(\epsilon)`$, choose a maximizing pair for $R_\epsilon$ and shorten its prefix slightly. This yields $2a<\min(b,xh_2(z))$ and $2^{-xd(z)}>\epsilon$. At $K=m$ the ratio $m^2/L_{nk}$ vanishes. Equation (1) contradicts zero remaining mass. More generally taking $`K=\mathrm{rank}\,\sigma_N`$ gives

```math
 \liminf_N N^{-1}\log_2(m_N\mathrm{rank}\,\sigma_N)\ge g(\epsilon)
```

by the same argument on any smaller-rate subsequence.

Now define
$$
 T_N(v)=\sum_{j:\lambda_j\le2^{-Nv}}\lambda_j,\qquad v\ge0 .
$$
Choose $K$ to count the eigenvalues strictly above that threshold, so $K\le2^{Nv}$ and ties remain in $T_N(v)$. If $`a+v<r_*`$, choose $`a+v<r<r_*`$ and a minimizing pair for $C(r)$. Then $mK/L_{nk}\to0$ for the corresponding program. By (1), letting $r$ decrease to $a+v$ gives

```math
 \liminf_N T_N(v)\ \ge\
 f_\infty(v)=
 \begin{cases}
 [2^{-C(a+v)}-\epsilon]_+,&a+v<r_*,\\
 0,&a+v\ge r_* .
 \end{cases} \tag{2}
```

At and beyond the boundary the second line uses only nonnegativity. Equality of exponential rates does not ensure the vanishing rank ratio needed in the first line.

## 4 · Summing the constraints

For any step $\Delta>0$ and integer $k\ge1$,
$$
 S(\sigma_N)/N\ge\Delta\sum_{j=1}^k T_N(j\Delta).
$$
A positive eigenvalue contributes on at most $-\log_2\lambda_i/(N\Delta)$ levels. Zero eigenvalues contribute nothing. [Tail.lean](Tail.lean) checks the finite inequality in natural logarithms with spacing $N\Delta\ln 2$. Take the lower limit for each finite grid with $\Delta=1/k$, then let $k$ increase. Since $f_\infty$ is bounded, nonincreasing and vanishes beyond one, the resulting lower bound is $`\int_0^1 f_\infty(v)\,dv`$.

For $`y=a+v<r_*`$, the set of $u\in(\epsilon,1)$ with $g(u)>y$ has length $`[2^{-C(y)}-\epsilon]_+`$. Indeed $g(u)>y$ requires $u\le2^{-C(y)}$. Conversely if $u<2^{-C(y)}$, right continuity gives a rate just above $y$ and below $`r_*`$ whose cost remains below $-\log_2u$. A single equality point does not affect the length. At $`y\ge r_*`$ the set is empty, including on a plateau caused by the lab cap. Integrating the indicator in the other order gives

```math
 \int_0^1 f_\infty(v)\,dv=\int_\epsilon^1 [g(u)-a]_+\,du.
```

This proves the claim. For $b=0$ both bounds are immediate. With $d_0=d_1=0$ the entropy cost reduces to $`(1-\epsilon)[\min(b,1)-a]_+`$, providing a check against [R439](../Draft-R439/Main.md). The argument is a necessity result. Achievability is addressed in [Main](Main.md).
