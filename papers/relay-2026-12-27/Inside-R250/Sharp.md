# When does the lower bound become exact?

**R250 · Finite construction for 256 steps of width 269**

[Main argument](Return.md) · [Certificate code](bounds.py) · [Arithmetic results](bounds.txt) · [Study guide](README.md)

The lower bound forgets which losses arrive simultaneously. This section proves by construction that, for the stated array, all 68,595 nontrivial integer budgets attain it when the hidden basis can be mixed freely. The existence proof uses an external theorem. The integer certificate checks the hypotheses of the construction. Neither constitutes a machine formalisation of the entire proof.

## 1 · A failed generalisation

Let $n=W=2$, $D=3$ and $K_j=e^{-1/2}I_2$. Each hidden step loses logarithmic weights $(1,1,0)$. The flattened answer would have weights $(4/3,4/3,4/3)$. The lossy output plane of the first hidden step and lossy input plane of the second must share at least one direction in the three-dimensional hidden space. Thus at least one direction suffers both losses in full.

More directly, the first escaped covariance and the second detector effect are each $p=1-e^{-1}$ times a rank-two projection. Their product has trace at least $p^2$ because the planes intersect. Sharing exactly one coordinate axis and making the other axes orthogonal attains equality. The true minimum is $p^2/4=0.099894\ldots$, above the relaxed $0.079818\ldots$. [Direct check](monitor.txt).

## 2 · Turning the product into a construction

Use $n$ copies of one spectrum. In this section index the one-step losses **increasingly**, as $b_1,\ldots,b_W$. For $`D<nW`$ let $r$ be the number at most $\theta$ and put

$$
 d=D-n(W-r),\qquad \theta=\frac{n\sum_{i=1}^r b_i}{d},
 \qquad a_i= n b_i/\theta\quad (1\le i\le r).
$$

Allocate a separate axis to each strong occurrence, with just that loss at its step and zero at all others. There remain $d$ dimensions for the weak losses. We want the total logarithmic loss there to be $\theta I_d$ in the additive formulation.

We use the multiplicative and additive singular spectrum correspondence of [Klyachko](https://www.sciencedirect.com/science/article/pii/S0024379500002196), as set out for several factors in [Fulton, §10.6, p. 38](https://arxiv.org/pdf/math/9908012#page=38). The possible lists of logarithms of singular values of a product of invertible square matrices with fixed factor spectra are the possible eigenvalue lists of the sum of Hermitian matrices with those log spectra. Multiplying all Hermitian summands and their sum by $-2$ gives our convention of negative logs of squared singular values. Factors with these spectra are contractions.

Any chosen hidden block with the required singular values can be completed alongside the prescribed visible block. In the two singular bases pair matching singular values $s$ by a two-dimensional orthogonal block with diagonal $s,-s$ and off-diagonal $\sqrt{1-s^2}$. Leave surplus hidden directions unchanged. Separate left and right changes of basis, including signs, give both prescribed blocks. The intervening hidden rotations may be dense. One may take $D$ hidden modes from the start. If the initial input has only visible modes, restrict the first unitary to those columns.

**Sufficient condition.** Suppose $\mathrm{diag}(a_1,\ldots,a_r)$ is a sum of $n$ orthogonal projections on $\mathbb C^r$. Each projection is self-adjoint and idempotent. They need not be orthogonal to each other. Zero projections are allowed.

Take their direct sum and conjugate it by the unitary discrete Fourier transform on the $n$ blocks tensored with $I_r$. All diagonal blocks of the resulting projection are $\mathrm{diag}(a_i/n)$, since every squared Fourier entry is $1/n$. Its rank is the trace $\sum a_i=d$. Factor it as $`X^*X`$ with $`XX^*=I_d`$ and split $X$ into $n$ blocks $X_j$ of $r$ columns each. Then

```math
 X_j^*X_j=\mathrm{diag}(a_i/n),\qquad
 \sum_j\theta X_jX_j^*=\theta I_d.
```

The nonzero eigenvalues of each summand are exactly the weak losses. Apply the correspondence and include the strong axes. This proves attainment once the projection condition holds.

## 3 · Three elementary constructions and the one-axis case

All following inequalities on $a$ are certified by [bounds.py](bounds.py) for the specified budgets. The construction uses integer trace exactly, since $\sum a_i=d$ by definition. For this example the threshold never ties a one-step loss at a nontrivial integer budget.

### A · From 269 to 299 hidden dimensions

Here $r=269$, $d=D$. The smallest 28 entries are below one and the largest 58 are above one. Subtract one coordinate projection of rank $D-269$ using at most 30 of the high axes. The residual diagonal $T$ is positive semidefinite of trace 269. Pair 28 untouched high axes with the 28 low axes. In each coordinate pair a unit vector with Rayleigh quotient one exists by interpolation. These vectors are orthogonal and their pairwise mixed matrix elements of $T$ vanish by disjoint support.

Complete them to an orthonormal basis in which all diagonal entries of $T$ equal one. Indeed the compression to the remaining 241 dimensions has trace 241. Diagonalise this compression and apply a Fourier basis change. For each basis vector $v$ form the unit column $\sqrt{T}v$. The sum of all their outer products is $T$. The initial 28 columns are mutually orthogonal, so group them into 14 rank-two projections. The other 241 give individual rank-one projections. Including the subtracted projection gives exactly 256.

### B · From 300 to 3,249

Here $r=269$ and the largest entry is below 110. Split alternate indices into two groups of sizes 135 and 134. Each group has trace exceeding its size by more than two, and its largest entry exceeds two. On the two largest axes, one per group, reserve two rank-one projections whose sum is diagonal with entries $v,2-v$. This uses unit columns

```math
 \sqrt{v/2}\,e_i \ \pm\ \sqrt{1-v/2}\,e_j .
```

Take $v$ as the fractional part of the first group's trace, allowing zero. Both residual group traces are integers at least their respective sizes. In a group of size $k$ and residual trace $T_0$, remove $T_0-k$ diagonal units, never exceeding the floor of any entry. This is possible because the sum of fractional parts is less than $k$. At most 110 projection slots suffice by putting distinct coordinate axes in the same slot and repeating an axis only in different slots. The remaining diagonal is nonnegative of trace $k$. Its square root times a Fourier matrix gives $k$ unit columns as before. Both groups fit in the same 254 remaining slots by direct sum, since $110+135\le254$.

### C · From 3,250 upwards when $r\ge2$

At least half of the $r$ entries lie in $[6,n-6]$. Join those central indices into a path, then attach each other index to a distinct central vertex as a leaf. This is a tree of maximum degree three. Colour the edges with three colours by proceeding outwards from one central root. Edges of each colour are disjoint.

Assign two projection slots to each colour. On an edge the pair of columns from case B allows any contribution $v\in[0,2]$ to its lower vertex and $2-v$ to its parent. Process from leaves towards the root.

* For an attached leaf with $`0<a_i<1`$ choose $v=a_i$. For $`1\le a_i<n-1`$ choose $v$ as the fractional part of $a_i$. For $`n-1\le a_i<n`$ choose $v=a_i-(n-2)$. The residual is an integer between zero and $n-2$.
* For a central vertex other than the root, subtract contributions already assigned to it by its children, then take $v$ as the fractional part of what remains. At the root the remaining value is automatically integral because each edge used two units of trace.
* Each central vertex of degree $k$ receives between zero and $2k\le6$ from the edges. Its residual lies between zero and $n-2k$ by centrality.

Fill each vertex's integral residual with that coordinate axis in any slots unused **at that vertex**. The two columns for an edge occupy separate slots. Within a slot all occupied supports are disjoint, so the column projections form a single projection. This gives the required 256 projections.

### D · One weak axis

For $r=1$, $a_1=d$ is an integer between one and $n$. Use $d$ copies of the identity on that axis and pad with zeros.

## 4 · What the computer certifies

[Outward integer arithmetic](bounds.py) uses Machin's formula for $\pi$, alternating Taylor bounds for cosine and the twice-atanh series for logarithms after range reduction. A geometric tail bounds the logarithm remainder. For each integer $D$ the program brackets the weak group with strict inequalities $`d b_r<n\sum_{i\le r} b_i<d b_{r+1}`$, omitting the right comparison for $r=W$. It checks $d\ge r$ and the case-specific inequalities. The case counts are 31, 2,950, 65,422 and 192 respectively. At $D=nW$ the fresh construction applies directly.

The numerical rates use

$$
 L_D=\frac{n\sum_{i\le r}(1-e^{-b_i})-d(1-e^{-\theta})}{nW}.
$$

Only the last exponential needs a new approximation. The program evaluates outward Taylor bounds after division by 512 and performs nine outward squarings. The zero-return confidence comparisons use interval exponentiation by squaring, including checks on both sides of each reported integer threshold. The program checks all budgets for the projection hypotheses and selected rates for the table. It does not construct 68,595 full matrices or verify Klyachko's theorem.
