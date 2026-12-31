# The exact first segment from return data

**R489 · Written theorem · [Definitions](Main.md) · [Tests](spectrum.py) · [Output](spectrum.txt)**

No path, lattice, background space or choice of real coordinates is required for the next test. Assume $d_0=0$ and every entry of the mixed matrix $C$ is real. These conditions can be read from the numbers in [Main](Main.md). They restrict which pairs are covered.

On the joint cyclic space every occupied level now contributes just one dimension. Write $H=\mathrm{diag}(\lambda_i)$, with distinct levels. Choose the eigenvector phases so $u_i>0$. Since $C=zz^\dagger$ is real, choosing the common phase of $v$ makes $z$ real. Hence $v_i=s_i u_i$ with $s_i=\pm1$. Both signs occur by orthogonality. The reflection $T=\mathrm{diag}(s_i)$ exchanges the tags.

Set $\Delta=Q-P$ and define the real skew matrix $K$ by zero diagonal and
$$
 K_{ij}=\frac{2\Delta_{ij}}{\lambda_i-\lambda_j}\quad(i\ne j).
$$
Write $J$ for its polar partial isometry, zero on the kernel. Define the real symmetric $X$ by zero diagonal and $X_{ij}=J_{ij}/(\lambda_i-\lambda_j)$ off diagonal. Put

```math
 S=\|K\|_1/2,\qquad d_* = S/(2\|X\|_{\rm op}).
```

**Conclusion.** The minimum is $c_H(d)=d/S$ for $`0\le d\le d_*`$. For $`d_*<d\le1`$ the inequality $c_H(d)>d/S$ is strict.

### Sufficiency

We have $[H,K]=2\Delta$ and $TKT=-K$. The real polar factor is skew by normality and changes sign under $T$. Thus $[H,X]=J$. Trace duality gives

```math
 2d=\mathrm{Tr}(K^\dagger[H,F])\le 2S\|[H,F]\|_{\rm op}.
```

For $X$ the trace pairing is exactly $2S$. Therefore $F=I/2+(d/S)X$ attains the lower bound until positivity or the upper effect limit intervenes. Its contrast at the threshold is $`d_*`$, so $`0<d_*\le1`$.

### Necessity including highly unequal sign counts

Suppose equality holds at positive contrast. Average with entrywise conjugation and then with $I-TFT$. Both steps preserve contrast and cannot increase the norm. The resulting centered effect $G=F-I/2$ is real symmetric and odd under $T$, so its diagonal is zero. The contraction $B=S[H,G]/d$ must agree with $J$ on the support of $K$. Indeed, in a singular value decomposition every positive singular value multiplies a real pairing bounded by one. Equality forces each corresponding right singular unit vector to map to its left singular unit vector. Contractivity also makes the remaining block map the kernel to itself since the left and right kernels coincide.

In sign order the off-diagonal rectangle of $K$ has entries $-4u_i u_j/(\lambda_i-\lambda_j)$ across signs. Every square submatrix of that rectangle is nonsingular. A vanishing combination of $m$ columns on $m$ rows, after removing positive weights and clearing the $m$ distinct poles, would give a polynomial of degree below $m$ with $m$ roots. Hence it vanishes identically and every residue is zero. The rectangle has full smaller rank. The kernel of $K$ thus lies entirely in one sign space, even if its dimension is large. Oddness of $B$ forces its remaining block to vanish. Consequently $B=J$ and, by distinct levels and zero diagonal, $G=dX/S$. The effect interval forces $`d\le d_*`$. Compactness rules out a missing infimum.

### The path as one case

On sites $0,\ldots,N-1$, let $U$ have ones immediately above the diagonal and $A=U+U^T$. Use unit hopping. The reflection of this path exchanges its endpoints, commutes with $A$ and acts by signs on the simple sine eigenmodes, all occupied. In the site basis $K=U-U^T$ since $[A,K]=2(P_{\rm last}-P_0)$ and a real skew matrix has zero diagonal in every real orthonormal basis. The Hermitian $iK$ is unitarily equivalent to $A$ by diagonal phases. Thus
$$
 S=\sum_{\ell=1}^N|\cos(\pi\ell/(N+1))|.
$$
This is the inverse initial slope with all effects available. [The sharp endpoint and the complete four-site curve](Four.md) show why extrapolating that slope to perfect identification fails.

**Boundary.** A real $C$ is a substantive condition. Three equally weighted levels with relative phases at the cube roots of unity have orthogonal tags and $d_0=0$, yet $C$ is complex. They have no two-sign representation. The reconstruction and drift optimization still apply. The two-sign proof does not settle their cutoff.
