# Two paths close an ambiguity that every single-direction spectrum misses

**Daniel John Murray · Bounded Observer · R339 · Ordered response**

[Guide](README.md) · [Numerical evolution](order.py) · [Output](order.txt) · [Assumptions](Scope.md)

Take three linearly independent centered Hermitian responses. Suppose each linear combination squares to a scalar. We have a metric. Do we necessarily have a common two-level subsystem able to carry a protected message? **No. But a forward path, its reverse, and one exchange test decide this remaining question without choosing orthogonal axes.**

## 1. The invisible alternative

Write $K_i=H_i-\mathrm{Tr}(H_i)I/D$ for three independently accessible generators. Assume the affine or homogeneous premise in [Scope](Scope.md), or test the square law for each generator and each pair sum. Normalize $K_i=s_i\gamma_i$ with $s_i>0$ and $\gamma_i^2=I$. Then

$$
\gamma_i\gamma_j+\gamma_j\gamma_i=2G_{ij}I
$$

for a real positive definite Gram matrix $G$ with unit diagonal. Orthogonalize for the proof only. Two orthogonal involutions exchange each other's equally sized sign spaces. Choose a basis in one sign space and carry it to the other. After rotating the two labels, these involutions are $X\otimes I,Y\otimes I$. Anticommutation forces the third to have the form $Z\otimes J$, where $J$ is a Hermitian involution on the multiplicity space. The product of the three orthogonal involutions divided by $i$ is the central involution $\mathcal J=I\otimes J$.

Every mixture of the two sign sectors of $J$ gives the same full spectrum for every direction. A common two-level action times an untouched $D/2$-level message exists exactly when $\mathcal J$ is scalar. Necessity follows since the product for three orthogonal axes in a single two-level algebra is $\pm i I$. Sufficiency follows from the displayed basis. This tests availability of the protected factor, not a mechanism to write a message into it.

## 2. How to center noncommuting controls without knowing their traces

Prepare two independent full alternating states, A and B, of the same $D$-level carriers as in [Clicks](Clicks.md). In a path coupling use

$$
L_i=H_{i,A1}-D^{-1}\sum_{j=1}^D H_{i,Bj}.
$$

For **every** $i$ the total on B acts on its alternating state by $`\mathrm{Tr}\, H_i`$, even if the $H_i$ do not commute. Thus B stays in that line and $L_i$ acts on A's first slot as $K_i$ throughout an arbitrary ordered product. This is one use of B as a common physical reference. Using the sum on A itself after the first operation need not work because A may have left its alternating line. If the available controls are already traceless, B can be omitted.

## 3. One static generator with two routes

Give the path a two-state route label and four positions $0,1,2,3$. Start at position zero in the equal plus superposition of routes. On the first route put $L_1,L_2,L_3$ on the three successive hops. On the second use $L_3,L_2,L_1$. Add the adjoint reverse of every hop. In formulas a hop at position $j$ contributes

$$
(|j\rangle\langle j-1|+|j-1\rangle\langle j|)\otimes L_i .
$$

All links are present at once. This uses reversible static interactions and a superposition of paths. The device assumes these matrix-valued hoppings and isolation from other terms. The total Hamiltonian conserves its own energy. Conservation of each separate, noncommuting bare generator is not assumed.

On either route conjugate by the block basis change whose block at each position is the ordered product of the normalized $\gamma$ matrices along the path up to that position. The result is a scalar path with positive weights $s_i$ times identity. This works because each $\gamma_i$ is unitary. The scalar end-to-end amplitude $h(t)$ is identical for the two routes. Reversing the order of weights reflects the chain and its real symmetric propagator is symmetric under transpose. Moreover $h(t)=i s_1s_2s_3 t^3/6+O(t^5)$, so it is nonzero for sufficiently small positive times.

Inspect jointly for the last position and the **minus** route superposition. Its operator on the first slot of A is

$$
\frac{h(t)}2(\gamma_3\gamma_2\gamma_1-\gamma_1\gamma_2\gamma_3)
=\pm i h(t)\sqrt{\det G}\ \mathcal J .
$$

Indeed the half-difference is alternating and trilinear in the three directions. Exchanging adjacent factors reverses it by the scalar anticommutator. Its value on an orthonormal triple is the signed volume element, and the change of basis contributes the determinant. Taking the modulus squared gives the success probability $|h(t)|^2\det G$. Neither pulse timing nor prior normalization of the individual hops is needed to cancel the non-volume terms. Near-dependent controls reduce the success rate. A null arrival alone proves nothing.

## 4. Read the result with a single swap

Conditional on this outcome A is the original alternating state acted on by $\mathcal J$ in its first slot, up to phase. The probability to pass a full alternating projection is $\chi^2$, where $`\chi=\mathrm{Tr}\,\mathcal J/D`$. A simpler choice is to ask whether the first two slots are now symmetric. Since the original state changes sign under the swap, this conditional probability is

$$
p_{\rm sym}=\tfrac12(1-\langle A|\mathcal J_1\mathcal J_2|A\rangle)
=\frac{D}{2(D-1)}(1-\chi^2).
$$

Use the eigenbasis of $\mathcal J$ and average its two labels without replacement. Thus conditional symmetry is impossible precisely for a single orientation. The absolute imbalance $|\chi|$ is recovered from the counts. Exchanging the overall orientation leaves them unchanged. In dimension four the half-and-half mixture gives $2/3$, while either pure sector gives zero.

For orthonormal unit-strength responses a chain with all weights one at time three reaches the last site with large probability. [The simulation](order.txt) also tests a skew triple, arbitrary scalar offsets and a simultaneous unknown basis rotation. The common orientation observation distinguishes alternatives that pass the same return test in every direction. This does not select the chirality of particles in nature or prove a spatial dimension.
