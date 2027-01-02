# The six-step action is an exact sum of Clifford-square defects

**R566 · Written identities on finite matrices**  
[Vector](Gauge.md) · [Shared pole](paper/SharedPole.pdf) · [Checks](curvature.py) · [Output](curvature.txt)

Take the five fundamental doors $U_i\in U(q)$. Use the same Hermitian four-component spin matrices $S_i=\gamma(r_i)$ as in the paper, where $|r_i|=1$ and $r_i\cdot r_k=-1/4$ for $i\ne k$. All norms are unnormalized Frobenius norms, including the spin trace $`\mathrm{Tr}\,I_4=4`$. Set

```math
S=\frac12\sum_{i<j<k}\|U_i U_j^\dagger U_k-U_k U_j^\dagger U_i\|_F^2 .
```

The original five spin matrices suffice for an exact formula at arbitrary angles. The sine operator of the paired matter representation gives the same leading expression through fifth order. The two formulas have different finite-angle content.

## 1. Keep the original spin matrices

Anchor the return at door $j$, so $V_i=U_i U_j^\dagger$ and $V_j=I$. For each anchor define

```math
M_j=\sum_i S_i\otimes V_i,\qquad
B_j=M_j^2-I_4\otimes\frac{\mathrm{Tr}_{\rm spin}(M_j^2)}4 .
```

The square is an ordinary product. The matrices need not be Hermitian. In commutators below a spin matrix acts with identity on the other factor. The exact result is

```math
\boxed{\displaystyle
 S=\frac{2}{75}\sum_{j=1}^5\left(\|B_j\|_F^2+\|[S_j,B_j]\|_F^2\right).}
```

**Proof.** The grade-two part of a Clifford product is $\gamma(v\wedge w)=[\gamma(v),\gamma(w)]/2$. Therefore

```math
 B_j=\sum_{i<k}\gamma(r_i\wedge r_k)\otimes[V_i,V_k].
```

All pairs touching $j$ drop out. Each unordered triple gives the same squared norm for all three choices of anchor. Indeed multiplying $[V_i,V_k]$ on the right by $U_j$ gives the original difference, whose squared norm equals $`2q-2\mathrm{Re}\,\mathrm{tr}(U_iU_j^\dagger U_k U_i^\dagger U_j U_k^\dagger)`$. Changing the order takes a cyclic shift or conjugation of this trace. Consequently the sum of all squared commutator norms over anchors and unordered pairs is $6S$.

Write $R$ for the four-column matrix of the remaining $r_i$ at this anchor. The simplex Gram matrix gives $\sum_i r_i=0$ and $\sum_i r_i r_i^T=(5/4)I_4$. Thus

$$
 RR^T=\tfrac54I-r_jr_j^T,\qquad
 (RR^T)^{-1}=\tfrac45(I+4r_jr_j^T).
$$

The map from the six independent pair coefficients to the spin bivector is $\wedge^2 R$. Inverting its squared metric gives the exterior square of $(RR^T)^{-1}$. In a basis beginning with $r_j$ this assigns weight $16/25$ to planes perpendicular to $r_j$ and five times that to planes containing it. The operation $[S_j,\cdot]$ on bivectors is twice contraction with $r_j$ in Clifford coordinates, exactly supplying the extra weight four after squaring. Each orthonormal bivector blade and vector blade has squared spin norm four. Hence at each anchor

```math
 \sum_{i<k}\|[V_i,V_k]\|_F^2
 =\frac{4}{25}\left(\|B_j\|_F^2+\|[S_j,B_j]\|_F^2\right).
```

Summation proves the formula. In particular, anchoring removes the linear dependence among the five simplex vectors without discarding any commutator.

## 2. A five-generator check on the same four spin components

Use the paper's chirality involution $\chi$ and put $\Gamma_i=(2S_i+\chi)/\sqrt5$. Their anticommutators are $2\delta_{ik}I$. The pair blades $\Gamma_i\Gamma_k$ for $`i<k`$ are mutually trace orthogonal, each of squared norm four. A product of two or four distinct generators has zero trace by conjugating by one of them. Set $N_j=\sum_i\Gamma_i\otimes V_i$. The same pair calculation gives

```math
 S=\frac{1}{24}\sum_j\left\|N_j^2-I_4\otimes\sum_i V_i^2\right\|_F^2 .
```

Equivalently let $F=\sum_i\Gamma_i\otimes U_i$. Project $F(\Gamma_j\otimes U_j^\dagger)F$ onto the span of the ten distinct triple blades in the spin factor. Those blades are mutually trace orthogonal and orthogonal to all five generators by the same trace argument. Terms with repeated indices give only generators. Each remaining unordered pair $i,k$ contributes exactly the alternating difference of the two three-door words with middle index $j$. The squared norms of the five projections therefore also sum to $24S$. Anchoring prevents different middle choices from being combined before the norm is taken.

## 3. The exact lift and its nonnegative remainder

Distinguish two operations on matrices. Write $`\mathrm{ad}_V(T)=VT-TV`$ and $`\mathrm{Ad}_U(T)=UTU^\dagger`$. Apply the linear map $\mathrm{ad}$ to each matrix coefficient of $B_j$ to give $L_j$. Equivalently $L_j$ is the bivector part of $`(\sum_i S_i\otimes\mathrm{ad}_{V_i})^2`$ by the commutator identity for derivations. The lift has an exact norm factor. On the $q^2$-dimensional matrix space,

```math
\|\mathrm{ad}_A\|_F^2=2q\|A\|_F^2-2|\mathrm{tr}A|^2 .
```

Expand $A\otimes I-I\otimes A^T$ in row-wise vectorization. Every coefficient here is a sum of commutators and hence traceless. The squared norm factor $2q$ applies also to the contracted terms.

On spin bivectors define the positive operator $W_j L=L+[S_j,[S_j,L]]$. Its quadratic form is $`\|L\|_F^2+\|[S_j,L]\|_F^2`$. On each bivector the second term of the operator equals four times projection onto planes containing $r_j$. These projections sum to $(5/2)I$ because each coordinate plane has two legs and $\sum_j r_jr_j^T=(5/4)I$. Thus $\sum_j W_j=15I$. Put $`L_*=\sum_j W_j L_j/15`$. Completing the square gives

```math
\boxed{\displaystyle
S=\frac{\|L_*\|_F^2}{5q}+
\frac1{75q}\sum_j\langle L_j-L_*, W_j(L_j-L_*)\rangle .}
```

The second term is nonnegative and vanishes exactly when all five lifted bivectors agree. This separates an averaged curvature estimate from the price of disagreement between anchors. A finite-angle equality using only the averaged term would require that extra condition. The decomposition uses the actual fundamental representatives. Only the entire action is required to be invariant under independent scalar rephasings.

## 4. Common tangent with the paired matter operator

At fixed Hermitian $A_i$ write $U_i=\exp(ia A_i)$ and $A_\mu^{\rm tan}=\sum_i r_{i\mu}A_i$ for $\mu=1,\ldots,4$. The simplex sum vanishes, so for every anchor,

$$
 M_j=ia\sum_\mu\gamma_\mu\otimes A_\mu^{\rm tan}+O(a^2),\quad
 B_j=-a^2 B+O(a^3),\quad
 B=\sum_{\mu<\nu}\gamma_\mu\gamma_\nu\otimes[A_\mu^{\rm tan},A_\nu^{\rm tan}].
$$

Consequently $`L_j-L_*=O(a^3)`$ and the disagreement term is $O(a^6)$. Using $`\|\mathrm{ad}(B)\|_F^2=2q\|B\|_F^2`$ coefficientwise, and the spin trace, gives the tangent action

```math
 S=\frac85\,a^4\sum_{\mu<\nu}
 \|[A_\mu^{\rm tan},A_\nu^{\rm tan}]\|_F^2+O(a^6).
```

There is no fifth-order term. Sending $a$ to $-a$ takes each six-link trace into itself by cyclic rotation through three positions. The action is analytic and even.

Now use the [paired representation](paper/SharedPole.pdf) of the doors,

```math
 Q_i=\mathrm{Ad}_{U_i},\quad X=\tfrac15\sum_i Q_i,\quad
 \Delta=\tfrac{25}{4}(I-XX^\dagger),\quad
 D=\sum_i S_i\otimes\frac{Q_i-Q_i^\dagger}{2i}.
```

Write $`H_i=\mathrm{ad}_{A_i}`$. Then $Q_i=\exp(iaH_i)$ and $D=a\sum_i S_i\otimes H_i+O(a^3)$ is odd. The bivector part of $D^2$ is $a^2\mathrm{ad}(B)+O(a^4)$, since $`[H_i,H_k]=\mathrm{ad}_{[A_i,A_k]}`$. Its scalar part, after dividing out the spin identity, is

$$
 a^2\left(\tfrac54\sum_i H_i^2-\tfrac14(\sum_i H_i)^2\right)+O(a^4).
$$

Expansion of $XX^\dagger$ gives exactly the same quadratic term in $\Delta$ with error $O(a^3)$. The scalar residual is orthogonal to the spin bivector in the spin trace, so its squared norm enters only at sixth order. Thus

```math
\boxed{\displaystyle
 S=\frac1{5q}\|D^2-I_4\otimes\Delta\|_F^2+O(a^6).}
```

This is a fixed-matrix tangent statement. It uses the representation and Clifford coefficients as supplied. It neither identifies a continuum field theory nor selects the number of doors.

## 5. Why the tangent formula stops

Take $q=2$, the first two fundamental doors the Pauli $X_{\rm P},Z_{\rm P}$ and the remaining three identities. Exactly three unordered triples contain both noncommuting doors, each contributing four to the action. Thus $S=12$. All five paired operators are commuting Hermitian involutions. Hence $D=0$, while $X$ has eigenvalues $1,3/5,3/5,1/5$ and $\Delta$ has eigenvalues $0,4,4,6$. The proposed paired square yields $4(16+16+36)/10=27.2$. The anchored identities still give 12.

There is a simpler commuting control. Take $q=2$, one Pauli $Z_{\rm P}$ and four identity doors. Every fundamental return commutes, so $S=0$. The paired square gives $4(16+16)/10=12.8$ from the two transverse entries. Agreement at leading order cannot authorize a finite-angle substitution of the paired sine square for the ring action.
