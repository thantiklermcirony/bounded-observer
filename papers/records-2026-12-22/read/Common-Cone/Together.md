[All studies](../../ORDER.md) · [Original source](../../collection/Common-Cone/Together.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When scalar and gauge waves cannot be separated in the experiment

**Joint local classification under a common cone • Research derivation for review**  
[Guide](README.md) · [Gravity](Separation.md) · [Scalar calculation](Scalars.md) · [Gauge calculation](Gauge.md) · [Reproduction](Checks.md)

## 1. The joint problem and answer

A coupled instrument may have no independently propagating scalar and gauge sectors. Here we test the complete symbol at once. Fix undifferentiated field values, work in an oriented orthonormal frame and take the positive branch of [Separation](Separation.md). Put $V_i=(D_i,B_i)$, a column of $2m$ real entries, and $`J=\left(\begin{smallmatrix}0&I\\-I&0\end{smallmatrix}\right)`$. Write $x=(q_A,k_i^A,V_i)$ for all the matter variables at those field values. Define
$$
 j_i(x)=q_A k_i^A+\tfrac12\epsilon_{ijk}V_j^T J V_k .
$$
Use the flux law $j(\nabla H)=j(x)$ for the joint matter energy $H$. Sum repeated indices. The term $\nabla H$ here denotes derivatives with respect to **all** entries of $x$.

Require the following additional inputs.

* A $C^5$ energy on a connected open set of $x$ containing the zero state, invariant under proper spatial rotations, with $H_{qq}(0)>0$ and $H_{DD}(0)>0$.
* On every background in that set, in every direction, all longitudinal scalar modes and transverse gauge modes together have a complete set of speeds $\pm1$ in the metric frame. This uses the first-gradient canonical equations with Gauss and Bianchi restrictions. It is stronger than a single fastest speed.
* If a clock or the rods cease to be usable at zero, a continuation of the **unsolved** normalized energy and both identities to this connected region is an extra assumption. The local clock proof alone does not give that continuation.

After constant linear normalizations at fixed field values, the answer is

```math
 \boxed{H=H_0+\tfrac12 \left(\sum_A(q'_A)^2+\sum_{A,i}(k_i^A)^2+
                   \sum_i |V'_i|^2\right).}
```

Choose arbitrary vectors $L_{AB}=-L_{BA}\in\mathbb R^{2m}$, put $R_{AB}=-J L_{AB}$, and choose any alternating four-form $\mathcal B$ on the scalar labels. The primed arguments are

```math
 \begin{aligned}
 \Omega_i&=\tfrac12\epsilon_{ijk} L_{AB} k_j^A k_k^B,\qquad
 V'_i=V_i+\Omega_i,\\
 q'_A&=q_A+k_i^B R_{AB}^T(V_i+\tfrac12\Omega_i)
       +\tfrac1{3!}\mathcal B_{ABCD}\epsilon_{ijk}k_i^B k_j^C k_k^D .
 \end{aligned} \tag{1}
```

The coefficients may depend on undifferentiated fields subject to the required symmetries. These transformations are statements about the form of the energy. They need not be globally canonical redefinitions of the underlying potentials. The terms can have physical effects beyond the leading wave speed. The claim is local at fixed scalar values and does not select a gauge group.

## 2. The momentum tells us which combinations to test

For unit $n$, the active variations are those of $q$, of $k$ parallel to $n$, and of $V$ perpendicular to $n$. Hold the other components fixed. On this affine slice $j_n=n^i j_i$ is a quadratic form of just the active variables with Hessian $K_n$. Its scalar block swaps $q$ with $k_n$ and its gauge block is that of [Gauge §4](Gauge.md). It is symmetric with $K_n^2=I$ on the active subspace.

Let $P_n$ be the restricted Hessian of $H$. Differentiating $\dot\phi=H_q$, using the divergence equation for $q$ and the two curl equations for $D,B$ gives joint spatial symbol $K_n P_n$. With $`B=\mathrm{curl}\,\mathcal A`$ the signs are $`\dot D=-\mathrm{curl}\,H_B`$ and $`\dot B=\mathrm{curl}\,H_D`$. Connection and charge terms are lower order in the constrained first-order equations. The common-cone test is exactly
$$
 P_n K_n P_n=K_n . \tag{2}
$$
A matrix squaring to identity is diagonalizable over the reals.

At zero, rotation invariance allows a first derivative only in $q$. The scalar off-diagonal block of (2) gives $H_{qq}H_{k_n k_n}=I$ there. Active scalar-gauge cross terms vanish there because the only rotationally invariant $k,V$ coupling is proportional to $\delta_{ij}$. The linear term in the flux law forces $H_q(0)=0$. Its quadratic term compares $j(H''(0)x)$ to $j(x)$. The coefficient of $q V_i$ is $H_{qq}$ times the possible $k_i,V_i$ block, forcing that block to vanish too.

The resulting vacuum Hessian has scalar blocks $M,M^{-1}$ in the momentum and each gradient direction, and a repeated gauge block $S$ with $SJS=J$. Here $M>0$ and $S>0$ by [Gauge §4](Gauge.md). Substitute $q=M^{-1/2}\bar q,\ k_i=M^{1/2}\bar k_i,\ V_i=S^{-1/2}\bar V_i$ to normalize the Hessian to $I$. These substitutions preserve every $j_n$ and its active subspace. We omit bars below.

## 3. Why the proposed family works

At fixed $k$, integrate from parameter zero to one the flow
$$
 \dot V_i=\Omega_i,\qquad
 \dot q_A=k_i^B R_{AB}^T V_i+b_A(k),
$$
where $b$ is the four-form term in (1). Integration gives precisely the factor $1/2$ in (1). The derivative of the gauge part of $j_i$ is
$\epsilon_{ijk}V_j^T J\Omega_k=k_i^A k_j^B V_j^T J L_{AB}$.
This cancels the scalar change since $R=-JL$ and $k_i^A b_A=0$. The inverse has the signs of $L$ and $\mathcal B$ reversed.

This change maps active slices to active slices and is linear in their active coordinates for fixed passive data. For $n=e_1$, $\Omega_1$ depends only on $k_2,k_3$, and $\Omega_2,\Omega_3$ are linear in $k_1$. The contraction $k_i^B V_i$ includes just one active factor in each term, as do the alternating three-gradient products. Rotation gives the result for general $n$.

The active Jacobian $T_n$ is invertible and $T_n^T K_n T_n=K_n$ by preservation of $j_n$, hence also $T_n K_n T_n^T=K_n$. Under composition the active gradient is multiplied by $T_n^T$ and the active Hessian changes by congruence. Both the flux identity and (2) therefore survive in both directions. The normalized free energy satisfies both, proving sufficiency. This argument also lets us remove allowed terms in a Taylor expansion without changing the hypotheses. It concerns pointwise transformations of functions, with no assertion that every transformation integrates to a canonical change of fields.

## 4. What the linearized equation allows

Let $W$ be a symmetric matrix on the full variables satisfying the linearization of (2) at identity. Its active restriction obeys $W_n K_n+K_n W_n=0$ for all $n$. The following rules apply also when $W$ is obtained by freezing all but two slots of a symmetric higher tensor. Write $s$ for a scalar slot ($q$ or $k$) and $g$ for a gauge slot ($V$).

**Scalar pair.** The $q,k_n$ block of $W$ is skew in field indices and $W_{k_n k_n}=-W_{qq}$. Polarize in $n$. For symmetric tensors with at least three scalar slots, $W_{qq}$ vanishes whenever a third scalar slot is frozen. Indeed label the four directions $0,1,2,3$ with $0=q$. Equal labels give the same field matrix up to sign $+,-,-,-$, and distinct labels are antisymmetric under exchange of derivative labels alone. For a fixed third label choose a different repeated label on the first two slots. Commuting whole slots and then exchanging one repeated label with the third shows that the equal-label coefficient is symmetric in its first two field indices and antisymmetric in the last two, so zero, as in [Scalars §3](Scalars.md). Thus three or more scalar slots alternate separately in derivative and field labels.

**Gauge pair.** With gauge indices internal to the blocks,
$$
 W_{V_i V_j}=\delta_{ij}S+\epsilon_{ijm} Z_m,\qquad S^T=S,\quad Z_m^T=-Z_m,
 \qquad SJ+JS=Z_m J+J Z_m=0 .
$$
This follows by testing all transverse planes as in [Gauge §5](Gauge.md). Three gauge slots are alternating in the spatial and internal labels by its repeated-index argument.

**Mixed pair.** Suppress the scalar field index and use rows for gauge slots. The $q,V_j$ equation for $n=e_i$ gives, for $i\ne j$,
$$
 W_{k_i V_j}=\epsilon_{ijm} W_{q V_m} J .
$$
Subtract this antisymmetric term. What remains vanishes on every orthogonal pair, so equals $\delta_{ij}R$ with one common row $R$. The formula holds for all $i,j$ with this added term.

### The mixed cubic slots

For one scalar and two gauge slots set $D_{j\ell}=T(q,V_j,V_\ell)$ and $M_{ij\ell}=T(k_i,V_j,V_\ell)$, now displaying the two gauge indices in row-column order. For each scalar species the rules give
$$
 D_{j\ell}=\delta_{j\ell}S+\epsilon_{j\ell m}Z_m,\quad
 M_{ij\ell}=\delta_{j\ell}S_i+\epsilon_{j\ell m} Z_{im}
           =\delta_{ij}R_\ell-\epsilon_{ijm}J D_{m\ell} .
$$
At $i=j=\ell$ each $R_i=S_i$ is symmetric. At $i=j\ne\ell$ each $R_\ell$ is skew. Hence $R=S_i=0$. At $j=\ell\ne i$ this gives $JZ_i=0$. Taking three distinct indices now requires $JS$ skew. It is symmetric by anticommutation. Thus $S=0$. All $sgg$ components vanish.

For two scalar slots and one gauge slot, $T(q_A,q_B,V_m)$ is symmetric in $A,B$. In $T(q_A,k_i^B,V_j)$ with $i\ne j$ the mixed rule makes the corresponding expression symmetric in $A,B$ while the scalar rule makes it skew. Hence $T(q_A,q_B,V_m)=0$. The remaining entries, displayed as internal columns, are
$$
 T(q_A,k_i^B,V_j)=\delta_{ij}R_{AB},\qquad
 T(k_i^A,k_\ell^B,V_j)=\epsilon_{ji\ell} L_{AB},\qquad
 R_{AB}=-R_{BA},\quad L_{AB}=J R_{AB}.
$$
For the second formula take $i\ne j$ in the mixed rule, or interchange the scalar slots when $\ell\ne j$. The case $i=\ell=j$ vanishes by the equal-label rule. This is precisely the cubic contribution of (1) to the free energy.

### Higher slots

An additional gauge slot in $ssg$ gives zero by $sgg$. Freezing an additional $q$ in $ssg$ kills $R$ by $qqV=0$. Freezing an additional $k_\ell^C$ and exchanging the two gradient slots gives $\delta_{ij}R_{AB,\ell C}=\delta_{\ell j}R_{AC,iB}$. Set $i=j\ne\ell$ to obtain zero. Four gauge slots vanish by alternation among three directions. Thus the fourth-order linear kernel consists only of alternating four-scalar terms. The fifth-order kernel is zero since five scalar labels cannot alternate in four derivative directions.

## 5. Match the derivatives and continue through the whole domain

At the normalized vacuum $H'''$ satisfies the linearized rules. Its purely scalar cubic polynomial must obey the infinitesimal boost relations. Indeed the cubic term of $j(\nabla H)=j(x)$ at $V=0$ is the derivative of that polynomial along $k_i^A\partial_{q_A}+q_A\partial_{k_i^A}$. Of the alternating derivative triples only the three-spatial volume can survive rotations, and a boost removes that coefficient.

The purely gauge cubic also vanishes. In the twice differentiated gauge block of (2) along a gauge direction, the only possible additional term compared with the isolated calculation is the product of mixed blocks of $H'''$ frozen along a gauge direction. These blocks are $sgg=0$. The symmetric fourth derivative restricted to gauge slots therefore obeys exactly [Gauge §5, equation (5)](Gauge.md). Its Gaussian contraction forces the squared norm of the alternating gauge cubic to vanish.

The remaining cubic is the $ssg$ term above. Compose with the inverse of (1) for the matching $L$ and with $\mathcal B=0$ to eliminate it. The quadratic energy is unchanged to second order. Now the fourth derivative satisfies the homogeneous linearized rules since the third derivative vanished. The only possibility has one $q$ and three $k$ slots with completely alternating field indices, exactly the cross term $q_A b_A(k)$ from (1). Remove it by its inverse. The two transformations commute because $k$ is unchanged.

Let $\widehat H$ be the resulting energy. At the origin its Hessian is identity and its third and fourth derivatives vanish. Write the active equations as $\Psi(\widehat H'')=0$. In the finite-dimensional space of symmetric fifth tensors a finite selection of directions suffices to make

```math
 T\mapsto\left[D\Psi(I)\,T(\cdot,\cdot,u,v,w)\right]_{u,v,w}
```

injective, with $u,v,w$ from a basis. Indeed each added direction can reduce a nonzero remaining kernel until it is zero by §4. This injectivity has a bounded left inverse near the identity. Differentiating the quadratic equations three times there gives

```math
 \|\widehat H^{(5)}\|\le C\|\widehat H^{(3)}\|\|\widehat H^{(4)}\| .
```

There is no hypothesis of analyticity. Along each short straight segment the fourth derivative starts at zero and remains zero by the integral inequality with locally bounded third derivative. Then the third derivative stays zero and the Hessian stays identity. The set with those three properties is both relatively open and closed in the connected transformed domain. The transformations are polynomial diffeomorphisms with explicit inverses, so connectedness is preserved. Integrating and using the zero first derivative at the origin proves the formula in §1.

## 6. What this buys

For $n$ scalar and $m$ gauge species, before imposing internal symmetries the mixed cubic freedom at each fixed field value has $2m\binom n2$ real coefficients. In this class a measurement of those coefficients fixes their higher-order completion up to the independent $\binom n4$ scalar coefficients, after normalizing the quadratic part. For two scalar species and a single gauge pair there are two independent mixed coefficients and no four-form. With one scalar the mixed derivative coupling in (1) disappears altogether.

In particular, a cubic-only fit can agree at leading order and be wrong at finite load. The [exact example](../../collection/Common-Cone/mixed_test.txt) includes two pairs and four scalars with both kinds of coupling. Removing the half correction in (1) spoils momentum balance and the cone on the tested states. These are mathematical predictions about response coefficients of an ideal local law. They do not apply unconditionally to effective media, dispersive waves, finite-band measurements or quantum corrections. The admissible coefficient functions, potentials, internal group, field content and quantum dynamics are still undetermined.
