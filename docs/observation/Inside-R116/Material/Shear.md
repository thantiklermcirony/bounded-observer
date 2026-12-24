[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R116/Material/Shear.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Deriving the vacuum symmetry up to a change of variables

[Main theorem and algebra](README.md) · [Checks](../../../../papers/observation-2026-12-24/Inside-R116/Material/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R116/Material/check.txt)

**Stronger local result.** Drop the Lorentz invariance assumption on the Taylor coefficients in the main theorem. Keep all the other hypotheses, including the shared nondegenerate Lorentzian characteristic cone with positive field factor at each background. At zero gradient the symbol itself now supplies both forms. Normalize them by separate real linear changes of bases so that the symbol at zero is $I(k^Tmk)$. This uses its measured signature. No orientation of the gradients relative to the cone is assumed.

In a neighbourhood of zero the full answer is

```math
 L(X)=\det R\,L_c(X R^{-1})+N(X),
 \qquad R=I_4+BX,
 \qquad B\in\mathbb R^{4\times n},
 \tag{1}
```

where $L_c$ is the normalized quadratic or determinant expression in the [main formula](README.md), with zero constant and no alternating terms. $N$ is a linear combination of **all** minors of $X$ including the constant and the entries. As before, all coefficients are taken at fixed field values. They are allowed to vary with those values.

The change $x\mapsto x+B\phi$ for constant $B$ would transform the gradient and volume element exactly this way. For field-dependent $B$ the pointwise classification does not imply any globally integrable change of spacetime coordinates. Nor need a redefinition mixing spacetime and field variables preserve a particular apparatus.

**Consequence.** If just the first variation of the conformal propagation cone with load vanishes at zero then $B=0$. In particular gradient reversal symmetry suffices. With reversal, odd minors vanish as well. Even minors of order two and four can still remain. The order-two ones illustrate the difference between constraining a wave operator and demanding invariance of the entire action. When $B=0$ the positive-branch continuation argument in the main theorem applies throughout the connected domain. No external Lorentz invariance postulate on the Taylor coefficients is required for this version.

## 1. The transformation preserves one cone

Set $Y=XR^{-1}$, $T=I_n-YB$. In the variation $X+tuk^T$ the determinant of $R$ is affine with relative slope $\gamma=k^TR^{-1}Bu$. The first two derivatives of $Y$ at zero are

```math
 Y'=Tu\,(R^{-T}k)^T,\qquad Y''=-2\gamma Y'.
```

The contribution from $Y''$ cancels the differentiated volume term. Thus the symbol of $`\det R\,L_c(Y)`$ is

```math
 \det R\, T^T P_c(Y) T\ \big[k^T R^{-1} h_c(Y)R^{-T} k\big] .
```

All minors have zero second variation along a rank-one direction. Near zero $T$ is invertible and $\det R>0$. In the normalization of the main theorem the inverse spacetime form in this factorization is

$$
 R^T m^{-1}R-cX^TX .
$$

The first variation of the contravariant form at zero is $-BXm-mX^TB^T$. It determines $B$ even modulo a position-dependent conformal scale. In diagonal coordinates, an off-diagonal entry $ij$ reads off row $i$ of $B$ by varying column $j$ alone.

## 2. The third derivative determines the shear

Remove the constant and linear terms. After subtracting the normalized quadratic model the remaining Taylor quadratic has vanishing symmetrized Hessian. Such a homogeneous polynomial is a sum of minors. Indeed its coefficient tensor, symmetric under simultaneous permutations of paired indices, is alternating in the spacetime indices because all mixed symmetrizations vanish, hence alternating separately in field indices as well. This argument applies in every degree at least two. Remove those minors too.

The cubic now obeys equation (6) in [Section 4](README.md) since the first change of a rank-one array is tangent to rank one. Work in complex coordinates with the cone at zero transformed to the identity. Denote the columns by $Y_i$ here as dummy polynomial variables. By Step A of that argument, for $i\ne j$ the linear form $V_{ij}$ depends only on $Y_i,Y_j$. Rotating $i$ with any third column $k$ shows that $V_{ij}+V_{kj}$ depends on those two columns only through their sum, holding $j$ fixed. Their coefficients must agree. Symmetry of $V$ therefore gives

$$
 V_{ij}=\ell_j(Y_i)+\ell_i(Y_j)
$$

for some linear functionals $\ell_i$. This is exactly the off-diagonal first variation produced by the model (1) with rows of $B$ equal to $-\ell_i$ in these coordinates. The construction gives a real $B$ after returning to real coordinates by uniqueness and complex conjugation.

After subtracting the sheared quadratic model the residual cubic has $V_{ij}=0$ for $i\ne j$ in this basis. We also need this for rotated bases. Rotate any pair $i,j$ to sum and difference. The transformed off-diagonals with a third index $k$ remain zero, so the representation just proved forces all transformed $\ell_i$ to vanish. In particular the off-diagonal of the rotated pair vanishes. Thus the original diagonal entries coincide. Absorb the scalar $V$ into $U$ as in Step B. Step C then forces $U=0$ by homogeneity. This leaves only cubic minors, which can be subtracted.

## 3. The fourth derivative determines one number

The actual symbol and the sheared quadratic model now have the same value and first derivatives at zero. The difference of their second derivatives is tangent to rank one. This follows by subtracting the twice differentiated minor equations, whose quadratic contributions in the first derivatives cancel. Consequently the residual quartic satisfies equation (6).

For $i\ne j$, Step B through the affine-dependence argument implies that $V_{ij}$ is bilinear in $Y_i,Y_j$. Write $V_{ij}=Y_i^TC_{ij}Y_j$. The same rotation with a third column makes $C_{ij}$ independent of $i$ at fixed $j$. Since $C_{ji}=C_{ij}^T$ and there are at least three columns, these matrices equal one symmetric $C$.

Differentiate the mixed Hessian identity for columns $i,j$ twice more, once in each of those columns. With $D_i(u)$ denoting differentiation along $u$ in column $i$, the quartic $p$ satisfies

$$
 D_i(u)D_j(u)D_i(v)D_j(v)p=(u^Tu)(v^TCv).
$$

Interchanging $u,v$ proves $C$ is scalar. The quartic term (5) of the main theorem gives exactly $C=cI$ because the quadratic variation of the cone is $c X^T X$ in identity coordinates. The shear does not change this quartic difference between the $c$ model and the $c=0$ model. Subtract the matching difference. The residual has zero off-diagonal entries, also after any pair rotation since the untouched zero off-diagonals with a third index force the transformed $C$ to vanish. Step C again leaves only minors.

The jet through degree four is now completely matched. The fifth-derivative kernel argument and ordinary differential uniqueness in [Sections 4–5](README.md) finish the local proof. This conclusion constrains the principal dynamics of a regular first-gradient action. It supplies neither a reason all signals must agree nor a selection of which signals exist.
