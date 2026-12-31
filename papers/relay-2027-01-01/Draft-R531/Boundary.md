# Exactly how much does the apparatus matter?

**R531 · The distinction between real and complex realizations**  
[Classification](Character.md) · [Three readers](Quantum.md) · [Complex counterexample](Complex.md) · [Worst disagreement](Optimal.md)

Assume the full minimal calibration contract of [Character.md](Character.md), independent anchor $0<\tau<1$, positive role probabilities, three separate finite quantum readers, arbitrary joint preparation and perfect population score. A real apparatus means one whose effects admit a single real basis, regardless of the complex states or reader measurements. The following extends the star proof and locates its first failure.

## Every real minimum works

In the tree coordinates from [Character.md](Character.md) write the joint purification as $\sum_v|v\rangle u_v$ and put $r_v=u_v/\sqrt{d_v}$, where $d_v$ counts incident edges. Use the port reflections and local ratios $P_{ji}$ of [Quantum.md](Quantum.md). The anchor product fixes every $u_v$. For edge $i$ with endpoints $v,w$, the two outcome vectors are proportional to $r_v\pm r_w$. Perfect answers by each role imply

$$
P_{ji} r_v=r_w,\qquad P_{ji}r_w=r_v.
$$

This follows by adding and subtracting the two sign equations, including when one outcome vector vanishes. All $r_v$ have common norm $1/\sqrt{2n}$ by connectivity, unitarity and normalization. More strongly, their normalized reduced states at each site coincide. For any given site, transfer along the whole path using a different site. Call each common local support $K_j$.

At its own edge each $P_{ji}$ preserves $K_j$ and squares to identity there, by applying the support argument to an endpoint. At any chosen root $o$, all copies of $P_{ji}$ have identical action on $r_o$. Indeed take two copies and move from an endpoint to the root using the third reader. That path commutes with both chosen copies. The same two-copy substitution for every pair of indices now gives commutation on the support by [Readers.exchange](Readers.lean). The anchor preserves the support and conjugates each ratio to its inverse, so commutes with it there. Restricting to the original measurements is legitimate by support invariance as in [Quantum.md](Quantum.md).

Measuring the commuting ratios gives the same word at every site. Start with the matching decomposition of $\sqrt{2n}r_o$. Move to each vertex by multiplying the signs on its path. The instrument state in any positive-weight sector is exactly the calibrated tree state, with vertex amplitudes $\sqrt{d_v/(2n)}$ times those path signs. No spatial tree geometry was assumed. The tree describes an algebraic arrangement of measured amplitudes obtained **after** exact calibration, minimum dimension and realness. It says nothing about the shape of physical space.

## Complex failures at every length from three onward

At one and two bits all minimal instruments are equivalent to the star under this contract. At three bits [Complex.md](Complex.md) constructs an exactly calibrated four-dimensional instrument and a passing preparation with no nonconstant common label.

Here is an extension to every $n>3$. In the six outcome coordinates let $H_3$ be the four-dimensional image of that construction. If $y\in H_3$ write $h(y)=y_{1,+}+y_{1,-}$. Form $H_n$ by appending pairs

$$
(h(y)-t_i,t_i),\qquad i=4,\ldots,n
$$

with each $t_i$ freely complex. This linear subspace has dimension $4+n-3=n+1$. Use the compressed coordinate projectors on it. For an honest first-three-bit label take the calibrated vector scaled to modulus one on its three occupied coordinates. Then $|h|=1$. Choose $t_i$ equal to zero or $h$ to realize either sign at each additional index and divide the vector by $\sqrt n$. This gives exact uniform calibration for every word.

For the passing quantum preparation copy the first *pair* of conditional vectors onto every extra pair, so the required sum holds. Multiply the whole expanded vector by $\sqrt{3/n}$. The resulting normalized vector lies in $H_n$ tensored with the reader factors. For each new setting reuse the first reader observable at each site. Every active index is uniform with fair signs and the inactive readers always say plus, just as for a uniform common word. Reader pair marginals still dominate a positive multiple of the original pair marginal, since tracing out the output coordinates adds positive terms. Therefore no two readers can extract even one nonconstant exactly shared classical variable. The verifier marginal has rank four and cannot be a single calibrated word state. The three-bit prediction optimum is not asserted for this repeated-index variant.

The [extension checks](extension.py) cover these claims at small lengths and sixteen bits. The real theorem is a sufficient condition. No claim is made that every genuinely complex apparatus fails.

## A selection principle with a price

[Optimal.md](Optimal.md) identifies an operational reason to favor the star even among complex designs. Maximize the minimum loss a single dissenting column forces against any instrument state in the compatible-table experiment. Exact calibration and minimum dimension permit many answers. This **additional** maximin criterion singles out the star up to unitary and phase conventions. With that choice justified, the incompatible-reader result follows. The optimization concerns a specified task. A derivation that nature optimizes this task would need another argument.
