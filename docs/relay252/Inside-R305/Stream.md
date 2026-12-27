[Reading edition](../README.md) · [R305 overview](../R305.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R305/Stream.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R305/index.html)

# A one-pass reader with unlimited classical notes

Daniel John Murray · R305 · 27 December 2026 UTC · [Guide](README.md) · [Memory theorem](Memory.md)

## 1 · A necessary size for a fixed advantage

One of $K=2^n$ equiprobable orthogonal messages from a known Haar-random basis arrives one qubit at a time. Process each arrival with a persistent memory of dimension at most $r$, arbitrary fresh uncorrelated ancillas and unlimited classical notes. There is no return to packets that have passed. Later operations may depend on every earlier note and on the full encoding. For fixed arrival order,

$$
 \boxed{r=o(K/(\log K)^2)\quad\Longrightarrow\quad
 I_{\rm best}=\frac{1-\gamma}{\ln2}+o(1)\ {\rm bits}.}
$$

This holds with probability tending to one over encodings. The same limit holds when the visit order is chosen classically from the outcomes among the still available qubits, provided the unread qubits are otherwise untouched. There are at most $2^n$ visited subsets at any cut. Each fixed transcript branch acts on its visited subset and is identity on the rest. We use simultaneous bounds over those subsets.

Thus missing more than $2\log_2 n$ qubits of working memory by a diverging margin suffices to leave only about **0.609949 bit**. This strengthens the earlier R303 sufficient regime $r=o(\sqrt K/n^3)$. It does not say that every one-pass reader learns that much. Recording every occupation attains this amount in the stated ensemble.

There is a remaining gap. Count the first $m$ qubits individually and store the other $n-m$ jointly for the [final read](Read.md). This uses at most $K/2^m$ persistent dimensions and gives $n/2^m-h_2(2^{-m})+(1-2^{-m})(1-\gamma)/\ln 2+o(1)$ bits. For $m=\lfloor\log_2 n\rfloor$ the gain over the constant is at least $1-o(1)$ bits. The memory then lies between $K/n$ and $2K/n$. We have not located the exact transition between those two scales.

## 2 · Choose where to divide the stream

Let $L=\log K$. Group the last qubits into a late system of dimension $d$ and all earlier ones into an early system of dimension $a=K/d$. If $r=o(K/L^2)$ we can choose a power of two with

$$
 d/L\to\infty,\qquad L r/a=Lrd/K\to0 .
$$

For example round $\sqrt{K/r}$ up to a power of two. Give the reader arbitrary joint operations on each side of this cut with only $r$ quantum dimensions and classical records crossing it. This only increases its power.

Use the [conditional-mean estimate](Memory.md) with the clipped information $F_{B}$ of [Shape](Shape.md), $B=L^{10}$. The score has Lipschitz constant and absolute value $O(\log L)$, so the extra uniformity cost tends to zero. For each fixed frame the rank-$`rd`$ subspace has fraction $r/a=o(1/L)$, hence expected maximum full score at most $1-\gamma+o(1)$ by Shape. The mean clipped score is therefore at most $1-\gamma+o(1)$ for every branch, including choices made after seeing the basis.

It remains to bound the uncounted contribution from large posterior entries. This requires an estimate on their **average** mass. A single exceptional outcome can be much more informative.

## 3 · A sparse-coordinate estimate for flat spectra

Put $s=\lfloor K/B\rfloor$ and $`\nu(x)=\max_{|S|\le s}\|\Pi_S x\|`$, the Euclidean norm of the largest $s$ coordinates in modulus. It is a norm for $s\ge1$ and at most the ordinary norm. For each $a$ by $k$ frame $A$ consider

$$
 R_U(A)=\sup\left(\sum_i\nu\big(U^\dagger(A\otimes I_d)u_i\big)^2\right)^{1/2},
 \qquad
 \sum_i u_i u_i^\dagger= I_{kd}/(kd).
$$

This defines a seminorm even on arbitrary rectangular matrices by homogeneity and Minkowski. For a fixed isometry, the sparse projection estimate of Shape, now with tolerance $L^{-4}$, bounds its mean by $\sqrt{k/a}+O(L^{-2})$. Indeed the squared projection norm on any such support is at most $k/a+L^{-4}$ outside an exceptional set of probability $\exp(-\Omega(K/L^8))$. The identical sparse net has log size $O(K/L^9)$ and still fits. The bound applies to every unit vector in that subspace, and $`\sum_i\|u_i\|^2=1`$.

For a fixed frame this score is $1/\sqrt{kd}$-Lipschitz in the encoding's Hilbert–Schmidt metric. Apply the reverse triangle inequality and use the displayed second moment. For an operator-norm $1/2$-net of frames, of size at most $5^{2ak}$, concentration at tolerance $C/d$ costs at most $2\exp(-C^2ak/12)$ per net point. The union succeeds for a sufficiently large constant, also over $k$ and packet splits since $a=K/d$ grows at least on the order of $\sqrt K$ for the stated rounding.

To pass off this coarse net let $M$ be the maximum over isometries. A contraction is a convex combination of isometries by singular value decomposition and writing its diagonal singular values as means of signs. Thus $R_U$ of a contraction is at most $M$. The distance to a net point costs at most $M/2$ in the seminorm. Absorbing gives simultaneously for every frame

```math
 R_U(A)=O\!\left(\sqrt{k/a}+L^{-2}+1/d\right).
```

## 4 · Arbitrary branch spectra

Decompose the ordered nonzero eigenvectors of a branch's $\sigma$ into consecutive blocks of sizes $1,2,4,\ldots$, truncating the final block. Call the block sizes $k_j$ and first eigenvalues $\ell_j$. We have $\sum_j k_j\ell_j\le3$, by charging each succeeding block to twice the mass of its predecessor.

For each block, the projected unnormalized leaf vectors have second moment bounded above by $\ell_j I/d$. Add vectors to fill the positive difference, then divide all vectors by $\sqrt{k_j\ell_j}$. This gives a feasible family for the flat estimate. Removing the added terms only decreases the sum of squared sparse norms. By Minkowski across blocks, and then Cauchy–Schwarz, the square root of the mean sparse mass for the original ensemble is at most

```math
 \begin{aligned}
 &O\left(\sum_j\sqrt{k_j\ell_j}
       (\sqrt{k_j/a}+L^{-2}+1/d)\right)\\
 &\hspace{12mm}=O\left(\sqrt{r/a}+L^{-3/2}+\sqrt L/d\right).
 \end{aligned}
```

The omitted entropy score is at most $L$ times the sparse mass, since each entry exceeding $B/K$ lies among the largest $s$. The mean omitted amount is therefore $O(Lr/a+L^{-2}+L^2/d^2)=o(1)$. This completes the upper bound. A fixed product basis read attains the lower bound by concentration of the $K$ normalized posterior rows or the rank-one case of Shape.

This result concerns Haar-random orthogonal encodings and classical labels. A deterministic law is a separate hypothesis. A large classical transcript can have considerable entropy even while it gives almost no information about the original label.
