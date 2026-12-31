# The other outputs carry a constraint

[The two cones](Cones.md) · [Minimal devices](Four.md) · [Context](Context.md)

A wiring label is a counter for a translation or for a phase on a loop. Three commuting labels give a three-torus of characters. No lengths are used here. A device of finite support has a matrix of Laurent polynomials in these characters. Statements about a continuous family on this torus require a common rule for the family. A single finite cyclic table does not by itself specify such a rule.

## The full winding vanishes in any finite dimension

For a smooth unitary $W$ write
$$
 \nu(W)=\frac1{24\pi^2}\int_{\mathbb T^3}\mathrm{tr}(W^{-1}dW)^3 ,
$$
with wedge products and ordered labels. At the identity of $SU(2)$ the three tangent generators $iX,iY,iZ$ give trace coefficient 12, so this is the degree in the scalar-first convention of [R468](../Draft-R468/Pair.md). Extend to invertible complex matrices by polar deformation. This quantity is invariant under smooth homotopy, since for $\omega=W^{-1}dW$ the variation of the trace cube is $`3d\mathrm{tr}(W^{-1}\dot W\,\omega^2)`$ by the Maurer–Cartan identity. Products add because the mixed terms in the trace cube of a product are $-3d\mathrm{tr}(U^{-1}dU\wedge dV V^{-1})$ for $UV$. Block sums add by trace. Scalar phases contribute zero. For $U(2)$ split off $\mathrm{diag}(1,\det W)$ on the right to leave a determinant-one matrix with the same first column. Thus its winding is an integer. We only need the general-dimensional invariant through these identities.

**Finite support proof.** Let $W^\sharp$ conjugate-transpose the coefficients and reverse the Laurent exponents. Unitarity on the torus gives $W^\sharp W=I$ as a Laurent identity by uniqueness. Hence $W(z)$ is invertible for every tuple of nonzero complex numbers. First left multiply by $W(1)^\dagger$, leaving winding unchanged. Every leading principal minor now equals one at the identity, so none is identically zero. Choose a common real vector $b$ such that each minor has a unique largest exponent under $n\mapsto b\cdot n$, avoiding finitely many tie hyperplanes. Travel to $z_j=\exp(sb_j+ik_j)$ through invertible matrices. At sufficiently large **finite** $s$ the leading term in every one of the finitely many minors dominates the sum of the magnitudes of its other terms uniformly in $k$. Gaussian elimination without pivots therefore gives continuous unit lower triangular, diagonal invertible and unit upper triangular factors over the whole torus. Scale the strict triangular entries continuously to zero. The resulting diagonal matrix has zero trace cube. This proves $\nu(W)=0$. The proof does not require a finite-range factorization of every such matrix. It generalizes the two-state column argument of [R468](../Draft-R468/Pair.md). For prior work see [Read](https://arxiv.org/pdf/1608.04696#page=20).

Exact continuous-time evolution from identity through a globally periodic, finite-dimensional unitary family also has zero full winding, by the homotopy itself. This argument does not constrain every projected response to vanish.

## A split with a selected pair

In a fixed decomposition into an input pair, an output pair and the rest, write

```math
 W=\begin{pmatrix}A&B\\C&D\end{pmatrix},\qquad \det A(k)\ne0 .
```

Eliminate $C$ and $B$ by unit triangular factors. The remaining diagonal blocks are $A$ and $S=D-CA^{-1}B$. Since $`(W^{-1})_{22}=S^{-1}=D^\dagger`$, $D$ is invertible. Moreover $S=(D^\dagger)^{-1}$ has the same unitary polar part as $D$. Thus
$$
 \nu(A)+\nu(D)=\nu(W)=0 .
$$
This is a relation between two return blocks on the same full table. It does not say that every failure on a run through $A$ literally follows the motion of $D$. With only one complementary label $D$ is scalar, so at least **four internal labels** are required for an invertible two-state block of nonzero winding. [Four labels attain the bound](Four.md). A single column has a different minimum, [three](Three.md).

**Constant success is restrictive.** If $A^\dagger A=pI$ with positive constant $p$, then $A/\sqrt p$ is itself a finite Laurent unitary. Thus any nonzero winding needs variation in the success probability in this scalar-times-unitary setting. The same conclusion holds for finitely many coherent Kraus blocks representing a common exact unitary channel on accepted trials with constant total success. Indeed vectorize the Laurent blocks $K_j$. Output purity on a maximally entangled input gives pointwise collinearity, so all two-column minors vanish as Laurent identities. Divide one nonzero polynomial vector by the greatest common divisor of its entries in the complex Laurent ring. The primitive matrix $A$ so obtained spans the common line over the fraction field. Every $K_j=c_j A$ has Laurent $c_j$ because a reduced denominator would divide every entry of the primitive vector. The ring is a unique factorization domain by localization of the polynomial ring. Then
$$
 (\sum_j c_j^\sharp c_j) A^\sharp A=pI .
$$
Taking the normalized trace gives a product of two Laurent units. The only units are constants times monomials, by localization at the coordinate variables. Real positivity on the torus makes both constant. Normalize $A$ as before. Its channel is the same up to scalar phase and its three-winding vanishes. This covers finite ancillary records with fixed decoding. Angle-dependent external recovery is a different premise.

## What compensation means in the spectrum

The minus sign of the complementary winding is exact. It is distinct from assigning charges to degeneracies of the full spectrum. In the eight-state construction the determinant is constant by the balanced shifts, fixed gates and unitarity. A constant phase can therefore put the whole family in $SU(8)$. For suitably generic smooth families, the crossing formula of [Gomi and Tauber, Theorems 2.4 and 2.8](https://arxiv.org/pdf/1906.10358#page=6) relates the sum of local charges at each ordered eigenvalue gap to the full winding. In that regime this sum is zero for every gap. Hence the two same-handed local signatures cannot be a complete uncompensated inventory. Our calibration permits repeated complementary eigenvalues at the nodes. We have not classified every other degeneracy of the exact circuit. The local sphere calculation uses isolated lines on the enclosing surface and does not require the other six bands to be mutually simple there.

**A finite observer's limitation.** At any fixed digital menu, a different Laurent word with a larger support can agree there and hide the winding of its selected block. For example take the $SU(2)$ unitary part of the four-label selected block on the menu. [R468 interpolation](../Draft-R468/Jets.md) gives a degree-zero Laurent word with exactly those values. To preserve even the whole table at the menu, replace the factor $e^{ixX}$ in [the four-label construction](Four.md) by a null loop that backtracks between sampled values. This smooth loop can be approximated uniformly by determinant-one words in $x$ with the prescribed node values fixed by the same interpolation result. The selected block stays invertible for a sufficiently good approximation by its uniform gap, but its degree is now zero because the smooth replacement can be taken as $e^{i\phi(x)X}$ for a real periodic function $\phi$ and the full parameter map has degree zero. For an exact discrete ambiguity on finite rooms see [the readout test](Room.md). A certified support bound comes from the specified wiring. No assumption of a self-certified invisible tail is made.
