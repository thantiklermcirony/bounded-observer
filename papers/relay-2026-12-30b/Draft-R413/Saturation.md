# When enough different records force the full law

**Daniel John Murray · Bounded Observer R413 · 30 December 2026 · Mathematical draft for review**

[Study guide](README.md) · [Extension theorem](Extension.md) · [Lean count](Closure.lean) · [Checks](saturation.py) · [Transcript](saturation.txt)

A system with total weight four can pass every pair comparison and still break the full exchange law. Show that it has **ten** independent records and the ambiguity disappears. Find just nine and it can persist. The number measures independent responses to comparisons. It counts neither particles nor spatial dimensions.

## 1. The threshold

Let $W(1)=N$ be a known positive integer. Keep the actual scale of this quantity. Assume the order-two clause on arbitrary mixtures, either globally or through the [exact extension theorem](Extension.md). Let $R$ denote the rank of the ordinary kernel $`W(u^*v)`$. A lower bound from a subtable suffices.

**Theorem.** If $R>(N-1)^2$, the full exchange law follows. If $R>(N-1)^2+1$ there is a single simple block of size $N$. The first cutoff is sharp for every $N\ge3$. For $N=1,2$ two travellers suffice without a rank measurement.

By [R411](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/relay-2026-12-30/Draft-R411/Pair.md), the simultaneous image algebra is a direct sum of distinct simple blocks of sizes $n_j$. The density $\rho_j$ giving the return on each block has all eigenvalues at least one. Write $s=\sum n_j$. Then

```math
 R=\sum_j n_j^2 \le s^2,\qquad s\le \sum_j\mathrm{Tr}\,\rho_j=N .
```

The strict rank test forces the integer $s=N$. With no excess weight available, **each eigenvalue equals one**. The resulting ordinary trace obeys the full law. The final counting implication is checked in [Lean](Closure.lean). If at least two blocks occur, the maximal sum of squares at fixed total size is $(N-1)^2+1$, achieved by sizes $N-1,1$ when $N\ge2$.

For sharpness take $m=N-1\ge2$, the full algebra $M_m$ and $\rho=(N/m)I$. This passes order two at total $N$ and has rank $m^2$. The multiplicity $N/m$ is fractional. No ordinary trace on a representation can have this value on a minimal projection. Indeed any trace realization kills exactly the same zero-norm mixtures and hence factors through this algebra. Unitary generators suffice, as below.

## 2. A sharp test with imperfect measurements

Assume the records are unit vectors for the normalized kernel $`G(u,v)=W(u^*v)/N`$, as for unitary words. Set $r=(N-1)^2$, $N\ge3$, and select $r+1$ records. A sufficient condition is
$$
 \max_{i\ne j}|G_{ij}|<1/r. \tag{1}
$$
A zero combination would have a coefficient of largest modulus. Pair with the corresponding vector to obtain a strict contradiction by the triangle inequality. With measurement error at most $e$ in complex modulus, use $\max_{i\ne j}|\widehat G_{ij}|+e<1/r$. More generally a Hermitian measured subtable of size $t>r$ with smallest eigenvalue greater than $te$ works even without unit diagonals, since the operator error is at most $te$.

**Why equality matters.** Use the unitary frame of [Horn et al., Theorem 6, equation 39](https://arxiv.org/pdf/quant-ph/0501021#page=8) in the special case of $r+1$ unitaries, transposed and rephased. See also [Scott, equations 5.9–5.10](https://arxiv.org/pdf/0711.1017#page=14). With $F_m$ the normalized Fourier matrix, $\zeta=\exp(2\pi i/(r+1))$, take

```math
 U_j(a,b)=F_m(a,b)\,\zeta^{j(ma+b+1)}
 \quad (0\le a,b<m,\quad 0\le j\le r).
```

The phases separate by row and column, so the matrices are unitary. Their normalized trace overlaps off the diagonal are
$$
 \frac1m\mathrm{Tr}(U_j^\dagger U_\ell)
 =\frac1r\sum_{k=1}^r\zeta^{(\ell-j)k}=-1/r .
$$
Their Gram matrix has rank $r$, so they span $M_m$. Taking these words in the fractional example above realizes the boundary exactly. For the ordinary trace on $M_N$, choose $r+1$ distinct members of the orthogonal shift and clock matrix basis $X^a Z^b$. Here $X$ is a cyclic shift and $Z$ multiplies basis element $j$ by $\exp(2\pi i j/N)$. A nonidentity power product has zero trace by its shift or a root sum. Thus the target Gram matrix is identity. Both constructions may include the idle word by multiplying each list on the left by the adjoint of its first member.

If data come from this orthogonal target, every error $e<1/(2r)$ guarantees acceptance under the conservative test. At $e=1/(2r)$ the midpoint table is compatible with both constructions. No decision using **just these entries**, the pair premise, the unit norms and $N$ can distinguish them at this error. The frame and the coherence inequality are established mathematics. Their use here identifies the noise threshold for this specific inference.

For example at $N=4$ the ten-record threshold is $1/9$ for true normalized overlaps. With exact unit norms, an orthogonal target is protected against arbitrary errors strictly below $1/18$. This does not make a noisy verification of the pair premise exact.

## 3. If the pair comparison itself has slack

There is a sharp difference between relative and additive errors. Let $W(1)=d>0$. In the pair test write $D=G_{\rm raw}\otimes G_{\rm raw}$ using the unnormalized Gram form and $C$ for the cross form $`W(b^*e\,a^*c)`$ between the two permutations. Assume $G_{\rm raw}$ is positive and that for **all** coefficient vectors
$$
 |h^\dagger Cj|\le K\sqrt{h^\dagger Dh}\sqrt{j^\dagger Dj},\qquad K\ge1 .
$$
Require the reverse block to be the adjoint. Then $KW$ satisfies the ordinary pair test exactly. Its diagonal blocks scale by $K^2$ and its cross blocks by $K$. The result applies also to finite input using the depth for total $Kd$ or the observed rank stop. This relative hypothesis still enforces every exact zero relation.

Suppose $R>(N-1)^2$ and $`Kd<N+1`$. The count again gives $s=N$, so $Kd\ge N$. Removing the excess density from $KW$ leaves an ordinary trace $W_0$ **on the very same operations**. For every product of contractions,
$$
 |W(w)-W_0(w)|\le d-N/K+N(1-1/K).
$$
Indeed $W-W_0/K$ is a positive density of mass $d-N/K$. The bound does not grow with the number of operations. For $K=1$ and $`N\le d<N+1`$ the exact worst unnormalized error is $d-N$, already reached at idle. The normalized error is at most $2(d-N)/d$ by the triangle inequality.

For $d=N$ sharpen the unnormalized bound to $2(N-1)(1-1/K)$. Each density eigenvalue is at least $1/K$. Their deviations from one sum to zero, so at most $N-1$ negative terms contribute and the trace norm is twice the total deficit. For $N\ge2$ take a single full block with $N-1$ eigenvalues $1/K$ and the last $N-(N-1)/K$. A diagonal sign unitary attains the bound against the indicated trace. Any such $K>1$ admits a violation of the exact law. No claim is made about the best fit over other dynamics.

**Why a tolerance on entries is different.** Start with a full matrix trace $W_0$ of size $N\ge2$, append an inequivalent scalar character $\chi$ and set

```math
 W_t=(1-t)W_0+tN\chi,\qquad 0<t<1/N .
```

Use unitary generators with a full simultaneous span. One additional command acting as $I$ and $-1$ respectively isolates the scalar projection by subtraction from idle and division by two. This ordinary positive account has total $N$ and returns within $2Nt$ of $W_0$ at **every** word. Pair entries converge uniformly too, since each contains at most two factors bounded by $N$. Yet the projection has weight $tN<1$, violating the pair test for two copies of it. Even arbitrarily good entrywise precision and large rank cannot create the required relative premise. A finite apparatus must justify that premise separately.

## 4. The best rank cutoff at each order

Conditionally on the [R411 fixed-order classification](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/relay-2026-12-30/Draft-R411/Weights.md), the preceding arithmetic extends. Put $b=k-1$ and $H=\lfloor(N-1)/b\rfloor$. If $H<2$, order $k$ already suffices. Otherwise the **largest possible rank of a failure of the full law** passing order $k$ at total $N$ is

```math
 \max_{h\in\{2,H\}}\{h^2+(N-1-bh)^2\}.
```

Call a block ordinary if its density is a positive integer times identity. Let $h$ be the total size of all remaining blocks. A lone exceptional scalar is impossible at integer total. Hence a failure has $h\ge2$. All exceptional eigenvalues are at least $b$, with at least one strict. Their total mass is an integer, so is at least $bh+1$. The sum of squared sizes is at most $h^2$ on these blocks and $(N-1-bh)^2$ on ordinary ones. This convex quadratic takes its maximum at an endpoint. For every allowed $h$, use one block of size $h$ with eigenvalues $b+1,b,\ldots,b$, and an ordinary block of size $N-1-bh$ if positive. Choose independent generators for the full direct sum. This realizes the stated rank and is noncentral. At $k=2$ the maximum is $(N-1)^2$.

The [enumeration](saturation.py) checks the optimization over size partitions, the frame boundaries and the two slack examples on synthetic models. The weight classification, operator construction and physical premises remain separate from the three Lean statements in [Closure](Closure.lean).
