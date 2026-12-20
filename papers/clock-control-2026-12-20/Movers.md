# What a clock can settle and what one tidal pattern would select

[Single-scale test](FACES.md) · [Loop convention](FaceGeometry.md) · [Exact checks](Movers.py)

[The wave analysis](WAVES.md) uses this classification, identifies a growing vacuum mode and states which conclusions remain open on the alternative grid.

Can a source-free tidal field tell us which contraction relates geometry to matter? In this first-order model, one carefully specified tidal pattern suffices **if** a further set of clock and symmetry conditions holds. The calculation also shows exactly where the time sign enters. Changing the tidal pattern can select a positive metric instead, and accepting two incompatible vacuum patterns would force zero coupling.

This is a conditional route from geometry to a conserved table. It does not require a response to depend only on the Einstein table. It allows access to the entire curvature, including parts the Einstein contraction discards. It replaces the face cancellation premise with independent access and calibration conditions. A delayed response shows the price of the replacement.

## 1. Premises and result

Work on the oriented four-direction lattice of the earlier papers with forward differences $\Delta_i=E_i-1$, time coordinate $t=x_0$ and three spatial labels. Use a symmetric step field $h$ and the released first-order loop
$$
K_{ab,cd}=\Delta_a\Delta_d h_{bc}-\Delta_a\Delta_c h_{bd}
-\Delta_b\Delta_d h_{ac}+\Delta_b\Delta_c h_{ad}.
$$
Define the complementary pairs of loop components by
$$
H_{ia,jb}=\tfrac14\sum_{k,l,m,n}\epsilon_{iakl}\epsilon_{jbmn} K_{kl,mn},
\qquad \epsilon_{0123}=1 .
$$
Here $\epsilon$ supplies permutation signs only. This operation uses no scalar product. Interpret the output $W$ as an oriented charge table with ordinary forward divergence $\sum_i\Delta_i W^{ij}=0$. Subtract the output on the uniform reference $h=0$.

Assume the following.

1. The same deterministic, translation-covariant rule works for every compact symmetric step change. All finite signed prescriptions of steps are available for the tests. Output changes are symmetric and conserved. Any controller that can vary at fixed $h$ must either be fixed by the protocol or tested separately.
2. Adding $h_{ij}^{\rm gauge}=\Delta_i\xi_j+\Delta_j\xi_i$ with compact $\xi$ leaves the output unchanged. These changes leave the loops unchanged by commutation. Ignoring them is a physical premise about the output.
3. The **clock cuts** in section 2 hold. In each specified order, no step supplied after the last site needed to form the loop at the event can alter its reading. Four orders are reversed. This is a condition on when a record is settled. Reversibility of a microscopic update alone does not give it.
4. For the real-linear conclusion assume bounded response on a neighbourhood of the zero values of the 15 input sites used by the loop, with the other steps zero. Continuity there suffices. It also suffices to have boundedness on intervals along a spanning family of 20 loop shapes.

**[P] Classification.** Under these assumptions, with no face tests and no assumed linearity, there is a single constant symmetric array $P$ such that
$$
W^{ij}(x)=\sum_{a,b}H_{ia,jb}(x)P_{ab}.
$$
Conversely every such $P$ obeys all four conditions. There are ten free coefficients. The classification makes no presumption about the rank or signature of $P$.

**[P] Selection by a vacuum test.** Add a zero reading for the following input at the origin. Write

```math
\phi(x)=-\binom{x_1}{2}-\binom{x_2}{2}+2\binom{x_3}{2},
\qquad
h=\phi\,\mathrm{diag}(r,1,1,1),\qquad r\ne0 .
```

Only the 15 sites of the loop need the displayed values. Set everything else to zero if desired. Here $\binom{u}{2}=u(u-1)/2$ gives a constant second forward difference of one. The conclusion is

```math
P=\lambda\,\mathrm{diag}(-r,1,1,1).
```

An overall strength remains free, including zero. Two distinct such vacuum ratios force $P=0$. This supplies a loss condition for any proposed nonzero response.

At $r=1$ the selected form is precisely the one in the earlier papers. For the comparison only, use $D=\mathrm{diag}(-1,1,1,1)$ and the [loop identity](FaceGeometry.md) to obtain $W=\lambda D G(h)D$. If the actual oriented charge is identified as $W=DTD$ for the material change $T$, then $T=\lambda G(h)$. A nonzero calibration can be inverted. Face cancellation for these two records follows by summing. The clock identification, sign, normalization and background still need physical justification.

At $r=-1$ the selected form is proportional to the identity. Nothing in the clock cuts, conservation or gauge invariance chooses between those two patterns. An independent reason why one is source-free is essential. Using a field already calculated to be vacuum by the desired equation would only check consistency.

## 2. Which records can change the result?

At the origin the forward loop is determined by the 15-site set

```math
S=\{0\}\cup\{e_a\}\cup\{e_a+e_b:a\le b\}.
```

A cut with rank function $f$ requires agreement of the output whenever two inputs agree on all sites $z$ with $f(z)\le\max_{y\in S} f(y)$. Ties are included. The 24 forward ranks, for distinct ordered spatial indices $i,j$ and independent choices of sign, are
$$
f(t,x)=6t\pm5x_i\pm3x_j .
$$
They increase strictly for a tick with a stay or a single axial hop in either direction. This ordering uses no norm. The four reverse ranks are $-6t$ and $-6t-5x_i$. They increase strictly for the corresponding reversed updates.

These orders can be interpreted as different ways of revealing the independent step records to the same reader. They need no assertion that rotations or boosts are exact lattice symmetries. They do require that the same output can be settled from either time orientation. A reader deliberately adding a wait before finalizing its output need not obey that condition.

Changing one site outside the intersection of all cuts leaves the answer unchanged by at least one cut. Any two compact inputs agreeing on the intersection differ by finitely many such changes. Independent preparation is needed at the intermediate steps.

Write $a\ge b\ge c$ for the sorted absolute values of the three spatial coordinates. All forward inequalities together are $5a+3b\le6(2-t)$. The reverse ones require $t\ge0$ and $6t+5x_i\ge0$. At $t=0$ the spatial coordinates are nonnegative. At most one may equal 2, in which case the others vanish. At $t=1$ at most one is nonzero, of magnitude 1. At $t=2$ all vanish. Thus only four sites beyond $S$ survive,
$$
(0,1,1,1),\qquad e_0-e_i\quad(i=1,2,3).
$$

Gauge changes remove even these. To change the symmetric step at $z=e_0-e_i$ by an arbitrary matrix $A$, choose $\xi_b(z)=-A_{ib}/2$ and $\xi_b(z+e_k)=\xi_b(z)+A_{kb}/2$ for $k\ne i$, zero elsewhere. The missing neighbour $z+e_i=e_0$ has zero value, as required. For $z=(0,1,1,1)$ take $\xi_b(z+e_k)=A_{kb}/2$ for every $k$, zero elsewhere. Direct substitution gives precisely $A$ at that site and zero change at all other surviving sites. The output therefore depends only on $`h|_S`$.

**[P] A delayed counterexample to forward access alone.** Take $W(t,x)=D G(h)(t-1,x)D$. This rule is symmetric, conserved and gauge invariant. Every forward cut passes because $S-e_0$ is earlier than $S$. It agrees with the immediate reading on all time-independent fields. For an isolated unit $h_{22}$ at $-e_0$, its $00$ entry at the origin is $-2$, while the immediate rule gives zero. This fails the reverse time cut. The steady tidal calibration can also be made on a plateau containing both $S$ and $S-e_0$, where it does not detect this lag. A zero test made on a deliberately truncated shape is a different probe. This example separates the forward and two-sided timing requirements. It does not establish minimality of the 28 orders.

## 3. Local gauge equivalence and the available changes in curvature

The space $\mathcal A$ of arrays $H$ is the space of symmetric matrices on the six oriented pairs, skew within each pair, with the single cyclic relation
$$
H_{01,23}-H_{02,13}+H_{03,12}=0 .
$$
It has dimension 20. Both $K$ and $H$ have these algebraic symmetries by substitution. Complementing each pair is invertible and preserves the relation. Also
$$
\sum_i \Delta_i H_{ia,jb}=0
$$
by the antisymmetry of $\epsilon$ and commutation of differences.

Here is a count proving that there are no other local restrictions needed in the argument. For integer $x$, use the basis $\prod_a \binom{x_a}{m_a}$ with $\sum_a m_a=n$. A forward difference lowers the corresponding index by one or gives zero. Call one layer of this basis degree $n$. Values on $S$ specify a unique combination of degrees 0, 1 and 2 by triangular interpolation.

For a symmetric step field of pure degree $n=2$ or $3$, the kernel of the loop consists precisely of symmetrized gradients of vectors of degree $n+1$. To see this, form
$$
\Gamma_{ij,k}=\tfrac12(\Delta_i h_{jk}+\Delta_j h_{ik}-\Delta_k h_{ij}).
$$
Then $2(\Delta_a\Gamma_{ij,k}-\Delta_i\Gamma_{aj,k})=-K_{ai,jk}$. If the loop vanishes, the coefficients of $\Gamma_{ij,k}$ are symmetric in $i,j$ and all the indices of its degree $n-1$ monomial, holding $k$ fixed. Indeed the displayed identity exchanges any monomial index with $i$, and $i,j$ are interchangeable. Thus those coefficients define a vector $\xi_k$ of degree $n+1$ with $\Gamma_{ij,k}=\Delta_i\Delta_j\xi_k$. Subtract the symmetrized gradient of $\xi$ from $h$. Its $\Gamma$ is zero, hence every first difference is zero by $\Delta_i h_{jk}=\Gamma_{ij,k}+\Gamma_{ik,j}$. No constant survives in a pure positive degree. The gradient map is injective at these degrees because applying $\Gamma$ recovers every second difference of $\xi$.

For degree 2 this gives image dimension $10\cdot10-4\cdot20=20$. Degrees 0 and 1 are also pure gauge by the same integration of their constant or zero $\Gamma$, with a linear vector accounting for any constant remainder. Gauge vectors can be cut off outside $S$ and its forward neighbours since only $`h|_S`$ matters. Thus every $H\in\mathcal A$ occurs and the output has the form $F(H)$, with $F(0)=0$.

For degree 3 the map to the four increments $B_i=H(e_i)-H(0)$ has rank $10\cdot20-4\cdot35=60$. Indeed the loop has pure degree 1 and is specified by its increments. These polynomial controls can all be cut off after the sites used by the centre and its four neighbours.

Define $P_i:\mathcal A\to\mathcal D$ by $`(P_i H)_{a,bc}=H_{ia,bc}`$, where $\mathcal D$ consists of arrays $d$ skew in $b,c$ with cyclic sum zero over $a,b,c$. The four independent cyclic relations leave $4\cdot6-4=20$ dimensions. Set $`\mathcal D_i=\mathrm{im}\,P_i`$. This is exactly the subspace with $d_{i,bc}=0$. Indeed the kernel of $P_i$ consists of symmetric arrays on the three pairs avoiding $i$, of dimension 6, giving rank 14. The proposed subspace also has dimension $3\cdot6-4=14$.

For distinct $i,j$, the intersection $\mathcal D_i\cap\mathcal D_j$ has dimension $2\cdot6-4=8$, since each cyclic equation still uses at least one of the two remaining first rows. Any two images therefore span $\mathcal D$. The condition $\sum_i P_iB_i=0$ has rank 20 on the 80 increment coordinates. Its kernel of dimension 60 coincides with the attainable increments by the cubic count. Every such tuple is attainable around any prescribed $H$ by adding degree 2.

## 4. How conservation forces additivity

Write $F_i$ for output row $i$. For every attainable tuple of increments and every $H$, conservation reads
$$
\sum_i \big(F_i(H+B_i)-F_i(H)\big)=0 .
$$
Fix a row $i$ and distinct other indices $j,k,l$. Choose an increment supported on $`\{i,j\}`$ whose value at $i$ is $A$ with $P_i A\in\mathcal D_j$. Independently choose one supported on $`\{i,k,l\}`$ whose value at $i$ is arbitrary $B$. The second is possible since $\mathcal D_k+\mathcal D_l=\mathcal D$. Subtract the conservation equations for the two separate choices from that for their sum at $H=0$. Only row $i$ survives, giving
$$
F_i(A+B)=F_i(A)+F_i(B).
$$

As $j$ varies the allowed first summands $A$ span all of $\mathcal A$ and are closed under rescaling within each such subspace. Indeed $\mathcal D_i$ is generated by $\mathcal D_i\cap\mathcal D_j$ for $j\ne i$. To see this, group components by their three indices counted with multiplicity. Repeated indices involve at most two first rows. For three distinct indices, the cyclic relation is a sum of three numbers equal to zero and is generated by pairs with opposite values. In each case a generator omits at least one first row besides $i$. Every kernel element of $P_i$ is already allowed. Iterating the displayed relation proves additivity for all $A,B$. The boundedness assumption now gives real linearity by the usual additive-function argument along each basis direction.

## 5. The ten possible coefficients

The linear map $`(B_i)_i\mapsto\sum_i F_i(B_i)`$ vanishes on the kernel of $`(B_i)_i\mapsto\sum_i P_i B_i`$. It therefore factors through a single linear map $L:\mathcal D\to\mathbb R^4$, so $F_i(H)=L(P_iH)$.

For independent vectors $a,b$ put $Y=a\wedge b$, meaning $Y_{ij}=a_i b_j-b_i a_j$. The array $H=Y\otimes Y$ belongs to $\mathcal A$ by direct expansion. Its output is
$$
a\otimes L(b\otimes Y)-b\otimes L(a\otimes Y).
$$
By symmetry, both $L$ values lie in the plane of $a,b$. Fix $a\ne0$. The linear map $b\mapsto L(a\otimes(a\wedge b))$ induces a map modulo $a$ that preserves every line. Comparing a pair of independent vectors and their sum shows it is a scalar there. Consequently
$$
L(a\otimes(a\wedge b))=\rho(a)b+p(a,b)a
$$
for a linear functional $p(a,\cdot)$ and $\rho(a)=-p(a,a)$. Set $p(0,b)=0$. Interchanging $a,b$ in the output above shows by symmetry that $p(a,b)=p(b,a)$ for independent vectors. For proportional vectors this follows by the same two-variable identity extended by linearity in the second argument. Explicitly, if $c$ is independent of $a$, compare $p(ta,a+c)$ and $p(ta,c)$ by symmetry for $t\ne0$ and subtract. Hence $p$ is symmetric bilinear with matrix $P$.

On $d=a\otimes(a\wedge b)$ this gives $`L(d)_j=\sum_{k,l} d_{k,jl} P_{kl}`$. These $d$ span $\mathcal D$. Taking $a,b$ as coordinate vectors gives the repeated-index entries. Polarizing in $a$ gives $a\otimes(c\wedge b)+c\otimes(a\wedge b)$, supplying the two-entry generators of each cyclic relation. This proves the classification. The converse follows from pair symmetry, the divergence identity and the loop's stencil. Uniqueness follows from recovering $p$.

## 6. How the tidal test fixes the contraction

Write $(A_1,A_2,A_3)=(1,1,-2)$. For $`h=\phi\,\mathrm{diag}(r,1,1,1)`$ the only nonzero pair entries are

```math
H_{0i,0i}=-A_i,\qquad H_{jk,jk}=r A_i\quad(\{i,j,k\}=\{1,2,3\}).
```

For example $K_{0i,0i}=r A_i$ and $K_{jk,jk}=A_j+A_k=-A_i$. Each off-diagonal reading is $-H_{ij,ij}P_{ij}$ and therefore fixes $P_{ij}=0$ if the reading vanishes. Writing $p_i=P_{ii}$, the four remaining zero readings give
$$
-p_1-p_2+2p_3=0,\quad
-p_0-2r p_2+r p_3=0,\quad
-p_0-2r p_1+r p_3=0,\quad
2p_0+r(p_1+p_2)=0 .
$$
Since $r\ne0$, they force $p_1=p_2=p_3$ and $p_0=-r p_1$.

**A finite tolerance.** Keep the classification assumptions exact. If every output entry on this unit pattern has magnitude at most $\eta$, put $\lambda=(p_1+p_2)/2$. The $00$ and $33$ equations give $|p_3-\lambda|\le\eta/2$ and $|p_0+r\lambda|\le\eta/2$. Subtracting the $11$ and $22$ equations gives $|p_1-p_2|\le\eta/|r|$. The off-diagonal equations now yield

```math
\max_{a,b}|(P-\lambda\,\mathrm{diag}(-r,1,1,1))_{ab}|
\le \eta\,\max(1,1/|r|).
```

Two ratios with bounds $\eta,\eta'$ imply $`2|r-r'|\,|\lambda|\le\eta+\eta'`$. A separate lower bound on the strength could therefore rule out joint acceptance. The tolerances must include calibration and preparation errors. This estimate does not bound the effect of imperfect gauge or timing premises.

**An alternative observation.** Applied to every signed shape at an empty reference, the following reasoning would force the entire response to vanish. The restriction to selected accessible shapes is essential. Suppose the reference is truly empty for ten quadratic readings. Prepare both signs of this one shape. If each absolute reading stays nonnegative for both signs, linearity forces zero for each. Use the vectors $4e_0$, $4e_0\pm e_i$ and $4e_0+e_i+e_j$ for spatial $`i<j`$. Sums and differences against the rest reading first recover each time-space and spatial diagonal component. The three pair readings then recover the remaining entries. This requires an empty baseline and access to both signs. A positive background with small signed changes supplies no such inference. Reading a quadratic table in these directions also requires the project’s clock assumptions.

**Limits.** The [checker](Movers.py) verifies the finite sets, gauge moves, dimensions, contraction signs, two-sign reading directions and three example ratios with integer arithmetic. It also solves the linear conservation equations directly, leaving ten dimensions out of 200. The functional argument for additivity is on paper. The tests specify neither a laboratory clock nor an independent source that realizes either sign of the tidal pattern. The geometric data are freely varied inputs. The proof does not show which histories occur in an unforced world, or determine the nonlinear field equation.
