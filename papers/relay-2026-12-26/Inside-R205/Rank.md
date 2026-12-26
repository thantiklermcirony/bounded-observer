# How many independent modes survive the measurement error?

**Daniel John Murray · The Bounded Observer · R205 · 26 December 2026**

[Guide](README.md) · [Lean proof](Rank.lean) · [Axioms](Rank-log.txt)

Suppose a filter fixes a common wave packet and one spin component in a specified mass and spin sector. How can we tell whether two sources reach independent states there? A small measured determinant can result from noise. A positive **margin** in the following test rules out every lower rank consistent with the stated errors.

## 1 · What is being counted

Let $v_i$ be the projected probe vectors in a complex inner product space $Y$ and $G_{ij}=\langle v_i,v_j\rangle$ for $n$ probes. For example if $P$ is an orthogonal projection and $v_i=P u_i$, the one-sided readings $\langle u_i,P u_j\rangle$ already give $G$, by symmetry and idempotence. Another possibility is a factorization $G_{ij}=\langle Q u_i,Q u_j\rangle$ supplied directly.

The bound counts independent directions in the **range actually used**. Its physical meaning as a bound on particle multiplicity requires a separate proof that the filter removes variation in wave packet and spin component and isolates the intended sector. Two orthogonal momentum profiles of one particle already give rank two in an unfiltered window.

## 2 · A test that uses just recorded entries and error bounds

Let $H$ be a measured complex table, with simultaneous bounds $|G_{ij}-H_{ij}|\le e_{ij}$. For any complex square matrix $L$ form

$$
 B=LH,\qquad c_{ij}=\sum_k |L_{ik}|e_{kj}.
$$

If every row passes

$$
 |B_{ii}|>\sum_{j\ne i}|B_{ij}|+\sum_j c_{ij},
$$

then $G$ is invertible. The $n$ projected vectors are linearly independent. A finite-dimensional target range therefore has dimension at least $n$. A common error $\epsilon$ and $L=I$ give the direct test with a margin of $n\epsilon$. The estimate $H$ need not be Hermitian.

**Proof.** Entrywise triangle inequalities give $`|(LG)_{ij}-B_{ij}|\le c_{ij}`$. Pay $c_{ii}$ on the diagonal and each $c_{ij}$ for the corresponding off-diagonal entry. The resulting exact matrix $LG$ has strict row diagonal dominance. It has trivial kernel, since a nonzero vector in the kernel would contradict the inequality in the row of a largest absolute component. Thus $\det(L)\det(G)\ne0$. Gram nonsingularity gives independence.

Because the implication holds for every $L$ on the same simultaneous error event, $L$ may be chosen after reading $H$. Changing the underlying probes after examining data requires error control covering the selection. Numerical evaluation must also account for rounding. Exact arithmetic or certified lower bounds on the row margins suffice.

## 3 · Why change the rows?

For exact data there exists a passing $L$ **if and only if** the projected probes are independent. For the reverse direction choose $L=G^{-1}$. For noisy invertible $H$, choosing $L=H^{-1}$ gives the sufficient condition $n\epsilon\max_i\sum_k |L_{ik}|<1$ for uniform error. An approximate inverse can use the original row test directly, keeping the residual off-diagonal entries.

For example take

```math
 H=\begin{pmatrix}1/4&3/8\\3/8&3/4\end{pmatrix},\qquad
 L=\begin{pmatrix}16&-8\\-8&16/3\end{pmatrix}.
```

Row one fails the direct test even with zero error. Yet $LH=I$ and the largest absolute row sum of $L$ is 24. With entry errors at most $1/100$, the maximum row charge is $48/100$, certifying two independent directions.

The strict threshold matters. For $n\ge1$, $H=I$ and $`G=I-\mathbf1\mathbf1^*/n`$ with $\mathbf1$ the all-ones column, every entry error is $1/n$. The exact matrix is the orthogonal projection removing the constant vector. It is a valid Gram matrix of rank $n-1$. Equality at the direct threshold cannot certify rank $n$.

## 4 · Formal scope

[Rank.lean](Rank.lean) checks the row bound, its uniform version, propagation through $L$, invertibility, independence, the finite dimension bound, the range bound for projected vectors, the one-sided projection identity within that bound and the exact equivalence. The two numerical examples above are paper calculations. The measurement error budget and the physical identification of the target range are inputs. Failure of the finite test supplies no upper bound on multiplicity.
