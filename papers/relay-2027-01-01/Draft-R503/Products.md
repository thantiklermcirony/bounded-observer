# One product of two skews and the normalization of a loop

[R503 guide](README.md) · [Central theorem](Shared.md)

**Second proof in real matrices.** The proposed dichotomy holds with the operator norm and all density states. A direct proof uses no classification of the real factors. The implication for the founding law has two distinct forms. A normalized loop functional can be constructed from the data. An arbitrary pre-existing absolute weight cannot be inferred without linking it to a measurement.

## 1. A sharp zero-or-one alternative

Let $A,B$ be real transpose-closed subalgebras of $`\mathrm{End}_{\mathbb R}(H)`$ with the same identity, finite real $H$, and commuting elementwise. Assume the symmetric parts of both centers consist of scalars. Fix skew $U\in A,V\in B$ with $`\|U\|_{\rm op}=\|V\|_{\rm op}=1`$. Give an estimator the entire vector of expectations of $ST$ for symmetric $S\in A$, $T\in B$ in an otherwise unknown real density state. Positive $S,T$ give the same linear information. Let the risk be worst-case absolute error in estimating the mean of $UV$.

**The optimum risk equals zero if $A$ and $B$ share a skew $J$ with $J^2=-I$. In every other case it equals one.** In particular any strict improvement for even one such pair suffices. The shared $J$ is central in both algebras by commutation, and is unique up to sign. In that case every symmetric element of the generated algebra is in the real span of the $ST$.

**Proof.** The common algebra is the image of multiplication $`\mu:A\otimes_{\mathbb R}B\to\mathrm{End}_{\mathbb R}(H)`$, a unital star homomorphism. Regard the source faithfully on $H\otimes_{\mathbb R}H$ using the original matrix representations. Its center is $Z(A)\otimes Z(B)$, seen by expanding on a real basis in one factor, commuting with the other factor, and repeating. A nonzero central skew in either algebra squares to a negative scalar because its square is central symmetric. Normalize to $J^2=-I$. Another central skew multiplied by $J$ is central symmetric, so all central skews there are proportional.

A proper nonzero kernel would have a nontrivial symmetric central projection as its identity. Indeed its Hilbert–Schmidt orthogonal complement in the tensor algebra is a two-sided star ideal by cyclicity and transpose closure. The two ideals multiply to zero. Splitting the identity between them gives the claimed projections. Thus a nonzero kernel requires both local centers to contain imaginary units $J_A,J_B$. The symmetric tensor center then has basis $I,J_A\otimes J_B$. Its only proper nonzero projections are $(I\pm J_A\otimes J_B)/2$. Killing one forces $J_A=\pm J_B$ on the physical space. Conversely a shared $J$ kills one projection. In this case any symmetric element is a sum of symmetric-symmetric and skew-skew products by expansion and transposition. For skew $X,Y$ the formula $XY=-(JX)(JY)$ replaces the latter by symmetric products.

If there is no shared $J$, multiplication is injective. Let $P,Q$ be the spectral projections for eigenvalue $1$ of $-U^2,-V^2$ respectively. They belong to the corresponding real algebras by polynomial interpolation and are nonzero by the operator norm. In the abstract tensor product use normalized tensor trace $\tau$ and the positive densities
$$
R_\pm=\frac{(P\otimes Q)(I\pm U\otimes V)}{\tau(P\otimes Q)}.
$$
They are positive because $U\otimes V$ is symmetric, commutes with the projection and squares to one on its range. Their trace is one. Their expectations of $U\otimes V$ are $+1,-1$. They agree on all $S\otimes T$ because $PU,QV$ are skew and a skew times a symmetric matrix has zero real trace.

These are states on the actual image by injectivity, even if the physical representation has unequal multiplicities. To realize them on the original $H$, take the real Hilbert–Schmidt representing element in the symmetric image for each functional. It is positive, since its negative spectral projection would otherwise contradict positivity. It has trace one. Hence actual real density states give identical data and opposite answers. No estimator can beat one on both. The constant zero estimator reaches one. This proves the dichotomy without assuming that the physical trace factors across the two local algebras.

## 2. What is material to the claim

- The estimator receives the data alone. Restricting preparations to one orientation sector can invalidate the lower bound. If every faithful state is allowed, the same supremum follows by mixing both witnesses with the same small full-rank density. Merely asking for pointwise strict error on full-rank inputs is weaker than strict worst-case error.
- The scale is individual operator norm. For unnormalised Frobenius norm the claim would fail by rescaling the observed quantity.
- Commutation alone does not ensure that $UV$ is experimentally measurable. That operational premise matters if this is to be a laboratory test. The result assumes exact local expectations, with no promises about conditioning under errors in that data.
- Dropping the scalar symmetric center condition permits agreement on just one complex sector. Put a locked pair on one direct summand and an ordinary pair of independent real matrix factors on another, extending the skews by zero on the second. Risk zero on the first pair says nothing about the second.
- The generated algebra can be smaller than all real endomorphisms of the physical carrier. The conclusion only covers its symmetric elements. There is no exclusion of real hardware realizing the complex sector.

## 3. A route to One Law without assigning volume weights

Once a common $J$ is recovered, write $i=J$ up to simultaneous conjugation. The symmetric center of the generated algebra is scalar because the tensor center above has lost one of its two projections. Formally the orthogonal-complement ideal is isomorphic to the image, so each central element of the image lifts to a central element in the tensor algebra. The generated algebra is therefore a finite complex matrix factor $M_d(\mathbb C)$ in a representation possibly containing spectator multiplicity. This also follows directly by splitting the identity into orthogonal minimal projections. Each minimal corner is scalar over $\mathbb C$ by spectral resolution. A nonzero off-diagonal corner between two minimal projections supplies a partial isometry by normalizing any nonzero element. Connectivity is forced by the scalar center. Composing these isometries supplies matrix units.

**No second physical copy is needed to define a representative.** Restrict any preparation to the visible algebra. Its real expectations on symmetric elements are known from local products. The complex extension is obtained through Hermitian real and imaginary parts using $J$. For visible $X$, average this expectation over conjugation by all permutations and all independent sign changes in any matrix-unit basis. Signs remove off-diagonals and permutations equalize diagonals, giving

```math
m(X)=\mathrm{Tr}_d(X)/d.
```

Each conjugate's two Hermitian parts are themselves in the measured span. This can therefore be classical recombination of known data if the algebra and its multiplication table are supplied. For any nonzero minimal visible projection $p$ define
$$
W(X)=m(X)/m(p).
$$
The denominator is measured in the same normalization. It equals $1/d$ and is independent of the chosen minimal projection. Thus $W$ is precisely the unnormalised trace in a single irreducible visible representation. Any proposed star monoid of paths represented multiplicatively by such matrices inherits the project’s One Law by its finite-record direction. Explicitly, for a $k$-traveller journey form the tensor product of its path matrices composed with the matching permutation of factors. The Hilbert–Schmidt overlap of two such operators is the product of the unnormalised traces on the cycles of their relative permutation, up to the chosen loop-writing convention. The entire quadratic form is the squared norm of their weighted sum.

**An independent two-copy calibration.** If an identical visible partner with the same orientation is present, use the symmetric swap $F$. Its sign is fixed by acting as $+1$ on identical pure products. In matrix units $F=\sum_{ij}E_{ij}\otimes E_{ji}$. For any normalized state $\Omega$ on the pair, correlated or otherwise, the sign-and-permutation average on the first copy gives

```math
\left\langle \mathrm{avg}_U (U^*\otimes I)F(U\otimes I)\right\rangle_\Omega=1/d .
```

Indeed the surviving diagonal blocks each average to $I/d$. This gives the same denominator without picking a minimal event as the reference. It requires an actual or reconstructed twin comparison. The original factors need not be isomorphic, and the theorem does not supply physical twin controls.

**Testing whether an unaveraged source already supplies the correct weight.** For independent identical visible states $\rho$ on the two copies, measure the ordinary swap mean $s$ and, for each local generating sign $X$, the mean $s_X$ of $(X\otimes X)F$. Then

```math
s=\mathrm{Tr}\,\rho^2,\qquad
s_X=\mathrm{Tr}(\rho X\rho X),\qquad
s-s_X=\tfrac12\|[\rho,X]\|_{\rm HS}^2 .
```

These are measurements of symmetric signs. The last equality uses $X^2=I$. Thus $s_X=s$ on a generating family exactly when $\rho$ is scalar on the visible factor. No full-rank assumption is needed. In this case $s=1/d$ and $W_\rho(Y)=\mathrm{Tr}(\rho Y)/s$ obeys One Law. Conversely, if that functional obeys One Law on the full matrix monoid, the project's cyclicity result forces $\rho$ scalar. If the path image linearly spans the algebra, the same conclusion follows by bilinearity. A smaller monoid can hide a defect. Independence of twin preparations is needed for these unaveraged identities.

**Identifiability limit.** No normalized local record alone fixes an arbitrary external absolute loop weight. All $`W_c=c\mathrm{Tr}_d`$ for $c>0$ give identical normalized answers. For nonintegral $c$, the alternating permutation comparison on a minimal projection with $k=\lfloor c\rfloor+2$ has sign given by $c(c-1)\cdots(c-k+1)<0$. For positive integral $c$ a repeated representation satisfies the law. The ratio construction therefore supplies a canonical testable representative. Proving that a pre-existing physical loop meter reports this ratio, or determining hidden multiplicities, is a separate question.

## 4. Related work

The real obstruction is closely related to [Hardy and Wootters on bilocal tomography](https://arxiv.org/abs/1005.4870) and [Wootters on real entanglement](https://arxiv.org/abs/1007.1479). Compare [Barnum and Wilce](https://arxiv.org/abs/1202.4513), [Niestegge](https://arxiv.org/abs/2001.11421) and [Barnum, Graydon and Wilce, Table 2](https://arxiv.org/pdf/1606.09331#page=21) on complex structure from composition and local tomography under Jordan-algebra assumptions. [Douglas, theorem 3.2 and remark 3.4](https://finite.works/papers/complexness/complexness-v1.0.4.pdf#page=4) discusses agreement of two commuting complex structures on a chosen sector, and the invisibility of a joint skew pair to local real measurements. [Ekert et al.](https://arxiv.org/abs/quant-ph/0203016) give the controlled-swap overlap method. This note uses one arbitrary normalized skew pair and the whole state space of two commuting real associative algebras. No priority claim has been established.
