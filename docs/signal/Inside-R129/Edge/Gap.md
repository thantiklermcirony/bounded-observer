[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R129/Edge/Gap.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# When the observer cannot know the highest energy

[Top-line theorem](README.md) · [Lean](../../../../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean) · [Calculation](../../../../papers/signal-2026-12-25/Inside-R129/Edge/check.py) · [Replay](../../../../papers/signal-2026-12-25/Inside-R129/Edge/check.txt)

The previous proof assumed a known upper bound on **all** coupled energies. A finite clock might see only a narrow band in the interior. One extra reading removes the global upper bound when the observer has a verified local gap.

## Sharp count in a gap

Keep a known coupled level $u$ and a probe of unknown positive common gain. Let $a>u$ be the highest of the sampled shifted positions on the branch starting at $u$. Assume every unperturbed coupled energy is at most $u$ or strictly above $a$, with a genuine gap through $a$. In a general spectral model require positive separation of $a$ from the spectrum, or impose it on the coupled subspace. The observer does not need to know how many coupled energies lie on either side. Seeing no peaks in an insensitive detector does not by itself verify this gap.

**For a candidate with $n$ coupled energies including $u$, $2n+1$ positive settings on that branch identify its entire coupled spectral measure against all such rivals.** As before the starting measurement is separate.

Put $z(E)=1/(a-E)$ and push the scaled mass $dm$ to the $z$ coordinate with multiplier $z(E)^2$. This gives a positive measure with known upper bound $z(u)$. All original energies above $a$ now lie on the negative side. For $`u<x<a`$, the transformed position $z(x)$ lies **above** $z(u)$. The new measurement is directly observable since
$$
 \int \frac{z(E)^2}{z(x)-z(E)}dm(E)
 =\int\left(\frac1{x-E}-\frac1{a-E}\right)dm(E)=F(x)-F(a).
$$
Thus the other $2n$ points are precisely the transform samples required by the top-line proof. Recover the transformed measure, invert the coordinate change and undo the positive reweighting. No atom at $z=0$ comes from a finite original energy. The finite-measure transformation and uniqueness implication are formalized in **Edge.gap_identify**.

## Why six can fail when seven succeed

With only $2n$ positive readings, make $2n+1$ interlaced nodes in decreasing order. Place one new node above the largest original energy and above the sample interval, one below the lowest and one between every consecutive pair. In the interval from $u$ to the next higher original energy, place the new node above $a$ and below that energy. The old nodes have odd indices starting the count at zero. Every product $\prod_j(x_j-z_i)$ is positive because there are an even number of samples and no node inside the sampled gap. The same alternating Lagrange coefficients as in the [top-line proof](README.md) are positive at the new nodes and negative at the original ones. **Add** a sufficiently small positive multiple to the scaled masses. All masses become positive, the coupled level $u$ stays present and the same measured positions still solve the secular equations. Inside the gap the transform decreases strictly from positive infinity. These solutions belong to the branch from $u$.

For the three-site example set $u=0$. The earlier six readings are also produced by a seven-site chain with an extra energy at 2, well above the measured interval. Take a seventh relative strength $1085/4496$. The original line reaches $7/8$. The rival reaches between 0.8749998702 and 0.8749998703. The replay also checks the separating positive rational certificate directly. With an odd number of denominators the sign above the gap reverses together with the sign of the numerator.

Exact equality matters. The new coordinate stretches errors near the anchor $a$. The one-sided noise bound from the preceding paper does not automatically transfer through this change of variable. A general source may not supply a rank-one actuator, a reliably tracked level or an independently known spectral gap. These remain physical requirements.
