# What if the finer clock misses?

**R522 · A sufficient tolerance in four levels**  
[Exact theorem](Root.md) · [Exact finite lists](guard.py) · [Output](guard.txt)

Assume an exact tetrahedral active action on two levels with a partner of dimension $m\le2$. Let $G$ be a fixed unitary commuting with $A\otimes I$. Thus $G=P_+\otimes U+P_-\otimes V$ for arbitrary unitaries on the partner. We relax the cube identity and allow infinite order. Define $W=(A^\dagger\otimes I)G^3$.

Either of these conditions forces the full active $SU(2)$ in the closure, with the entire partner restored in the limit.

* For $m=1,2$, $`\inf_{|\lambda|=1}\|W-\lambda I\|_{\rm op}<23/400`$.
* For $m=2$, the mean same-state return $`s(W)=(4+|\mathrm{tr}\,W|^2)/20`$ is above $399471/400000=0.9986775$. A calibrated second-moment ensemble suffices.

The constants are sufficient. No optimality is claimed. Exact commutation here means no mixing of the two eigenspaces of the coarse clock. A good cube return alone has not established this. For a noisy implementation only a justified model or bounds on additional imperfections can license the inference.

## The finite alternative on any missing sector

The support argument in section 3 of [Root](Root.md) still applies since it only uses the controlled form of $G$. Suppose a complement of dimension $`q\in\{1,2\}`$ remains. Restrict the partner to it. The identity component of the full closure acts there only on the partner. It commutes with both $T$ and $GTG^\dagger$ there by normality. The closed subgroup generated just by these two finite groups therefore has finite image there. Indeed its own identity component centralizes the image, and the scalar-on-irreducibles determinant argument of section 3 applies to these finite generators. This step uses no torsion of $G$. Equivalently one can take the identity component after restriction since a continuous image of a compact Lie group has the image of its identity component as its identity component.

Set $D=VU^\dagger$. Factoring $G=(P_+\otimes I+P_-\otimes D)(I\otimes U)$ shows that $T$ and $GTG^\dagger$ preserve each eigenspace of $D$ on the partner. For an eigenvalue $e^{i\delta}$ the two actions on the qubit are the initial tetrahedron and a copy rotated about the axis $(1,1,1)/\sqrt3$ through $\delta$. They must together generate a finite group of rotations.

### Which twists can be finite?

For a finite rotation group of order $h$ containing the tetrahedron, count pairs consisting of a nonidentity rotation and a pole it fixes on the sphere. There are $2(h-1)$. An exceptional pole orbit with cyclic stabilizer of size $d>1$ contributes $h(1-1/d)$. Thus there are at most three exceptional orbits. One is too few and two would force both stabilizers to be the whole group, contrary to the distinct axes. For three ordered stabilizers $p\le q'\le r$,

$$
1/p+1/q'+1/r=1+2/h.
$$

The case $p=q'=2$ would have just two poles in the remaining orbit, insufficient for the eight threefold poles of the tetrahedron. The possibilities are $(2,3,r)$ with $r=3,4,5$ and orders $12,24,60$. See [Poles.lean](Poles.lean) for the arithmetic. In particular every rotation order is at most five.

Compare the three old coordinate half-turns with one conjugated coordinate half-turn. Their products have squared spinor half-traces equal to the squares of the entries of one column of the twist rotation matrix. Each column entry must therefore be in

```math
\{0,\ \pm1,\ \pm1/2,\ \pm\sqrt2/2,\ \pm(1+\sqrt5)/4,\ \pm(\sqrt5-1)/4\}.
```

The three entries sum to one since the diagonal axis is fixed. Their squares sum to one. Checking the $11^3$ triples by integer coefficients of $1,\sqrt2,\sqrt5,\sqrt{10}$ leaves only permutations of

$$
(1,0,0),\qquad(1/2,(1+\sqrt5)/4,(1-\sqrt5)/4).
$$

By the axis rotation formula the entries are $(1+2\cos(\delta+2j\pi/3))/3$ for $j=0,1,2$ in some order. Their product is $2(\cos(3\delta)-1)/27$. It is zero or $-1/8$. Consequently

```math
e^{3i\delta}\in\{1,z,\bar z\},\qquad z=(-11+3i\sqrt{15})/16 .
```

### Separation in measured quantities

On the missing sector $\det(D)^3$ must be $z^j$ for $|j|\le q$. All these possibilities have distance **greater than** $23/100$ from $\omega^q$. Expanding squared distances as rational combinations of $1,\sqrt5$ proves the comparison by squaring after checking signs. [The calculation](guard.py) performs these comparisons exactly. The smallest distance is about $0.23390546$.

For any phase $\lambda$ the eigenvalues of $\lambda^{-1}U^3$ and $\lambda^{-1}\bar\omega V^3$ on this sector have modulus one. The product of the second list times the conjugate product of the first is $\bar\omega^q\det(D)^3$. Telescope the scalar product against one. Its distance from one is at most the sum of the distances of the $2q$ factors from one, hence at most

```math
2q\|W-\lambda I\|_{\rm op}\qquad\text{and}\qquad
\sqrt{2q}\|W-\lambda I\|_{\rm F}.
```

For $m=2$ choose $\lambda$ minimizing the Frobenius norm. Its square is $`2(4-|\mathrm{tr}\,W|)\le10(1-s(W))`$. Thus either test excludes any missing sector. The inverse of an infinite-order generator lies in the closure of positive powers by compactness, so no extra inverse control is required for this closure claim.

### A prospective check

For independent binary returns using the indicated ensemble, an all-success record of $B$ trials has probability at most $(399471/400000)^B$ under the composite null of mean at most the threshold. A predeclared 2,264 trials gives a probability below 0.05. A miss does not refute continuous control. This design deliberately spends its entire error allowance on the statistical comparison. Device drift, leakage, miscalibrated inputs and violations of the exact premises would require separate controls. No device data were used.

## Relation to finite gate tests

The observation that finite gate sets may be dense is standard. General criteria include [Sawicki and Karnas](https://arxiv.org/abs/1609.05780) and the [design and commutant tests](https://arxiv.org/abs/2111.03862). The exceptional five-design is treated in [Bannai, Navarro, Rizo and Tiep](https://arxiv.org/abs/1810.02507). The quantitative calculation here uses the extra controlled-clock structure.

For a check on the order count, consider just an active qubit and the action on its sixth symmetric power. The usual $SU(2)$ action there is irreducible of dimension seven. A finite rotation group containing the tetrahedron has at least $h/4$ involutions, by the orbit of poles with stabilizer two. On this even symmetric power the action factors through rotations. The identity contributes 49 to the sum of squared character magnitudes and every involution contributes at least one by odd dimension. Since $h\le60$ this sum exceeds $h$, so the restricted action has a larger commutant. [Poles.lean](Poles.lean) checks the sum bound under the stated count and trace hypotheses. The program computes the dimensions on symmetric powers one through six for the three rotation groups. A six-copy test of an isolated qubit and the controlled four-level return test have different access assumptions.
