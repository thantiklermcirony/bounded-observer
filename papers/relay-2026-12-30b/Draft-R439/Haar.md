# How a mixed environment can imitate fresh noise

**Daniel John Murray · Bounded Observer R439 · Written theorem for review**

[Guide](README.md) · [Related work](Context.md)

An examiner can keep a quantum record of every interaction within a laboratory of dimension $d$. A simulator starts with a private register of dimension $m$ in a state uniform on an $r$-dimensional subspace. We show that **the product $mr$** controls a sufficient size for approximating independent Pauli noise, up to polynomial factors in the duration and accuracy. The proof must control what the experiment has already done to that register.

## 1 · Statement

Fix $n\ge1$, $0<\varepsilon<1$ and a list of $J\ge1$ closed examiners specified before constructing the simulator. Each examiner has total dimension at most $d$, including the port, all stored information and any program. Each applies a fixed laboratory unitary at each tick. The argument also works for a prescribed sequence of such unitaries. The ideal noise step is
$$
\mathcal P(Z)=\sum_{i=1}^4 p_i S_i Z S_i^\dagger ,
$$
with the four Pauli choices on the port extended by identity. Apply the examiner's unitary before each noise step. There is no external record during the run. The initial laboratory state may be arbitrary, independent of the simulator. Any terminal measurement is allowed.

Use ordinary trace, Hilbert–Schmidt norm $`\|\cdot\|_2`$, and distance $`D(X,Y)=\|X-Y\|_1/2`$, also on subnormalized states. Define
$$
a=\varepsilon/(8n),\qquad L=5n/a^2,\qquad
B=\ln(4Jn^2)+2d\ln(1+16/\varepsilon).
$$
Take integers $m\ge2$, $1\le r\le m$ satisfying the conservative bound

```math
mr\ \ge\ \max\{16d/a^2,\ 196608\,L^3 B\}.
```

One fixed repeated unitary with private dimension $nm$ achieves distance at most $\varepsilon$ from the ideal laboratory state at **every** terminal tick through $n$, simultaneously for every listed examiner and every input. The private launch is uniform on a rank-$`r`$ subspace with a definite clock position. For $r=m$ the **entire** private launch, including the clock, can instead be maximally mixed.

For prescribed pure inputs only, one per listed examiner, a simpler sufficient pair of conditions is $mr\ge16d/a^2$ and $m\ge48a^{-2}\ln(2Jn^2)$. The proof below explains why obtaining the stronger uniform statement takes additional work.

## 2 · A single random step

Partition the private space into four orthogonal projectors $P_i$ summing to identity. Round the desired ranks $mp_i$ down and distribute the leftover units to the largest fractional parts. Write $u_i=\mathrm{rank}(P_i)/m$, so $|u_i-p_i|\le1/m$. Draw a Haar unitary $V$ on the private space, set $\Pi_i=VP_iV^\dagger$, and use the unitary
$$
W_V=\sum_i S_i\otimes\Pi_i .
$$
Consider a fixed positive joint input $X$ of trace at most one and $X\preceq I/r$. Let $`Z=\mathrm{Tr}_M X`$, $`\rho=\mathrm{Tr}_{\rm lab}X`$ for private register $M$. Write $`Y_V,\rho'_V`$ for the respective marginals after the step.

For the swap $F$ on two private copies the second moment is
$$
\mathbb E(\Pi_i\otimes\Pi_j)
=u_i u_j I+\gamma_{ij}(F-I/m),\qquad
\gamma_{ij}=\frac{m}{m^2-1}(u_i\delta_{ij}-u_i u_j).
$$
The Haar average lies in the span of identity and swap by [Collins and Śniady, §§2.1–2.2](https://arxiv.org/pdf/math-ph/0402073#page=3). Its traces against those two matrices are $m^2u_i u_j$ and $m u_i\delta_{ij}$, fixing both coefficients.

**Laboratory error.** Orthogonality of the projectors removes cross terms in the private trace. With $`T_i=\mathrm{Tr}_M[(I\otimes(\Pi_i-u_i I))X]`$,

```math
Y_V=\sum_i S_i(u_i Z+T_i)S_i^\dagger,\quad
\mathbb E\|T_i\|_2^2
=\gamma_{ii}\left(\mathrm{Tr}\,X^2-\mathrm{Tr}\,Z^2/m\right)
\le\frac{m}{4r(m^2-1)} .
```

Indeed each laboratory matrix entry is the trace of a private block against the centered projector. The swap term sums the squared block norms. The identity term subtracts the squared block traces divided by $m$. Define $e(V)=D(Y_V,\mathcal P(Z))$. Since $`\mathrm{Tr}\,X^2\le1/r`$ and $`\|T_i\|_1\le\sqrt d\|T_i\|_2`$,

```math
\mathbb E\,e(V)
\le \sqrt{\frac{dm}{r(m^2-1)}}+\frac2m
\le4\sqrt{\frac d{mr}} .
```

**Private purity.** Put $`A_{ij}=\mathrm{Tr}_{\rm lab}[(S_j^\dagger S_i\otimes I)X]`$. Then $A_{ii}=\rho$, $A_{ji}=A_{ij}^\dagger$, and

```math
\rho'_V=\sum_{ij}\Pi_i A_{ij}\Pi_j .
```

The matrix of blocks $[A_{ij}]$ is positive, by taking the laboratory trace of the block matrix with entries $(S_i\otimes I)X(S_j^\dagger\otimes I)$. Its two-index compressions give $`A_{ij}=\sqrt\rho\,C_{ij}\sqrt\rho`$ for contractions $C_{ij}$, using the inverse on the support of $\rho$ only. Equivalently, positivity gives $|x^\dagger A_{ij}y|^2\le(x^\dagger\rho x)(y^\dagger\rho y)$. Hence

```math
\|A_{ij}\|_2^2=\mathrm{Tr}(\rho C_{ij}\rho C_{ij}^\dagger)
\le\mathrm{Tr}\,\rho^2,\qquad |\mathrm{Tr}\, A_{ij}|\le1 .
```

Here the first bound is Hilbert–Schmidt Cauchy–Schwarz. The blocks of $`\rho'_V`$ have disjoint row-column positions relative to the partition. Applying the same second moment to each squared norm gives

```math
\begin{aligned}
\mathbb E\mathrm{Tr}[(\rho'_V)^2]
&=\sum_{ij}\mathbb E\mathrm{Tr}(\Pi_i A_{ij}\Pi_j A_{ij}^\dagger)\\
&=\sum_{ij}\left[u_i u_j\|A_{ij}\|_2^2+
\gamma_{ij}\left(|\mathrm{Tr}\,A_{ij}|^2-\|A_{ij}\|_2^2/m\right)\right]\\
&\le\mathrm{Tr}\,\rho^2+3/m .
\end{aligned}
```

The last line uses $\sum_{ij}|\gamma_{ij}|\le2m/(m^2-1)\le3/m$.

## 3 · Concentration and a trap

For a real $b$-Lipschitz function of $V$ in Hilbert–Schmidt distance, [Meckes and Meckes, Corollary 17](https://arxiv.org/pdf/1210.2681#page=13) give
$$
\Pr[f\ge\mathbb E f+t]\le\exp[-mt^2/(12b^2)] .
$$
Always $e$ is $2$-Lipschitz. Indeed $W_V$ is a conjugate of $W_I$, so $`\|W_V-W_{V'}\|_\infty\le2\|V-V'\|_2`$. For any such pair write $D_{\rm joint}$ for the distance of the two joint outputs. Expanding the difference into two terms and using trace-norm Cauchy–Schwarz gives

```math
|e(V)-e(V')|\le D_{\rm joint}
\le\|(W_V-W_{V'})\sqrt X\|_2 .
```

The crude bound and the mean estimate already handle prescribed inputs. The probability of $e>2a$ at any specified step, conditional on its earlier history, is at most $\exp(-ma^2/48)$. A union bound over $Jn^2$ choices of examiner, clock offset and step, then trace-distance contraction, gives the simpler result in §1.

The condition $X\preceq I/m$ by itself cannot justify a Lipschitz bound of order $1/\sqrt m$. For even $m$, swap a pure laboratory register into a maximally mixed private one. Keep a port in $|+\rangle$. The resulting $X$ is the product of that port, a maximally mixed laboratory register and a pure private state $|0\rangle$. For equally ranked $I,Z$ choices, $e(V)=|\langle0|\Pi_I|0\rangle-1/2|$. This value can vary by $1/2$ under a rotation on just two dimensions. The overlap is a ratio of the sum of the first $m/2$ independent mean-one exponentials to the sum of all $m$, by normalizing a complex Gaussian vector. Its fluctuations are of order $m^{-1/2}$. This example concerns a general joint history.

## 4 · Uniform control by trimming the private marginal

Suppose now $`\|\rho\|_\infty\le L/r`$. Then

```math
\begin{aligned}
D_{\rm joint}
&\le \sum_i \sqrt{\mathrm{Tr}[\rho(\Pi_i(V)-\Pi_i(V'))^2]}
\le 8\sqrt{L/r}\,\|V-V'\|_2,\\
\|\rho'_V\|_\infty&\le4L/r .
\end{aligned}
```

For the first line each projector changes by at most $`2\|V-V'\|_2`$ in Hilbert–Schmidt norm. For the second, bound the quadratic form by $`(L/r)(\sum_i\|\Pi_i x\|)^2\le4(L/r)\|x\|^2`$. The function $`f(V)=\mathrm{Tr}[(\rho'_V)^2]`$ consequently has Lipschitz constant at most $128(L/r)^{3/2}$, since

```math
|f(V)-f(V')|\le 2D_{\rm joint}(\|\rho'_V\|_\infty+\|\rho'_{V'}\|_\infty).
```

For a fresh independent Haar draw, except with probability at most
$$
\exp[-mr a^2/(768 L)]+\exp[-mr/(196608 L^3)]
\le 2\exp[-mr/(196608 L^3)],
$$
we have both $e(V)\le2a$ and $`\mathrm{Tr}[(\rho'_V)^2]\le\mathrm{Tr}\,\rho^2+4/r`$. Use deviations $a$ and $1/r$, with $3/m\le3/r$.

For analysis only, start a second trajectory equal to the real one. After each step compress its joint output on both sides by $I\otimes P$, where $P$ retains private marginal eigenvalues at most $L/r$. Do not renormalize. No such operation occurs in the simulator. The comparison trajectory keeps $X\preceq I/r$, since it starts there and undergoes unitaries and projections. Its private marginal starts with purity $1/r$. Laboratory unitaries leave that marginal unchanged. Compression only lowers its purity. Thus, until a deviation occurs, private purity just before any cut is at most $(1+4n)/r\le5n/r$.

At each cut the lost trace is at most $`(r/L)\mathrm{Tr}[(\rho'_V)^2]\le5n/L=a^2`$. The joint distance caused by the cut is at most $a$. Indeed for a projector $Q$, expanding $X-QXQ=(I-Q)X+QX(I-Q)$ and factoring through $\sqrt X$ gives $D(X,QXQ)\le\sqrt{\mathrm{Tr}[(I-Q)X]}$ for trace at most one. Consequently after $j$ ticks the true and comparison trajectories differ by at most $ja$. The laboratory marginal of the latter differs from the ideal by at most $j(2a+a)$, by stepwise contraction. The actual error is at most $4na=\varepsilon/2$.

## 5 · One unitary and all inputs

Draw $n$ independent partitions as above, one for each clock position. Use a single interaction
$$
\sum_{s=0}^{n-1}|s+1\bmod n\rangle\langle s|\otimes W_{V_s}.
$$
It is unitary. From any fixed clock offset the first $n$ positions use distinct independent draws. Conditional estimates therefore hold along each comparison trajectory, even though different offsets, examiners and inputs share the same list. The proof conditions only on preceding draws in the trajectory being bounded.

For each laboratory take an $\varepsilon/8$-net of unit vectors in Euclidean distance of size at most $(1+16/\varepsilon)^{2d}$, by packing disjoint balls of half that radius. The probability of any first deviation on this finite collection of trajectories is at most
$$
2Jn^2(1+16/\varepsilon)^{2d}\exp[-mr/(196608L^3)]\le1/2 .
$$
Fix a successful list. For a nearby pure input each of the two physical output channels changes by at most $\varepsilon/8$ in distance. Convexity extends the claim to every mixed input. This last step compares the actual and ideal channels directly, avoiding any continuity assumption on the analysis cuts. The result holds for any terminal measurement by trace distance. For $r=m$, averaging the valid clock offsets gives the stated maximally mixed launch.

There is no random resampling during operation. The choice of partitions is an existence argument for a fixed device. No bound on gate complexity, on outside reference systems beyond $d$, or on behavior past the specified horizon is implied.
