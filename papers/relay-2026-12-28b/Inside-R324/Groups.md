# A boundary label can be present and inaccessible

**Daniel John Murray · The Bounded Observer · R324 · Finite example for review**

[Overview](README.md) · [State count](Factor.md) · [Calculation](groups.py) · [Output](groups.txt)

Does a non-Abelian label increase what two regions share? Holding the distribution of labels fixed, the representation index contributes a nonnegative term in the following construction. Changing the gauge group changes the possible labels and their probabilities. The total entropy can then agree or decrease.

## 1. An explicit two-cut example

Take a ring with a finite group $G$ and normalized amplitudes on its total group element. Use a class function $\psi$, so the amplitude is invariant under conjugation. A conventional split into two intervals is

$$
 \Psi(x,y)=|G|^{-1/2}\psi(xy).
$$

Each group element occurs $|G|$ times, so this is an isometry. Acting at the cut by $(x,y)\mapsto(xh,h^{-1}y)$ preserves $xy$. At the other cut the total group element is conjugated. Both actions preserve the state.

Expand $`\psi(g)=\sum_R\sqrt{p_R}\,\chi_R(g)/\sqrt{|G|}`$ in irreducible characters, choosing zero phases for this example. With $d_R$ the representation dimension, the matrix-element orthogonality relations and the trace of $R(x)R(y)$ give $d_R^2$ equal squared Schmidt coefficients $p_R/d_R^2$ in sector $R$. Thus the reduced entropy in natural units is

$$
 S=-\sum_R p_R\log p_R+2\sum_R p_R\log d_R .
$$

One $\log d_R$ comes from each cut. This is an instance of the established [gauge entropy decomposition](https://arxiv.org/abs/1109.0036). The finite computation constructs the group multiplication array and diagonalizes the reduced state directly.

## 2. Two groups of order six

The cyclic group of order six has six one-dimensional sectors. The permutation group on three symbols has dimensions 1, 1 and 2. Its characters here are the constant, permutation sign and fixed-point count minus one.

| Choice of sectors | Label entropy | Index term, two cuts | Total |
|---|---:|---:|---:|
| Cyclic, uniform | 1.791759 | 0 | 1.791759 |
| Permutations, probabilities proportional to squared dimensions | 0.867563 | 0.924196 | 1.791759 |
| Permutations, uniform over sectors | 1.098612 | 0.462098 | 1.560710 |
| Permutations, certain two-dimensional sector | 0 | 1.386294 | 1.386294 |

At probabilities $p_R=d_R^2/6$ both groups have six equal eigenvalues. With uniform sectors the non-Abelian case has smaller total entropy despite its positive index contribution. In a certain two-dimensional sector there is still entropy without any uncertainty in the label. No comparison of physical coupling strengths or actual gauge vacua follows from this example.

## 3. Would the index pass a swap test?

Let $S$ exchange two copies of one exposed representation index. It commutes with $U\otimes U$, but $S(U\otimes V)=(V\otimes U)S$. The [calculation](groups.py) tests the two-dimensional representation for every pair of elements. Some independent rotations fail to commute with the swap.

This distinction matters if independent endpoints on the two copies have separate gauge constraints. The bare exchange then need not be a physical observable. A common reference, a gauge-invariant completion or other access must be justified. An uncharged label unrelated to the rotations may behave differently. The number of mathematical boundary states and the number of experimentally accessible records need separate arguments.
