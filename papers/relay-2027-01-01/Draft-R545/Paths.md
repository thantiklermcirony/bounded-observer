# Which futures have the records already decided?

**Daniel John Murray · Bounded Observer R545 · Exact finite histories**

[One-step endpoints](Interval.md) · [Prospective test](Validation.md) · [Constructive check](paths.py) · [Transcript](paths.txt)

Two devices agree each time we try an operation before or after a wait. They have done so on every count through yesterday. Is tomorrow's answer already determined?

If the only evidence is the list of agreement rates, **every possible finite continuation is still available** when size and starting state are unrestricted. Keep track of which earlier paths can be distinguished from one another and the situation changes. One can characterize exactly which continuations are possible, which individual future answers are fixed and when all future answers are fixed. The criterion can be evaluated on the comparisons alone.

## 1. What is being recorded

Assume a fixed repeatable unitary step $U$, a unitary probe $S$ and a fixed but unknown starting state $\rho$ on the same finite device. Reversal being inverse for these operations, a stable source and controlled comparisons are physical assumptions. The [One Law representation](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) provides one route to finite matrices under its own hypotheses. A general density matrix and access to coherent paths require separate justification. We impose **no upper bound** on the finite dimension and no stationarity of $\rho$.

For a pure input $\psi$ write
$$
 a_j=S U^j\psi,\qquad b_j=U^j S\psi,\qquad a_0=b_0=h.
$$
For a mixed input take $\psi$ to be a purification and extend both operations by identity on its reference. Only the original device need be controlled. Use the real inner product $`\langle x,y\rangle=\mathrm{Re}(x^*y)`$. The probability of the negative outcome in an equal coherent comparison is

```math
 p_j=\tfrac14\|a_j-b_j\|^2=\tfrac12(1-\langle a_j,b_j\rangle).
```

More generally comparing two named paths gives their real inner product by the same rule. Equivalently one may use the output matrices multiplying $\sqrt\rho$ with the real Frobenius inner product. No physical copies of a purification are required.

Free relative phases between paths would change the experiment. For different lengths the shorter branch needs controlled padding or an equivalent interferometer. An idle period that itself evolves the target must be included. The comparison controller and its labels are assumed separate from the unknown device. Measurements use fresh preparations. No assumption of a physical spatial coordinate or continuously readable clock is used.

**Why rates alone fail.** Choose any list $p_1,\ldots,p_K$ in $[0,1]$. Start at position zero of a cycle of length $K+1$, let $U$ shift by one, and let $S$ have diagonal signs or phases $s_j$ with $s_0=1$ and $`\mathrm{Re}\,s_j=1-2p_j`$. This realizes the entire list. Even if $S$ must square to identity, use a two-dimensional internal space in each position with reflection matrix having first row $(1-2p_j,2\sqrt{p_j(1-p_j)})$ and second row $(2\sqrt{p_j(1-p_j)},2p_j-1)$, starting in the first internal direction. A memory limit or a restriction on preparations changes this answer. See [the finite timer](Timer.md) and [the stationary result](Forecast.md).

## 2. An exact rule using only a table

For a horizon $K$ form the real symmetric comparison table $G$ on the labels $h,a_1,\ldots,a_K,b_1,\ldots,b_K$. A complete table is possible **if and only if**

1. $G$ is positive semidefinite with diagonal one.
2. In each single path family, shifting both indices by one leaves a comparison unchanged wherever both indices remain in the list. Thus each diagonal block with $h$ included is Toeplitz, meaning constant along each diagonal.

There is no shift condition on comparisons between families. For incomplete observations request a completion obeying these two conditions and all measured constraints. A probability interval gives two linear constraints on a table entry. The full set of future comparison probabilities follows by linear projection. For each one the set is a closed interval with both endpoints attained whenever the evidence is feasible. The constraints are convex and the matrices are bounded. A finite list of separate intervals need not describe the permitted joint outcomes. Keep a common table for simultaneous questions.

**Necessity.** The two sequences are unitary orbits of $h$ under $`SUS^*`$ and $U$, respectively. Their real Gram matrix has precisely these properties.

**Sufficiency with the same physical step and probe.** Factor $G$ into real unit vectors in dimension $`r=\mathrm{rank}\,G`$. Sending $a_j$ to $a_{j+1}$ for $`0\le j<K`$ preserves the Gram matrix. Every zero linear combination maps to zero, so this is an isometry on the span of the listed inputs. Extend it by orthonormal bases of the complements to an orthogonal matrix $A$. Do the same for the other list, giving $B$. Regard these as complex unitaries with real entries. On two copies of the vector space in a **direct sum** set
$$
 U=B\oplus A,\qquad S(x,y)=(y,x),\qquad \psi=(0,h).
$$
Then $SU^j\psi=(a_j,0)$ and $U^jS\psi=(b_j,0)$. Thus one fixed reversible device of dimension at most $2r$ realizes all comparisons, even with $S^2=I$. Orthogonality of the matrix entries as real vectors is not assumed. The factor two is an upper bound, not an assertion of minimality.

For a known smaller capacity this relaxation is safe for exclusions, but its endpoint devices can exceed that capacity. Also, the chosen evidence includes no separate measurements of $U^j\psi$ without the probe or of an arbitrary sequence with multiple probe insertions. Adding such comparisons can narrow the answer. The result is exact for the specified table.

For any given continuation through a finite $K$, the device just built continues indefinitely. The theorem does not say that a single finite device can realize every member of an infinite sequence of separately feasible tables. For an infinite consistent table, a common finite bound on Gram rank suffices by the same construction on the union of the spans. It is necessary by finite dimensionality after purification and realification.

## 3. When does an entire future become fixed?

Suppose the exact table through $M\ge1$ is given. For a family $a$ define its remaining length

```math
 r_a=\mathrm{dist}(a_M,\mathrm{span}\{a_0,\ldots,a_{M-1}\}).
```

It is the square root of a least-squares residual computed from the table. Use the corresponding definition for $b$. Call a family closed when its remaining length vanishes. Then the shift preserves its old span and acts there as a uniquely specified orthogonal map. Every future vector of that family is a fixed linear combination of the history. Otherwise all $M+1$ vectors of the family are independent. A first earlier dependence would already have stopped growth.

For $k=M+s$, $s\ge1$, the answer about $p_k$ is as follows.

| Observed families | When is $p_k$ fixed by this table? |
|---|---|
| Both closed | Always |
| Both still growing | Never |
| Only $b$ closed | Exactly when the known $b_k$ belongs to $`\mathrm{span}\{a_s,\ldots,a_M\}`$ |
| Only $a$ closed | The same rule after exchanging the lists |

A span with no entries is zero. Thus **all** counts have unique answers exactly when both families have closed. If either still grows then every count beyond $2M$ has more than one possible answer. Finite access can determine particular questions further than it determines the state of the underlying device.

### Proof of the table

Extending a single growing family by one vector fixes its projection onto the span of entries from index 1 through the present. The projection is the shift of the projection of the last vector onto the preceding ones. Its remaining length is the last least-squares residual, so it is positive. One may give this residual any orthogonal direction in an enlarged ambient space. Choosing a fresh direction at every intermediate extension preserves independence of that family's vectors. The two families may be extended in the same ambient space using different fresh directions. All such constructions satisfy the comparison conditions in section 2.

For two growing families, extend both through count $k-1$ this way. At the last choice, give the two new residuals the same fresh direction or opposite directions. Their positive lengths give two different real inner products and two admissible completions.

Now let $b$ be closed and fix $y=b_k$. If $y$ belongs to the indicated span, then every needed inner product $\langle a_k,a_j\rangle$ has lag $k-j\le M$ and is already known. If $y$ is outside $`\mathrm{span}\{a_1,\ldots,a_M\}`$, extend the growing family to $k-1$ using fresh independent components orthogonal to the whole original history. The new span starting at index 1 still misses $y$. In any expression for $y$, the last fresh direction forces the last new coefficient to vanish, and one can continue backwards. So there are two opposite choices for the last residual giving distinct answers.

The remaining case is $y=\sum_{j=1}^M c_j a_j$ with some $`j<s`$ having $c_j\ne0$. The leading single-family Gram matrix is positive definite. It admits a positive definite Toeplitz extension to length $k+1$ by the fresh-direction construction. All new lag entries from $M+1$ to $k$ can be varied by sufficiently small amounts independently, because positive definiteness is open. Vary the entry at lag $k-j$ where $c_j\ne0$. No other term has that lag. This changes $\langle a_k,y\rangle$. Each varied family can be placed on the fixed original vectors by an isometry and the closed family can be left untouched. Section 2 then yields the required two physical devices.

### A question settled beyond the record

Take $M=2$ with $a_0,a_1,a_2$ orthonormal and $b_0=a_0,b_1=a_1,b_2=a_0$. The second list alternates forever. At count three, $b_3=a_1$ and $\langle a_3,a_1\rangle=\langle a_2,a_0\rangle=0$. Hence $p_3=1/2$ in every continuation. At count four $b_4=a_0$. A signed four-cycle for the first family gives either $a_4=a_0$ or $a_4=-a_0$. Thus $p_4$ can be zero or one. No changes to the original readings are necessary.

## 4. When every earlier answer agreed

If $p_j=0$ through $M$, the two families coincide on that history. Denote the common list by $h_j$. The next probability has the exact range

```math
 \boxed{\quad 0\le p_{M+1}\le
 \mathrm{dist}(h_M,\mathrm{span}\{h_0,\ldots,h_{M-1}\})^2.\quad}
```

Indeed, the next vectors have the same determined projection onto the shifted span. Their residuals have length $r$, so the largest squared distance is $4r^2$. More directly, to realize any point when $r>0$, take the shift of the single list with the next residual on a new direction. Use the initial state $h_0$, and let $S$ be identity on the observed span and multiplication by $e^{i\theta}$ on that new direction. This gives $p_{M+1}=r^2\sin^2(\theta/2)$ in only $M+2$ dimensions. By [the timer threshold](Timer.md), no smaller complex device gives any positive probability following these $M$ perfect comparisons. If $r=0$ the full future is quiet.

When the first $M$ vectors are independent, the square above equals the ratio of the Gram determinants for $M+1$ and $M$ vectors by the Schur complement. It is also the error in linearly predicting the next vector along the shift orbit. The step from that classical prediction quantity to an attainable range of failure probabilities uses the construction above.

For a concrete history let $`h_j=\sqrt{1-t}\,e_0+\sqrt{t}\,e_{j+1}`$ for $0\le j\le M$ and $0\le t\le1$, with orthonormal $e_i$. Pairwise overlap at nonzero lag is $1-t$. Projecting onto the sum of the first $M$ vectors gives
$$
 p_{M+1}^{\max}=\frac{t(1+M(1-t))}{1+(M-1)(1-t)}.
$$
At $M=3,t=1/2$ every earlier order test passes perfectly, yet the compatible failure interval is $[0,5/8]$. A constant history gives only zero. An orthonormal history gives the whole interval $[0,1]$.

## 5. Boundaries of the result

A record is sufficient here when every physically admissible completion of that record gives the same answer to the named question. This is weaker than uniqueness of a world or an observer. Unseen sectors can remain arbitrary even when every future comparison of the two named paths is fixed.

The treatment of positive Toeplitz matrices has a long history. See [Yang and Xie](https://arxiv.org/abs/1605.02431) for classical decomposition context. The use of positive matrices for quantum queries is also established, for example [Barnum](https://arxiv.org/abs/quant-ph/0703141) and [Lee and colleagues](https://arxiv.org/abs/1011.3020). The question here is the completion of two comparison histories with a common physical step and a single probe. No priority claim is made. The argument is written mathematics, with example checks. Exact rank decisions near zero require separate treatment of noise in [Validation](Validation.md).
