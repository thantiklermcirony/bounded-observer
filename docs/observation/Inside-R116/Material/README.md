[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R116/Material/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# When all scalar signals agree with each other

**Conditional classification in four spacetime dimensions.** Two or more fields, arbitrarily many polarizations, five continuous derivatives, no analyticity requirement. The shared signal cone may change with the background. This is a mathematical result within a specified class of local actions. It does not establish the postulates in nature.

[Removing the Lorentz assumption on the vacuum coefficients](Shear.md) · [Local theorem without vacuum symmetry](Shear.md) · [Fifth derivative in Lean](Kernel.md) · [Polynomial laws](Polynomial.md) · [Independent algebra checks](../../../../papers/observation-2026-12-24/Inside-R116/Material/check.py) · [Recorded output](../../../../papers/observation-2026-12-24/Inside-R116/Material/check.txt)

Imagine all the waves changing their speeds together as the material is loaded. Their mutual agreement could conceal the change. How many different laws can do this? Under the hypotheses below the entire gradient dependence is fixed by the potential, the quadratic and quartic responses at zero load. There is exactly one freely adjustable scalar coefficient beyond the quadratic law in the part that affects the cone. It can produce a determinant square root.

## 1. Statement

Fix the field values throughout. Write $X_{a\mu}=\partial_\mu\phi^a$ for the $n\times4$ matrix of first derivatives, $n\ge2$. Assume a real $C^5$ Lagrangian $L(X)$ on a connected open domain containing $X=0$. No constraints on the gradient entries are imposed within this domain. Take $m=\mathrm{diag}(1,-1,-1,-1)$ in a frame for the underlying Lorentz structure. We assume Lorentz invariance of the Taylor coefficients through order four at zero under the proper connected group. This structure is an input, for instance from an independent flux law. We do not use a separate signal to identify the propagating cone with $m$.

Define the field matrix of the principal symbol by

```math
 Q_{ab}(k)=\sum_{\mu,\nu}L_{X_{a\mu} X_{b\nu}}\,k_\mu k_\nu.
```

Require that at each background $X$ the symbol factors as

```math
 Q(k)=P(X)\, [k^T h(X) k], \qquad P>0,\quad h\text{ Lorentzian}.
 \tag{1}
```

Here $P$ is symmetric positive definite and $h$ is symmetric, both nonsingular. At zero choose the sign so the time kinetic energy is positive. In particular $`Q(k)|_0=G(k^Tmk)`$ with $G>0$. Choose a constant field basis with $G=I$. No invariance under field rotations is assumed.

Equation (1) follows if a regular, positive time Hessian and a common pair of distinct real characteristic roots in each nonzero spatial direction come with a complete set of modes. Each root then has the full $n$-dimensional field kernel, by the companion linearization. The quadratic matrix pencil vanishes at both roots. Division by its time Hessian makes it a scalar monic quadratic times the identity. Its linear and constant coefficients are homogeneous of spatial degrees one and two, respectively. Strict root separation gives the Lorentz signature by completing the square. Merely raising an irreducible characteristic polynomial to a power can conceal defective modes and is insufficient.

**Result.** Put $S=XmX^T$. In the normalized field basis the full answer on the domain is

```math
 \boxed{
 L(X)=L(0)+
 \begin{cases}
 \frac12\mathrm{tr}\, S,& c=0,\\
 \dfrac{1-\sqrt{\det(I-cS)}}{c},&c\ne0
 \end{cases}
 +\sum_{a<b<d<e} A_{abde}\det X_{[abde]} .}
 \tag{2}
```

$X_{[abde]}$ consists of the four indicated rows. The scalar $c$ and all the alternating coefficients $A$ are independent of the gradients. They, $G$ and $L(0)$ may depend on the field values. The square root uses the branch with $I-cS>0$ connected to zero. The two signs of $c$ are allowed by these hypotheses. A parity condition on true scalars eliminates the alternating terms. These terms do not affect the principal symbol, but field-dependent coefficients can affect other parts of the equations.

The determinant family is of Dirac–Born–Infeld type. The agreement of propagation speeds for adiabatic and entropy modes in multifield DBI inflation has long been studied. [Langlois, Renaux-Petel, Steer and Tanaka](https://arxiv.org/abs/0806.0336) treat that direction in a cosmological setting. The question here runs in reverse and uses a full open set of gradients. We make no priority claim.

## 2. The cone and a way to distinguish the two cases

For $c\ne0$ put $D=\det(I-cS)$ and $R=(I-cS)^{-1}$. Differentiating the square root gives $`dL=\mathrm{tr}(P\,dS)/2`$ for the determinant part, with

```math
 P=\sqrt D\,R,\qquad
 dP[U]= c\sqrt D\left(RUR-\tfrac12\mathrm{tr}(RU)R\right).
```

In a rank-one variation $\delta X=u k^T$ set $b=Xmk$. Then $\delta S=ub^T+bu^T$ and $\delta^2 S=2(k^T m k)uu^T$. The two terms involving $(u^TRb)^2$ cancel. Each minor is affine along this variation since any two inserted rows are proportional. Thus

```math
 Q(k)=P\big(k^T m k+c\,b^TRb\big),\qquad
 h=m+c\,mX^TRXm=(m^{-1}-c X^TX)^{-1}.
 \tag{3}
```

This verifies the converse for (1) on the connected positive branch. A particular laboratory time choice imposes more. For example at $c=-1$ with first gradient row $(2,2,0,0)$ and the rest zero, $S=0$, $P=I$, yet $h^{00}=-3$. This cone is still Lorentzian. A positive time Hessian in the original frame requires $h^{00}>0$. The two-copy experiment requires the stronger positive energy condition separately. The inverse identity follows by multiplication. At $c=0$ take $P=I, h=m$.

**One comparison after the classification.** Pick one nonzero loaded background and one underlying null covector $k$ with $Xmk\ne0$. Such a choice exists since null covectors span the four-dimensional space. If this same covector is characteristic for the signals, (3) gives $c=0$ because $R>0$. For fixed field values that one successful comparison excludes the nonlinear branch on the entire connected domain. An empty background or a direction with $Xmk=0$ cannot do this. Testing (1) throughout the domain remains a separate hypothesis. An approximate match does not give exact rigidity.

For a purely temporal load $X_{a0}=v_a$ the squared speed is $`s^2=1-c\,v^Tv`$. With nonzero load this gives the calibrated estimate $c=(1-s^2)/(v^Tv)$. For example, an absolute error $\varepsilon$ in $s^2$ and an exact known load give an error at most $\varepsilon/(v^Tv)$ in $c$. In this normalization the $c>0$ branch slows the waves under a time load. Comparison of the scalar modes only with each other cannot see the common shift through a polarization splitting.

## 3. Determine the fourth jet at zero

Lorentz invariance leaves no odd Taylor terms of order one or three. The quadratic term is $\mathrm{tr}(S)/2$. The fourth-order homogeneous term $F$ is quadratic in the Gram entries $S_{ab}$ plus a sum of four-row minors. Here is a short tensor justification of these low-order facts. Complexify the infinitesimal invariance equations and multiply the spatial coordinates by $i$. The standard rotation algebra in four variables now acts, so real proper rotations in these transformed variables preserve the tensors. A flip of any pair of axes forces index counts to have the same parity. In degree four the case of four odd counts is alternating by permutations accompanied by sign corrections. For even counts, permutations equate all components with the same pairing of distinct axes. The component with all four indices equal is the sum of the three pairing components, by evaluating on a unit vector halfway between two axes. This gives precisely the products of two metrics and the volume tensor after undoing the transformation.

The coefficient of order two in the Hessian at zero must be tangent to the rank-one factorization (1). Indeed, the term linear in $X$ in the Hessian vanishes. Near the nonzero symbol at zero, its factors can be chosen smoothly by fixing one nonzero component of $h$ to unity. Hence for the quartic $F$,

```math
 Q_F(k)=U(X)(k^T m k)+I\,N_X(k),
 \tag{4}
```

where $U$ is a symmetric field matrix and $N_X$ is a scalar quadratic form in $k$.

Restrict to any two-dimensional orthonormal field plane. Take both background and variations in this plane. All minors vanish, so write $F=f(S)$ there with a symmetric $2\times2$ Gram variable. Define the constant linear map $T$ by $`df=\mathrm{tr}(T(S)\, dS)/2`$. In the two-field restriction

$$
 Q_F(k)u=T(S)u(k^Tmk)+T(ub^T+bu^T)b,\quad b=Xmk .
$$

Choose two independent spacelike rows spanning a negative plane. There exists $k$ of nonzero norm with $b=0$, and $k\mapsto b$ is onto. Equation (4) first gives $U-T(S)$ scalar in the plane, then $`T(ub^T+bu^T)b=u\,w(b)`$ for some quadratic $w$. Contract with $u$ and interchange $u,b$. Symmetry of the output of $T$ gives $|u|^2 w(b)=|b|^2 w(u)$, so $w(b)=c|b|^2$.

The unique solution is $T(Z)=c(Z-\mathrm{tr}(Z)I/2)$. Substitution verifies it. For uniqueness the difference tensor $K_{ijkl}$, acting on the last two symmetric indices, obeys $K_{ijkl}b_j u_k b_l=0$. It is antisymmetric in slots 2 and 4 and symmetric in slots 3 and 4. These two transpositions obey the braid relation, which gives opposite signs for the same permutation. Therefore $K=0$.

Integrating gives

```math
 f(S)=\frac c4 \mathrm{tr}(S^2)-\frac c8 (\mathrm{tr}\, S)^2 .
 \tag{5}
```

The coefficient is the same for every plane. Any line in it fixes $c$ by (5) on a non-null single gradient, and any two field lines lie in a common plane. Subtract (5) globally and remove the volume terms. The remaining quadratic polynomial in $S$ vanishes on all $S=-uu^T-vv^T$ because these are realized within field planes. Polarizing in the two rank-one summands kills the entire polynomial since rank-one matrices span symmetric matrices. Equation (5) is precisely the fourth-order term of (2).

## 4. Why the fifth derivative has no freedom

The following linear algebra step rules out smooth corrections invisible at zero. Let $p(Y)$ be a homogeneous polynomial of degree five in four columns $Y_i\in\mathbb C^n$ with $n\ge2$. Write $\partial_{ia}$ for a derivative in entry $a$ of column $i$. Assume its symmetrized Hessian has the form

$$
 \tfrac12(\partial_{ia}\partial_{jb}+\partial_{ib}\partial_{ja})p
 =\delta_{ij} U_{ab}(Y)+\delta_{ab} V_{ij}(Y).
 \tag{6}
$$

Then $p=0$. The calculation over complex coordinates handles a Lorentzian factor by the same fixed change of basis as above. No symmetry of $p$ under rotations is assumed.

**Step A.** For distinct $i,j$, $V_{ij}$ depends only on columns $i,j$. Indeed, for $k$ a third distinct column define
$T_{abc}=\partial_{ia}\partial_{jb}\partial_{kc}p$.
Symmetrizing any two of $a,b,c$ gives a multiple of the corresponding delta. For instance $(T_{abc}+T_{bac})/2=\delta_{ab} A_c$, where $A_c=\partial_{kc}V_{ij}$. Write the other two vectors as $B_b$ and $C_a$. For $a\ne b$,

$$
 T_{aab}=A_b,\qquad T_{aba}=B_b=-A_b,\qquad
 T_{baa}=C_b=-A_b .
$$

But $T_{aba}+T_{baa}=0$, so $A_b=0$ for every $b$.

**Step B.** Each $V_{ij}$ is zero off the diagonal. Rotate $i$ and a third column $k$ into their normalized sum and difference, holding $j$ fixed. Equation (6) is covariant under this change of basis. By Step A, $V_{ij}+V_{kj}$ depends on $Y_i,Y_k$ only through $Y_i+Y_k$. Its mixed derivative in the original $Y_i,Y_k$ is zero by Step A applied before the rotation. Thus its Hessian in the sum variable is zero. This makes $V_{ij}$ affine in $Y_i$ and likewise in $Y_j$. Since $V_{ij}$ is homogeneous of degree three and uses just those columns, it vanishes. The same argument in every rotated column basis makes $V$ a scalar matrix. Absorb it into $U$.

**Step C.** The remaining $U$ is constant. The whole block $\partial_{ia}\partial_{ib}p$ equals $U_{ab}$ for each $i$. Differentiate in a distinct column $j$. The tensor $\partial_{ia}\partial_{ib}\partial_{jc}p$ is symmetric in $a,b$ and antisymmetric in $b,c$ by the vanishing mixed symmetrization in (6). The braid relation again forces zero. For any $j$ we can choose $i\ne j$, proving the assertion. Homogeneity now gives $U=0$.

Every fifth derivative of $p$ has at least two derivative slots from the same column. Such a pair has zero Hessian block. Thus $p$ is zero. The use of four columns and five derivatives in this last argument is essential.

## 5. From the fourth jet to the entire connected domain

Flatten the symmetrized Hessian of $L$ into a rectangular array indexed by symmetric field pairs and symmetric spacetime pairs. Call the linear operation $S_2$. Equation (1) implies all two-by-two minors $\Phi$ of this array vanish. At a nonzero rank-one array the common kernel of their differentials is exactly the tangent space to rank one. One can use a nonzero pivot entry to express each other entry from its pivot row and column and differentiate.

Differentiate $\Phi(S_2 L'')=0$ three times in the gradient variables. This is a linear system for the symmetric fifth derivative $L^{(5)}$,

```math
 \mathcal A(L'')\, L^{(5)}=\mathcal B(L'',L^{(3)},L^{(4)}).
```

In the homogeneous system each contraction of the fifth tensor with three arbitrary gradient directions gives, after $S_2$, a tangent array of the form $P\otimes V+U\otimes h$. By separate invertible changes in field and spacetime bases, made only at this point, the two factors $P,h$ become identity matrices over the complex numbers. The quintic polynomial of the transformed tensor then satisfies (6). Section 4 proves the kernel is zero. Therefore some square subsystem with as many rows as unknowns has a nonzero determinant locally. Solving it expresses the fifth derivative as a smooth function of the lower jet near that point.

Along any smooth path in the gradient domain the jet through order four now obeys a locally Lipschitz ordinary differential system. Derivatives of the lower entries follow by the chain rule, and the highest entries use the solution just obtained. Coincidence of two jets at one point implies local coincidence along the path. This works for $C^5$ functions and needs no Taylor-series convergence. By Section 3 the formula (2) matches the initial jet. By Section 2 it has the required factorization wherever its positive branch exists. Uniqueness propagates agreement along any piecewise smooth path from zero in that branch.

Finally, that branch cannot end at an interior point of the assumed regular domain. Suppose $I-cS$ first became singular there. The matrix $m^{-1}-c X^TX$ would be singular by the determinant identity $\det(I-AB)=\det(I-BA)$, yet nonzero since $m^{-1}$ is indefinite and $cX^TX$ semidefinite. Along the path before the endpoint this matrix is proportional to the inverse of the normalized cone by (3). The actual cone admits a continuous nondegenerate normalization near the endpoint using a nonzero pivot in (1). A nonzero limit of scalar multiples of a continuously invertible matrix there must be invertible. This contradiction completes the proof.

## 6. Limits and checks

- One field fails Step A. A single scalar can have a more general dependence on its Lorentz norm.
- Agreement only on homogeneous time loads is too weak. For instance, add a multiple of the square of a two-row Gram determinant to the free action. On rank-one gradients the determinant and its first derivative both vanish, so the squared determinant changes no principal symbol there. Off that set the extra term is of degree eight and violates (2). Small backgrounds retain the ordinary positive time Hessian.
- Requiring a connected gradient patch through zero matters. The proof does not classify disconnected high-load phases, gauge-constrained multiplets, or dependence on higher derivatives. The Lorentz invariance at zero, the complete modes and the full open set in (1) are physical hypotheses. They do not follow from finiteness of memory alone.
- Run `python -B check.py` with Python 3.10 or later. For two, three and four fields the script independently constructs the tangent equations on symmetric derivative entries, with a separate degree-four run adding the Lorentz-generator equations. The last three lines test the unrestricted cubic and quartic argument of the extension. The resulting nullities modulo 1009 give upper bounds over the reals by integer minors. The explicit solutions saturate these upper bounds. Separate exact rational rank-one variations of the determinant verify (3) on eight examples. The algebra checks are finite tests. The general classification uses written mathematics. The [fifth-order kernel](Kernel.md) has a separate Lean proof.
