# When does the original return law fix the clock reference?

[Map](../README.md) · [Original law](InsideKernel/Law.lean) · [New proof](Origin.lean) · [Axiom reports](Lean-log.txt) · [Control checks](check.py) · [Output](results.txt) · [Clock mechanism](../Exchange/README.md)

The uniform reference in the clock model can be justified **if its amplitudes implement the original return law over a full set of controls**. Both qualifications matter. If the observer can perform only the operations left after a particular arrival has been selected, even a full record of those returns may leave the reference undetermined.

## 1 · An operational condition

The programme's [original Lean theorem](InsideKernel/Law.lean) starts with composable trips, a reversal operation and complex loop weights. It tests positivity after allowing finitely many travellers to exchange their endpoints in any permutation, including superpositions of the alternatives. This is substantially stronger than a bound on storage. The theorem gives a finite representation of the trips by complex matrices, reversal by adjoint, and a trace for each loop. Its dimension is the value of the identity. It does not pick a specific material register.

Here fix a proposed implementation $Q$ of dimension $d>0$ with those composition and adjoint rules. Suppose its available operations have **complex linear span equal to the whole matrix algebra**. A proposed reading is $W(g)=F(Q(g))$, where $F$ is complex linear with $F(I)=d$.

**Theorem.** $W$ satisfies the original law if and only if $`F(A)=\mathrm{tr}\,A`$ for every matrix $A$.

The [new Lean argument](Origin.lean) applies the original result that loop values have no preferred starting point. Hence $F(Q(g)Q(h))=F(Q(h)Q(g))$. Linearity and spanning extend this to all matrices. For matrix units $E_{ij}$, swapping the order of $E_{ij},E_{ji}$ makes all diagonal values equal. Swapping the order of $E_{ii},E_{ij}$ for $i\ne j$ forces the off-diagonal values to vanish. Normalization fixes the diagonal value to one. The converse uses the original matrix-to-law direction.

This also fixes $F(X^\dagger Y)=\sum_{i,j}\overline{X_{ji}}Y_{ji}$. No spatial length or ambient Euclidean coordinate was supplied to that proof. The positive quadratic comparison here is on **operations**.

## 2 · How much follows for a real apparatus?

For a pure blank shared across two registers with reduced density matrix $\rho$ on the acted-on register, its return amplitude after $U$ is $\mathrm{tr}(\rho U)$. Identify the loop value with $d$ times this complex amplitude. Then $F(A)=d\mathrm{tr}(\rho A)$, so the theorem implies $\rho=I/d$. Conversely that density matrix implements the law. Expanding the blank as $\sum_j |j\rangle |b_j\rangle$ shows that the vectors $`\sqrt d\,b_j`$ are orthonormal. A change of basis of the unused reference recovers exactly the maximally entangled blank in [Exchange](../Exchange/README.md).

In this model those return data calibrate the strength of the unfiltered reference comparison. The argument assumes the same blank is used in the transition, the same matrix action is implemented, and the law applies before the filter. It leaves room for losses that depend on the accepted mode, unequal coupling to edges and other interactions.

## 3 · A finite test using zeros

Choose $d^2$ unitary controls $U_j$ orthogonal under normalized trace, with $U_0=I$. Such a list witnesses full span.

* At $d=3$ take all products of powers of a cyclic shift and the diagonal matrix of the three cube roots of unity.
* At $d=4$ take all tensor products of two matrices from $I,X,Z,XZ$, where $X$ exchanges two basis vectors and $Z=\mathrm{diag}(1,-1)$. All sixteen are real proper rotations. Here the control set includes operations beyond the fixed arrival symmetry.

Cyclic shifts and sums of roots of unity prove orthogonality in the first case. Single-factor trace orthogonality and multiplication of traces do so in the second. Parseval gives

```math
\left\|\rho-I/d\right\|_{\rm HS}^2
=\frac1d\sum_{j>0}\left|\mathrm{tr}(\rho U_j)\right|^2.
```

The right side is the sum of eight or fifteen return probabilities divided by $d$ if the initial pure blank is tested coherently at the end. Thus **the null probabilities suffice** even without access to their phases. Each being at most $\epsilon$ gives an error at most $\sqrt{(d^2-1)\epsilon/d}$ in Hilbert–Schmidt norm. This is a finite test of the specified reference. It does not verify the universal axiom against arbitrary devices. A finite sample of zero clicks also needs a statistical upper bound.

## 4 · A blind observer

Now allow only operations commuting with the arrival involution $R$ from Exchange. Pick unit eigenvectors $u,v$ from opposite eigenspaces. The density matrix

$$
\rho'=\frac{I+|u\rangle\langle v|+|v\rangle\langle u|}{d}
$$

is positive, with two eigenvalues $0,2/d$ replacing $1/d,1/d$. Every allowed operation is block diagonal, so every available return, even its complex phase, agrees with the uniform reference. Yet the excess purity is $2/d^2$. The [calculation](results.txt) checks this in both branches. The complex spans after projection have dimensions five and eight, down from nine and sixteen.

This is why testing a finished clock alone cannot justify silently extending its symmetry to all the operations that made the clock. Access to the full ambient family, or independent evidence about the blank, is doing work.

## Provenance

The 17 original sources listed in [dependency order](modules.txt) come from the [one-law directory at the pinned revision](https://github.com/thantiklermcirony/bounded-observer/tree/be1fad6e40dbe25b524e06bca1401be8d64fb842/papers/one-law-2026-12-17/formal/InsideKernel). They are included verbatim from the local Git objects. See the [replay instructions](../Checks.md). The new module checks cyclicity, matrix units, the equivalence and the comparison formula. The physical blank, unitary designs and probability test use the arguments above.
