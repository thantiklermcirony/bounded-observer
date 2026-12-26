# From four contacts to the geometry of every scalar experiment

**Daniel John Murray · Bounded Observer · R211 · 26 December 2026 · Research draft**

[Guide](README.md) · [Energy cost](Impulse.md) · [Growth theorem](Growth.md) · [Operator proof](Wedges.md)

This is the main route through the calculation. It combines the translation question of R203 with a restriction on what the measuring fields cost at short distances. There is no assumption of a Lorentz metric in the input. There is substantial structure in the words *quantum field*, *stable* and *local*.

## 1 · Start with translations

Take a four-dimensional real translation space $V$ and strongly continuous unitary translations $U(x)=\exp(iH_x)$ preserving a vacuum $\Omega$. No nonzero infinitesimal translation is invisible on the entire representation. Thus the cone $`P=\{x:H_x\ge0\}`$ is closed, convex and pointed. Assume the Hermitian fields, domains and translation law of [Wedges](Wedges.md) before imposing the two-point symmetry there. Diagonal connected measures are positive tempered, with the vacuum atom removed. Use the stated polynomial or bounded functional calculus route.

Take four linearly independent vectors $u_i\in P$ and real linear functionals $\ell_i$ with

$$
\ell_i(u_i)=0,\qquad a_{ij}=\ell_i(u_j)>0\quad(i\ne j).
$$

For each unordered pair the wedge $\ell_i<0<\ell_j$ and its opposite have commuting field algebras and cyclic vacuum. In the bounded functional calculus route require the commutant core property for each chosen wedge. The condition means that the directional limits on causal influence are reached by directions of nonnegative translation energy. It is a compatibility condition on the dynamics. A material clock moving exactly on a null ray is unnecessary. Limits of stable motions suffice since $P$ is closed. No requirement forces the physical existence of those limits in an arbitrary world.

Finally, for each nontrivial generating field require $`\mu\{p:p(e)\le R\}=o(R^4)`$ for $e=\sum u_i$, or use the [sufficient bound on impulse costs](Impulse.md). A whole family of such generators can produce observables with much worse short-distance growth. It suffices that the controlled fields generate the observations of interest.

**Conclusion.** The positivity cone is the future of a unique Lorentz form up to a positive factor. The connected Lorentz group preserves all ordered correlations in the specified sector and sense. In the bounded version it acts by unitaries, carries translations covariantly and gives commutation across every spacelike wedge separation. For the generating fields the balance tests of [Triangle](Triangle.md) are necessary consequences, including for spectra with continua.

## 2 · The contact matrix

Fix $i,j$. Positive shifts along $u_i$ and $-u_j$ carry the wedge into itself. Translations in $\ker\ell_i\cap\ker\ell_j$ preserve it in both directions. The commuting cyclic opposite makes the wedge vacuum separating. Apply the [Borchers commutation relations](https://arxiv.org/pdf/2010.07128#page=34) to the first ray and to the second ray on the commutant. The modular group is inverted on the commutant. Edge translations commute with it since they preserve the algebra and vacuum. Thus conjugation by $\Delta^{-it/(2\pi)}$ transforms the translations by

$$
B_{ij}(t)x=x+(e^t-1)u_i\ell_j(x)/a_{ji}+(e^{-t}-1)u_j\ell_i(x)/a_{ij}.
$$

In particular $P$ is invariant in both directions. This statement acts on translations. We have yet to prove that ordinary field tests transform geometrically.

Divide by $e^t$ as $t\to+\infty$ for $x\in P$. Pointedness and closedness give $\ell_j(x)\ge0$. The other limit gives $\ell_i(x)\ge0$. For $k$ distinct from both, $\ell_k(B_{ij}(t)u_k)$ is nonnegative with a minimum zero at $t=0$. Its derivative gives

$$
a_{ki}a_{jk}a_{ij}=a_{kj}a_{ik}a_{ji}.
$$

The contacts have zero diagonal. The strictly positive off-diagonal triangle identities suffice to symmetrize by $h_o=1$, $h_i=a_{oi}/a_{io}$ for $i\ne o$. Define $G(u_i,-)=h_i\ell_i$ and extend. This is symmetric on the basis, unique up to scale. The same algebraic pattern recurs for the quite different interior spectral readings of [Triangle](Triangle.md).

## 3 · Why the form cannot have a second time direction

A short proof for four contacts avoids assuming any regularity of the boundary. The infinitesimal generators of the $B_{ij}$ are proportional to

$$
A_{u,v}x=uG(v,x)-vG(u,x)
$$

at $u=u_i,v=u_j$. Every $A_{u,v}$ is in their linear span by bilinearity. Its exponential for any real parameter preserves $P$ by the finite-matrix product formula and closure. This argument even works before nondegeneracy is known.

The three-by-three leading Gram matrix has positive determinant (twice the product of its three positive off-diagonal entries), zero trace and a positive direction. Its signature is $(1,2)$. If $k$ is a nonzero vector in the radical of the full matrix, $A_{k,e}x=kG(e,x)$ is square-zero. Its exponential sends $e$ to $e+t k G(e,e)$ for all real $t$. Here $e$ is interior to $P$ as the sum of four basis rays and $G(e,e)>0$. Scaling and closing would put both signs of $k$ in $P$, impossible.

If there were a second positive direction, take $v$ orthogonal to $e$ with $G(v,v)=G(e,e)$. The exponential of $A_{e,v}$ through angle $\pi$ in that plane takes $e$ to $-e$, again impossible. Thus the signature is $(1,3)$. All the $u_i$ are future null, fixing the time orientation. Exponentials of the $A_{u,v}$ generate the connected Lorentz group. The orbit and positive multiples of $e$ fill the future interior. Closedness includes its boundary. Any vector outside the closed future has a Lorentz transform negative on $\ell_1$, contrary to §2. This proves the exact cone and the spectral support in its dual.

## 4 · Why this applies beyond propagation

Each of the six wedges is now an ordinary Lorentz wedge. The [complex rapidity calculation](Finite.md) uses the vanishing vacuum commutator in each wedge and positive spectrum. The [growth argument](Growth.md) uses all six generators together and the short-distance bound. It rules out every nonconstant rapidity weight for each diagonal measure. The [operator argument](Wedges.md) then identifies the action of each corresponding modular group on the actual field vectors and lifts it to words. The six boost generators span by the basis argument in [Skew](Skew.md). This proves the conclusion.

## 5 · What remains an input

R203 recovered the stability cone from three contacts with a more delicate two-wedge argument. Here four contacts also let us address how experiments transform. The [hidden-speed construction](Skew.md) demonstrates the vulnerability of claims from too few directions **with scalar two-point symmetry supplied instead of the growth bound**. Its high-energy density need not satisfy the strict growth premise here. It is important to keep those sets of hypotheses separate.

The reasoning does not derive the number of translations, a quantum vacuum, the saturation of four fronts, or the availability of sufficiently economical generating fields. Those are the places where a more basic theory must enter. The conclusion gives a common symmetry to the dynamics. It leaves many inequivalent mass spectra and interaction laws possible.

## 6 · Two pairs can suffice, three directions can still fail at bounded cost

Retain all four independent contacts but impose the standard commuting wedges only for the two disjoint pairs $(1,2)$ and $(3,4)$. Compute $`X=B'_{12}(0)`$ and $`Y=B'_{34}(0)`$ directly from the contact data. Require that their real matrix Lie algebra have dimension six. This is an extra algebraic rank check on the measured configuration, not an assumed geometric action on observables.

Both pairs together still give nonnegativity of all four forms in §2. Every three-element subset contains a complete pair, so the derivative proof still gives all four triangles. Thus $G$ is defined as before. Even if degenerate, the span of all $A_{u,v}$ is closed under brackets by direct expansion and has dimension at most six. It contains $X,Y$. Therefore the rank check implies equality with their generated algebra. The group of invertible maps preserving $P$ in both directions is closed in the invertible group. Its infinitesimal algebra contains the generated brackets, also seen by repeating small group commutators and taking the matrix exponential limit. Thus all $A_{u,v}$ still exponentiate to cone symmetries. Section 3 applies. [Growth §7](Growth.md) now gives the two-point conclusion from those two pairs, and [Wedges](Wedges.md) gives the full word conclusion. The example in [Skew](Skew.md) realizes the rank test.

For the opposite limit, take **three** independent contacts lying in a common $(1,2)$ plane and two independent free scalar fields, one ordinary and one with dispersion $E^2=m^2+k_1^2+k_2^2+c^2 k_3^2$ for $c>1$. Choose the plane to omit axis three. The second field is obtained by spatial rescaling. It obeys every one of the three directional limits because its enlarged propagation cone is still inside their supporting half-spaces. Both fields have nonnegative energies on all three rays. The common positivity cone is the ordinary one, fixed by the first field. Each field has $M(R)=O(R^2)$ by the ordinary shell integral and the constant Jacobian of rescaling, hence bounded weak cost for the normalized pulses. Both have the polynomial domain and cyclic wedge vacuum by the usual free-field construction, or by one-sided translation continuation and products of Weyl operators. Yet the second shell fails scalar invariance for a boost mixing time and axis three. No other common form works, since the first shell fixes the cone. This example works in adapted coordinates for any three distinct ordinary future null directions. Thus even economical fields need a fourth independent contact for a general implication of this kind.
