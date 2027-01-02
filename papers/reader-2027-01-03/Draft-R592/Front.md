# How many light fronts would fix the metric response?

**R592 · A characteristic test at exceptional curvature**

[One-probe argument](One.md) · [Algebra](Front.lean) · [Checks](front.py) · [Output](front.txt) · [Cosmology](Sky.md)

Suppose the derivative of the gravitational response has the double-dual form $P_W$ obtained in [One](One.md). Here we test a second physical premise. Does the **metric** admit disturbances with the same front normals as light? We use an ideal local light wave following the metric cone. A timing measurement averaged over a journey cannot by itself certify a local front.

This calculation concerns the principal metric block. To read its kernel as a physical gravitational characteristic requires that matter add no second-order terms to this block, that there be no leading mixed constraints removing or sourcing the metric amplitude, and that the physical evolution support the modes in question. We have no general proof of hyperbolicity. For a related derivation from action-based second-order theories see [Reall, sections 2.8 and 3.2, equation 57](https://arxiv.org/pdf/2101.11623#page=12). The effective quadratic form has a precedent. The point here is the source of the double-dual condition and a finite comparison test.

## Principal block

Fix a nonzero normal covector $\xi$. Pure coordinate gradients $\xi\otimes v+v\otimes\xi$ do not change the curvature symbol. Taking metric amplitudes modulo these gradients is exactly restricting a symmetric bilinear form to the three-plane $V=\ker\xi$. The output before trace removal is transverse, so the trace-free projection is injective there. A nonzero multiple of the inverse metric cannot annihilate $\xi$, even when $\xi$ is null.

Use coordinates in which $\xi$ is the first covector and let $`M=W|_V`$. Up to a nonzero overall factor the six by six block reads
$$
 H_{ij}\longmapsto \epsilon^{aci}\epsilon^{bdj}H_{ij}M_{cd}.
$$
For $M=\mathrm{diag}(a,b,c)$ the diagonal entries mix through

```math
 \begin{pmatrix}0&c&b\\c&0&a\\b&a&0\end{pmatrix}
```

and the three off-diagonals are multiplied by $-c,-b,-a$. The determinant is $-2(abc)^2$. Orthogonal diagonalization in any chosen component basis suffices because two alternating tensors occur. This is an algebraic basis choice. No positive spatial distance is used in defining the fronts.

| Rank of restriction | Block rank | Kernel modulo gradients |
|---|---|---|
| 3 | 6 | 0 |
| 2 | 4 | 2 |
| 1 | 3 | 3 |
| 0 | 0 | 6 |

The determinant of the restriction is proportional to $\xi^T\mathrm{adj}(W)\xi$ by cofactors. Thus a metric characteristic is exactly a zero of this quadratic form in the stated block. Invertible Lorentzian $W$ gives the cone of $W^{-1}$ with two kernel directions at a regular front. This does not count propagating modes in a general coupled theory.

## Nine normals or four tangent contacts

Assume at least one noncharacteristic covector exists. In a metric orthonormal frame test the following nine null covectors, with $i,j$ spatial axes,

```math
 (1,\pm e_i),\qquad (1,(3 e_i+4 e_j)/5)\quad (i<j).
```

Put $Q=\mathrm{adj}(W)$. If all nine are characteristic, the opposite pairs give $Q_{0i}=0$ and $Q_{ii}=-Q_{00}$ in matrix notation. Each remaining test kills one spatial off-diagonal. Therefore $Q=m g^{-1}$ with $m\ne0$ by the noncharacteristic condition. This forces $W=\beta g$, and [One](One.md) gives the constant coupling when this holds throughout the region.

With just the first eight, the symmetric matrix $10g^{-1}$ with its two $yz$ off-diagonal entries set to one passes every test. On the ninth, scaled by five, its quadratic form is 24. It is invertible Lorentzian and can occur up to scale as an adjugate by taking $W$ proportional to its inverse. More generally eight linear evaluations impose at most eight constraints on ten entries, and arbitrarily small nonscalar Lorentzian perturbations remain. Nine is sharp for unrestricted quadratic forms and value-only null tests. It is not a minimal count under extra geometric information.

If the two quadrics have the same tangent hyperplanes on four linearly independent common null lines, then $Q\xi_i=m_i g^{-1}\xi_i$. By symmetry the difference of two $m_i$ times the metric pairing of the lines vanishes. Distinct null lines in Lorentz signature have nonzero mutual pairing. Thus all four factors agree and these covectors are a basis. Tangency also follows at smooth contact under local one-sided nesting. Three such lines still leave a free coefficient on the complementary direction. [Exact examples](front.txt) give ranks eight and nine for the three- and four-line tests.

**Finite residuals.** With the displayed normalization of the nine covectors, suppose all evaluations have absolute value at most $\varepsilon$ in fixed units for $Q$. Averages and differences of opposite readings give $|Q_{ii}+Q_{00}|\le\varepsilon$ and $|Q_{0i}|\le\varepsilon/2$. The remaining equations give $|Q_{ij}|\le(1+1+7/5)\varepsilon/(24/25)=85\varepsilon/24$. This controls component error in this frame. A relative claim about $W$ also requires normalization and distance from degeneracy.
