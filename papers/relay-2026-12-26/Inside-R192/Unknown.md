# Which geometry do the observers actually share?

**Daniel John Murray · R192 · Main theorem with uncalibrated frame changes**

[Guide](README.md) · [Calibrated proof](Frames.md) · [Numerical replay](unknown.py) · [Transcript](unknown.txt)

The preceding argument supplied the familiar Lorentz matrix. We can remove it. Allow different scales along different directions, including directions that would be oblique in the geometry eventually recovered. No common speed, preserved quadratic form, equal gains on the two diagonal entries, reciprocal motion or law for adding velocities is specified.

**What we keep is substantial.** Assume a finite positive local wave record with a common law in the two instruments. Each comparison mixes the local count and one flux reading, keeps a complementary family of flux readings unchanged and carries the corresponding phase pairings along with it. At least one pair of flux matrices must fail to commute. This is a restriction on which frame comparisons the observers can perform. It can fail.

## 1 · Measured inputs

Let $V$ be a real vector space of spatial phase covectors of dimension $d\ge2$. Let $A:V\to\mathrm{Herm}(r)$ be real linear and injective. If some directions never affect any reading, first pass to the observable quotient where the following tests are well defined. Use the [positive record derivation](Components.md) for the density $u^\dagger u$, fluxes $u^\dagger A(w)u$ and a common Hermitian rest matrix $B$.

Choose a basis $w_i$ of tested directions, with $A_i=A(w_i)$. Assume at least one pair $[A_i,A_j]\ne0$. In the proof we first give the argument for a direction with a noncommuting partner. For each frame comparison supply a linear functional $\ell_i$ with $\ell_i(w_i)=1$. Its kernel lists the fluxes observed to stay fixed. One need not know any of the $\ell_i(w_j)$ for $j\ne i$ in advance. Do not assume the different functionals are mutually consistent.

For each $i$ require a coherent change of records with

$$
 S_i^\dagger S_i=a_i I+b_i A_i,\qquad
 S_i^\dagger A_i S_i=c_i I+d_i A_i,\qquad
 S_i^\dagger A(w) S_i=A(w)\ \ (w\in\ker\ell_i).
$$

Assume $a_i d_i-b_i c_i>0$ and $b_i\ne0$. The first inequality selects orientation, and the second requires that flux actually changes the count. Invertibility of $S_i$ follows as in [the calibrated argument](Frames.md). The real coefficients are unknown. Matching all coherent combinations in both frames can supply $S_i$ by the same kernel argument.

For the matter conclusion require also $S_i^\dagger B S_i=B$. This follows if phases transform by the dual rule preserving their pairing with the full current and a spanning list of modes solves the same equation in both descriptions. Indeed, if the vector of readings transforms by $M$, then the paired coefficients $(E,-p)$ transform by $M^{-\top}$ and $S_i^\dagger L(E',p') S_i=L(E,p)$. The geometry conclusion below needs only the flux comparisons.

## 2 · The inference

**Theorem.** There is a unique positive definite symmetric form $g$ on the resolved phase directions such that

$$
 A(v)A(w)+A(w)A(v)=2g(v,w)I,\qquad
 \ell_i(w)=\frac{g(w_i,w)}{g(w_i,w_i)}.
$$

All the supplied two-by-two transformations become Lorentz boosts in the units fixed by $g$. With the rest condition, $H(p)=B+A(p)$ satisfies $H(p)^2=B^2+g(p,p)I$. In particular, one time direction and the spatial quadratic form can be read off without assigning a mass spectrum in advance.

**Proof, first step.** Drop $i$ temporarily. The finite spectrum of $A_i$ is invariant under

$$
 f(x)=\frac{c+dx}{a+bx},
$$

by similarity of $S^{-1} A_i S$ and $A_i$. The denominator is positive on the spectral interval. The derivative has the sign of the determinant. The map therefore fixes each eigenvalue. All solve $b x^2+(a-d)x-c=0$. Noncommutation rules out a scalar. There are exactly two eigenvalues, which we write as $t_i\pm q_i$ with $q_i>0$. Set $\Gamma_i=(A_i-t_i I)/q_i$. These are Hermitian involutions. We have not assumed that the two values are opposites.

**Second step.** The matrix $S$ commutes with $A_i$ and on the two eigenspaces is a unitary times $\sqrt{r_\pm}$, where $r_\pm=a+b(t_i\pm q_i)>0$ are distinct. If $X$ is fixed under $S^\dagger X S$, its off-diagonal block norm equals $\sqrt{r_+r_-}$ times itself. Choose $X=A_j-\ell_i(w_j) A_i$ with $[A_i,A_j]\ne0$. It is fixed and has a nonzero off-diagonal block. Therefore $r_+r_-=1$. Neither factor equals one. The two diagonal blocks of **every** fixed $X$ now vanish, by taking their norms. Thus $\Gamma_i X+X\Gamma_i=0$.

**Why one pair covers every direction.** Start these two steps with the first member $i$ of the given pair. If $A(v)$ commutes with $A_i$, then $A(v)-\ell_i(v)A_i$ is block diagonal in the splitting just found. It is also fixed, hence block off-diagonal. It must vanish. Injectivity gives $v=\ell_i(v) w_i$. Every other basis member thus fails to commute with $A_i$, so the first two steps apply to all directions.

There is an alternative in the matter case. If $B$ is invertible and fixed in every comparison, a noncommuting pair follows without requiring it separately. At least one $A_i$ is nonscalar by injectivity and $d\ge2$. The first step applies to it. Determinants give $|\det S_i|=1$. Both gains occur and are distinct, so neither equals one. Every fixed transverse matrix is again block off-diagonal. A nonzero transverse matrix exists and therefore fails to commute with $A_i$.

**Third step.** Write $l_{ij}=\ell_i(w_j)$ and $`\{P,Q\}=PQ+QP`$. Applying the preceding step for any $j$ gives

```math
 q_j\{\Gamma_i,\Gamma_j\}=2 l_{ij} q_i I+2(l_{ij} t_i-t_j)\Gamma_i.
```

The left side commutes with $\Gamma_j$ because $\Gamma_j^2=I$. For a noncommuting pair this implies $t_j=l_{ij}t_i$. Reversing the indices gives $t_i=l_{ji}t_j$. On that pair the normalized anticommutator is now scalar,

```math
 \{\Gamma_i,\Gamma_j\}/2=\alpha I,\qquad
 \alpha=l_{ij}q_i/q_j=l_{ji}q_j/q_i .
```

The squares of $\Gamma_i\pm\Gamma_j$ are $2(1\pm\alpha)I$. Hence $|\alpha|\le1$. Equality would give identical or opposite involutions by Hermiticity, contradicting noncommutation. Thus $l_{ij}l_{ji}=\alpha^2<1$ and both shifts vanish. Each tested direction has such a partner. All $t_i=0$.

**Conclusion.** The anticommutator formula now yields $g(w_i,w_j)=q_i^2 l_{ij}$ for all basis pairs. This is symmetric and extends bilinearly. Equivalently

$$
 g(v,w)=\mathrm{tr}(A(v)A(w))/r .
$$

For $v\ne0$, the nonzero Hermitian matrix $A(v)$ has positive squared Hilbert–Schmidt norm $\mathrm{tr}(A(v)^2)$. Thus $g$ is positive definite and unique. The transverse space observed by each comparison is exactly its orthogonal complement for this same form.

The roots $\pm q_i$ require $d_i=a_i$ and $c_i=b_i q_i^2$. The product of the two gains requires $a_i^2-b_i^2q_i^2=1$ with $a_i>0$. On density and the normalized flux $A_i/q_i$ the matrix therefore has equal diagonal entries $a_i$ and equal off-diagonal entries $b_i q_i$. It preserves the difference of squares and fixes the measured transverse directions. The dual phase invariant is $E^2-g(p,p)$. A fixed $B$ anticommutes with every $\Gamma_i$ by the second step. This gives the claimed wave equation and the sector decomposition of [the calibrated proof](Frames.md).

Conversely take the displayed anticommutators with positive $g$, choose any basis, nonzero rapidities $\tau_i$ and set $S_i=\cosh(\tau_i/2)I+\sinh(\tau_i/2)A_i/q_i$. These realize the comparisons. Distinct independent directions in a positive Clifford form do not commute, since after projecting off the parallel part one has two anticommuting invertible matrices.

## 3 · Where this can fail

Take $A_1=\mathrm{diag}(1,0)$, $A_2=\mathrm{diag}(0,1)$ and $B=0$. Set $S_1=\mathrm{diag}(\sqrt2,1)$ and reverse the entries for $S_2$. Each comparison has $a=1$, $b=1$, $c=0$, $d=2$ and fixes the other flux. The two channels commute, both controls are orientation preserving, and the result is not a Lorentz geometry. Even the dual mode equations hold, since the paired operator transforms by congruence and $B=0$. This example also has a linear dependence between the count and the two currents. One may append a third, stationary component with zero currents and unit frame factors to remove that dependence.

The separation between the two worlds is a measurable matrix property. A finite coherent probe can reconstruct off-diagonal current elements by varying relative phases. Testing only the single-beam velocities would miss the difference. Exact equality in the theorem is idealized. [The error bounds](FrameErrors.md) apply to independently calibrated boosts. They do not establish a uniform tolerance for nearly commuting, nearly unidentified uncalibrated comparisons.

## 4 · What has and has not been reduced

Only the split into count and spatial currents, linear phase pairing, the form of directional mixing, an unchanged complementary family and the noncommuting finite coherent record were used for the geometry calculation. This is already considerable structure. A dimension, a notion of local coincidence, and sufficient common modes to compare instruments are supplied. Nothing in the exchange law yet compels those particular comparisons. A physical tensor current, an observer-dependent measurement protocol, an open system or a truncated list of modes can fall outside the class. No statement selects the number of matter sectors, their masses, their interactions or the dynamics of gravity.

The spatial form $g$ is exactly what a rest observer can use to compute lengths in momentum space. The mistake would be to extend that positive form to all spacetime phase comparisons by treating the clock component as another positive spatial direction. This distinction follows here from the inferred changes of frame. It is not an objection to spatial Euclidean measurements.

This chapter is an analytical proof with finite matrix checks. The [unknown-frame Lean file](UnknownFrame.lean) verifies the spectral restriction, shift elimination from mixed identities and boost normalization from reciprocal gains. The [normalized proof](Frame.lean) gives a related argument. Deriving reciprocal gains and assembling the full geometry remain analytical. No claim of priority or physical confirmation is intended.

## 5 · A direct way to exclude the commuting case

Keep the comparisons and rest-matrix condition, temporarily dropping noncommutation. If every pair of flux matrices commutes, then **the entire pencil splits into a fixed list of straight energy graphs**.

For a scalar $A_i$ commutation with $B$ is automatic. Otherwise the first step of section 2 gives two distinct gains. Choose any nonzero $X=A(w)$ with $w\in\ker\ell_i$. It is fixed and is block diagonal because all fluxes commute. A nonzero diagonal block forces its gain to equal one. The other gain is different, so their product is not one. Consequently the off-diagonal blocks of every fixed matrix vanish, including those of $B$. Thus $B$ commutes with $A_i$ for every $i$.

Simultaneous diagonalization now gives at most $r$ energy graphs $E_j(p)=b_j+v_j(p)$ in a rank-$`r`$ record. Two operational exclusions follow.

* **Frequency alone with a rank bound.** On one affine momentum line, observe $2r+1$ distinct momenta with no three of the selected frequency points collinear. Some graph would have to contain three, which is impossible. One may use a strictly convex positive band, without postulating its equation or following a polarization through crossings. For $r=4$ this takes nine points. With uncertain frequencies one must exclude collinearity for every triple over its allowed errors. For ordered positions $`x<y<z`$ and a common vertical error bound $\epsilon$, a sufficient condition is that the middle reading differs from interpolation of the other two by more than $2\epsilon$. Momentum error requires additional allowance. Without a rank bound one can always introduce more straight lines.
* **A resolved rest band.** If all currents compress to zero on a complete rest eigenspace of $B$ at energy $m$, simultaneous diagonalization forces each $A_i$ to annihilate it. Every mode at any other momentum with energy different from $m$ is then orthogonal to that rest eigenspace. One observed coherent overlap with such a mode rules out commutation. Testing just one vector in a degenerate rest eigenspace does not suffice.

These tests can replace an explicit matrix commutator measurement. They retain the other premises about the record and the existence of the directional frame changes. The [replay](unknown.py) checks the interpolation margins and a finite family of commuting channels.
