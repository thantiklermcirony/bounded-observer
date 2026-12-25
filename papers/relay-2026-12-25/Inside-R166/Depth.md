# A finite depth test from an unknown source

**R166 · How many independent answers must fit?**

[Overview](README.md) · [Swap signs](Bright.md) · [Counting the reachable space](Source.md) · [Simulation](depth.py) · [Output](depth.txt)

Take any repeatable source of independent registers in the same unknown density matrix. It can start on one level. There is no bound on total dimension. Can an observer certify at least $2^n$ mutually distinguishable reachable states without ever guaranteeing that every reachable level has been sampled?

**Yes, for exact expectations.** The preparation needs at most $\max(3,2n)$ switches on each register. There are $n^2+4n$ types of mean, including the comparisons. The number of distinct random preparations within a mean can be large. These are sufficient depths and counts. We make no optimality claim.

## 1. A finite experiment

Let a finite alphabet of fixed unitaries include $B_j,V_j$ for $1\le j\le n$, and allow an idle step. Use inverses for the comparison words. For each depth $h$, independently prepare each of two inputs with $h$ random letters, all choices having positive probability, identically distributed on both arms. Independent random choices with replacement suffice. Write $\sigma_h$ for the resulting mean state and $E_h$ for its support. Thus $E_h$ is the span of the original support moved by all words of length at most $h$. In particular $E_h\subseteq E_{h+1}$ and a letter sends $E_h$ into $E_{h+1}$.

Use the two Lüders swaps in [Source](Source.md), applying the comparison word $U$ to one register in between. The product mean is $f_h(U)=|\mathrm{Tr}(\sigma_h U)|^2$. Define $L=\max(3,2n)$. Request the following table.

| For | Exact reading |
| --- | --- |
| Each $B=B_j$ | $f_L(B^4)=1$ and $2f_L(B)=1+f_L(B^2)$ |
| Each $B=B_j$ | $f_1(B^2)<1$ |
| Each $j$ | $f_L(B_j V_j B_j V_j^\dagger)=1$ |
| Each $`i<j`$ | $f_L(B_i B_j B_i^\dagger B_j^\dagger)=1$ and $f_L(B_i V_j B_i^\dagger V_j^\dagger)=1$ |

The two entries of the linear equality count separately. Depth counts preparation steps. The comparison itself uses at most four letters.

## 2. Why the table suffices

For a unitary $U$, the equality $f_h(U)=1$ says that $U$ acts by a single scalar phase on the entire $E_h$. Indeed the trace average of eigenvalues on the unit circle has absolute value one precisely when all occupied eigenvalues coincide. Here occupation means that the corresponding spectral projection has nonzero image on $E_h$. The space itself need not be invariant.

For a calibrated $B$, the fourth powers of all its occupied eigenvalues at depth $L$ agree. The sum $1+f_L(B^2)-2f_L(B)$ counts four times the total ordered-pair weight on antipodal eigenvalues, as in [Bright](Bright.md). It excludes all antipodal pairs. The strict shallow test requires both adjacent roots already at depth one. Thus exactly two adjacent roots occur on $E_L$, both seen on $E_1$. Write the roots as $\beta e^{\pm i\pi/4}$. For any $x\in E_h$, $h\le L$, its two spectral components lie in $E_{h+1}$. On the occupied two-root space each spectral projection is a linear polynomial in $B$.

Now take any tested relation $B V B^s V^\dagger$ with $`s\in\{1,-1\}`$. It acts by a scalar $\lambda$ on $E_L$. If $x$ is a $B$-eigenvector of eigenvalue $b$ in $E_{L-1}$, applying the relation to $Vx$ gives

$$
B V x=\lambda b^{-s} Vx .
$$

Both eigenvalues are represented by nonzero eigenvectors in $E_2\subseteq E_{L-1}$, by projecting vectors from $E_1$. Their images under $V$ lie in $E_L$. Hence $b\mapsto\lambda b^{-s}$ permutes the two adjacent roots. The only rotation preserving this pair is the identity. The only map of the form $b\mapsto\lambda/b$ preserving it interchanges them. Thus $s=-1$ preserves each earlier answer and $s=1$ flips the designated answer, wherever the displayed implication applies.

Start with one nonzero vector in $E_0$. Suppose we have nonzero simultaneous eigenvectors for all $2^{j-1}$ assignments of the first $j-1$ questions in $E_{2j-2}$. For each, project onto **one** nonzero component of $B_j$. It lies in $E_{2j-1}$ and retains all earlier answers, since both the original vector and its $B_j$ image retain them. Apply $V_j$ to that component. Its new vector is in $E_{2j}$, keeps the earlier answers and has the opposite answer to $B_j$. At every step the eigenvectors used in the implication above are within $E_{L-1}$. This proves the induction.

Distinct assignments differ on an eigenvalue of a normal matrix, so the resulting vectors are orthogonal. In particular

$$
\boxed{\dim E_{2n}\ge 2^n.}
$$

These are vectors in a reachable **linear span**. The original controls need not directly prepare each vector separately. The proof needs neither global commutation nor known tensor factors. It certifies a dimension bound and an orthogonal family. Measurements confined to this depth need not fix the dimension modulo $2^n$.

## 3. A device that passes today and fails one step later

Take the standard binary controls $B_j=\mathrm{diag}(1,i)$ and bit flips $V_j$ on their own bits, repeated at each of $2L+1$ clock positions. Extend each by the identity on a single extra level. Start at all-zero bits and position zero. Include a cyclic position shift and its inverse. In the all-zero row alone insert the extra level into the shift cycle between positions $L$ and $L+1$. The shortest route to that level takes $L+1$ letters. Every ordinary position at every bit value is reachable, as is the extra level.

Up to depth $L$ the test words on the occupied support act as in a standard register. Both roots of every question occur at depth one. Yet the final reachable dimension is $(2L+1)2^n+1$. The reversal word acts by $i$ on ordinary states and by $1$ on the extra level. Increasing the preparation depth by one therefore breaks its unit-return test. The [exact integer replay](depth.txt) checks this for one through five questions. At three questions the lower bound is eight, all 21 readings pass at six steps and the reachable dimension is 105.

For any fixed larger inspection depth, lengthen the cycle accordingly. This shows why the rank plateau or unrestricted preparation in [Source](Source.md) matters for an exact divisibility conclusion. Finite-depth exact expectations and finite-sample data are also different. A very small probability of visiting a direction can make these tests arbitrarily insensitive. The separate noise theorem in [Accuracy](Accuracy.md) assumes uniform trace readings or certified bounds on the difference. It does not supply a noise threshold for this experiment.
