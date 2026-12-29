# What if someone looks between ticks?

**R365 · A finite clock theorem · Written proof with supporting Lean lemmas**

[Guide](README.md) · [Lean](Refine.lean) · [Enumeration and checks](resolution.py) · [Outputs](resolution.txt)

The four visible labels of [R364](../Draft-R364/Protocol.md) advance by one every two ticks on the ideal A source. Can an observer read a finer clock while preserving this law at the old times?

## 1. Dimension and bandwidth

Let $m\ge2$ nonzero sharp sectors $P_a$ in a finite complex space carry labels modulo $m$. During a displayed interval $\tau$ use $q\ge1$ identical substeps $U$. On **every input**, require that an initial reading $a$ is followed by $a+1$ after $q$ steps. Require this also with a single extra sharp reading after $j$ steps, separately for each $`0<j<q`$. Use projection updates with no feedback.

Let $Q$ be the largest divisor of $q$ made from primes dividing $m$, with the empty product one. Then

$$
mQ\mid d,\qquad d_{\min}=mQ.
$$

For a constant Hamiltonian $U=\exp(-iH\tau/(q\hbar))$ with spectral width $\Delta E$, the sharp constraint is

```math
\Delta E\,\tau/\hbar\ \ge\ 2\pi q(1-1/(mQ)).
```

Both minima can be attained together.

| Four labels | Substeps per advance | Minimum dimensions | Minimum width times interval in units of $\pi\hbar$ |
|---|---:|---:|---:|
| Coarse | 1 | 4 | 1.5 |
| Halves | 2 | 8 | 3.5 |
| Thirds | 3 | 4 | 4.5 |
| Quarters | 4 | 16 | 7.5 |
| Eighths | 8 | 32 | 15.5 |

Taking three substeps that each subtract one gives one net advance modulo four. No monotonic interpolation is required. No fixed finite device realizes every dyadic refinement under the stated conditions. A continuous unitary evolution is consistent with this result. Arbitrarily fine readable subdivisions that leave the original observations intact are the extra demand.

### Proof

The unobserved rule gives $U^qP_a U^{-q}=P_{a+1}$ since the inclusions sum to equality. At step $j$ put $f=U^jP_aU^{-j}$. Inserting $P_b$ cannot push the state out of $f$. Otherwise the squared norm of a wrong endpoint in that branch would be positive. Thus $f P_b f=P_b f$. Taking adjoints gives commutation. This is the [insertion lemma](Refine.lean). By translation all partitions at times $0,\ldots,q-1$ commute pairwise. All translated times follow by the label shift. Arbitrary collections of these readings preserve the endpoint rule.

Decompose into joint eigenspaces. A joint label tuple $w=(w_0,\ldots,w_{q-1})$ goes under one step to

$$
T w=(w_1,\ldots,w_{q-1},w_0+1).
$$

On each occupied orbit the joint subspaces have equal positive dimensions. If its length is $L$, then $T^q$ has order $L/\gcd(L,q)$ there. The simultaneous label increment has order $m$, so $L=m h$ with $h\mid q$ and $\gcd(m,q/h)=1$. Thus $Q\mid h$. Adding the dimensions of the orbits proves divisibility. For even $m$ and $q=2^k$ the periodic word argument and weighted sum are also proved in Lean.

Conversely take a cyclic shift on $L=mQ$ addresses. Advancing by $q$ gives $Q$ cycles of length $m$. Label each consecutively. Then all transported projectors are diagonal. At $m=4,q=2$, the two tuple orbits spell 00112233 and 02132031 up to rotation.

On any occupied orbit diagonalize $U^L$ on one member. The first $L$ iterates of a unit return eigenvector lie on orthogonal subspaces. On their span $U$ has $L$ equally spaced eigenphases with a common offset. Placing them on the real energy line needs an angle spread at least $2\pi(1-1/L)$ since the largest empty circular gap is $2\pi/L$. Unwrap the $mQ$ phases of the constructed shift consecutively for equality.

Related work includes [Leaños, Moreno and Rivera-Martínez on roots of permutations](https://arxiv.org/abs/1005.1531) and [Sakuldee, Taranto and Milz on commutativity and multi-time classicality](https://arxiv.org/abs/2204.11698). Here compatibility follows from preserving a deterministic endpoint with individual inserted readings. The orbit step is ordinary permutation theory.

## 2. The sharp price of a halfway reading

Suppose $m=4,q=2$ and the advance without a middle reading is exact on all inputs. The four ranks coincide, say $r$. Let $p$ be the chance of the correct final label after inserting the halfway reading, measured with the normalized trace input. Then

```math
\max p=\begin{cases}
1&r\text{ even},\\
1-5/(8r)&r\text{ odd}.
\end{cases}
```

In particular with one dimension per label every square root gives **exactly $3/8$**, on any starting label. A visible cycle alone hides this difference.

**Reduction.** The return $U^8$ commutes with $U$ and all labels. Decompose into its eigenspaces, each with equal width across labels. Within one block remove a scalar phase of $U$ and choose successive sector bases by applying $U^2$. Then $U^2$ is the four-cycle shift tensored with identity. Use $r$ temporarily for this block's width. In the Fourier basis, where the shift has eigenvalues $i^k$, $U$ consists of four blocks

$$
V_k=e^{i\pi k/4}H_k,\qquad H_k=H_k^\dagger,\quad H_k^2=I .
$$

Commutation with the shift and the square equation imply this form. Extend $H_{k+4}=-H_k$, making $V_k$ periodic. Put $D_j=\frac14\sum_k i^{-jk}V_k$, the transition block by offset $j$, and $E_j=D_j^\dagger D_j$. For an initial label $a$ and a middle reading $a+j$, the final success operator on that initial space is $E_j^2$. Indeed the final target pulled back one step is $U P_a U^\dagger$. Project onto the middle label and then back onto this subspace. Summing and using finite Fourier orthogonality gives

```math
p=\frac1r\sum_j\mathrm{Tr}(E_j^2)
=\frac1{4r}\sum_{h=0}^3\|B_h\|_F^2,\qquad
B_h=\frac14\sum_{k=0}^3 V_k^\dagger V_{k+h}.
```

Here $B_0=I$ and $B_3=B_1^\dagger$. The following losses are unavoidable in odd width.

* Write $W_k=H_kH_{k+1}$. The product of their four determinants is $-1$ in odd width, so some adjacent pair has opposite determinant. The relative unitary $W_k^\dagger W_{k+1}$ is a product of two Hermitian involutions since it is $(H_{k+1}H_kH_{k+1})H_{k+2}$. Such a product is similar to its inverse, so non-real eigenvalues pair off. Determinant $-1$ forces eigenvalue $-1$. On that input two terms cancel in $B_1$, leaving norm at most $1/2$. Its norm on every other unit vector is at most one. Extend the input to an orthonormal basis to get $`\|B_1\|_F^2\le r-3/4`$.
* Up to a phase $B_2$ averages two half commutators $(H_kH_{k+2}-H_{k+2}H_k)/2$ for $k=0,1$. Each has operator norm at most one and a kernel in odd dimension. The product has an eigenvalue $1$ or $-1$ by the same pairing, so it agrees there with its adjoint. Convexity gives $`\|B_2\|_F^2\le r-1`$.

This costs at least $5/8$ in $r p$ for each odd block. Odd total width forces at least one odd block. For $r=1$, $B_2=0$ and $|B_1|=1/2$ since the four scalar signs have negative product. For equality use copies of the eight-state clock and, in odd width, one four-state square root. A pure input confined to the eight-state copies can miss all the loss. The trace input is material.

## 3. A simpler bound that tolerates a faulty coarse clock

Assume just four dimensions and four nonzero sharp labels, the same unitary substep every time, with both substeps read. Drop the exact coarse advance assumption. The chance of advancing one label in two observed steps, averaged uniformly over the four starts, is **at most $9/16$**. This bound is sharp.

Each label now leaves the unique state in its line. Thus the read process has a doubly stochastic transition matrix $T$ of squared moduli, in row convention. Decompose $T$ as a convex combination of permutation matrices with weights $x_P$ by the Birkhoff theorem. Let $A_{PR}$ be half the sum of the counts of inputs that advance correctly under $P$ then $R$ and $R$ then $P$. The average score is $x^TAx/4$.

The [integer certificate](resolution.py) examines all 576 pairs. Diagonals are either zero or two. In the zero-diagonal group, the row sum of positive excess above two is at most two. By $2xy\le x^2+y^2$ these excesses are covered by the diagonal deficits from two. Between groups the entries are at most two. Within the second group they are at most $5/2$, and the graph of entries above two contains no triangle. The quadratic sum on ordered edges of a triangle-free graph with total weight $w$ is at most $w^2/2$. Indeed merge two nonadjacent vertices onto the one with larger weighted neighbourhood. This never decreases the sum and ends on at most two vertices. Hence $x^TAx\le2+1/4$. Equality uses transition rows

$$
(0,0,1/2,1/2),\ (1,0,0,0),\ (0,0,1/2,1/2),\ (0,1,0,0).
$$

Take square roots and change the sign of the last entry of row three for an orthogonal amplitude matrix.

Starting anywhere, a successful run of four advances visits all four labels at the coarse boundaries. AM–GM bounds the conditional chance by $(9/16)^4$. With 32 consecutive exact advances and the halfway readings retained, the bound is $(9/16)^{32}<1.01\cdot10^{-8}$. This needs 65 readings and no uniform preparation. It excludes this four-dimensional rival class on a predeclared success. A scheduled external printer, a changed readout or an extra memory breaks the premise. This is a separate trial from the [fresh-bit intervention](Challenge.md).
