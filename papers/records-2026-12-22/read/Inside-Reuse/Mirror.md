[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Reuse/Mirror.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A sign that works on every finite graph

[First collision](../Inside-Returns/Driver.md) · [Mode proof](../../collection/Inside-Reuse/WholeSign.lean#L88) · [Spectral identity](../../collection/Inside-Reuse/MirrorBand.lean#L59) · [Checks](../../collection/Inside-Reuse/signals.py) · [Output](../../collection/Inside-Reuse/signals.txt)

Start with two nonzero laws satisfying [positive exchange weights](../../collection/One-Proof/InsideKernel/Law.lean#L107). The [reconstruction theorem](../../collection/One-Proof/InsideKernel/Law.lean#L257) supplies finite matrix sizes $n,m$. Take unequal sizes. In the existing comparison model use

$$
v=\frac{2mn}{m^2+n^2},\qquad
C=\frac{(1+v^2)(1+3v^2)}8,\qquad
\lambda=1-C,\qquad
J_0=\frac12\log\frac{1+v}{1-v}.
$$

In this branch $`0<v<1`$ and $0<\lambda<7/8$. The [graph implementation](../../collection/Inside-Returns/SignalLaw.lean) chooses the zero-field sign distribution with weights proportional to $\exp(J_0\sum_{ij\in E}\sigma_i\sigma_j)$, counting each unordered bond once. With probability $C$ redraw a uniformly chosen site from its conditional distribution. Otherwise idle. The comparison and update rules specify an architecture. Neither the graph nor this use of the parameters follows uniquely from the two matrix sizes.

## A global contrast from a single redraw

Let $\pi$ be the normalized law and $K$ the column-stochastic update. Define $p_x=\sqrt{\pi_x}$, $\chi_x=\prod_i\sigma_i(x)$ and $D=\mathrm{diag}(p)$. On each pair differing at only the refreshed site the input signs of $\chi$ cancel. Hence $K\chi=\lambda\chi$. In a calibrated coherent collision the compressed matrix is $A=D^{-1}KD$. Two orthonormal modes therefore have the following form.

| Clean name | Normalized amplitude at $x$ | First value |
|---|---|---:|
| 0 | $p_x$ | 1 |
| 1 | $\chi_x/p_x$ divided by its norm | $\lambda$ |

Their inner product vanishes because the graph has at least one site. The first value of the contrast is independent of topology and system size. The vector itself can be expensive to construct. The two-mode theorem gives the four joint inputs of [the timing experiment](Travel.md) by taking products. For many copies the comparison uses only the two extreme tensor powers per side.

## A paired spectrum

More generally let $\mu_x>0$ be any positive weight on binary configurations and let $S=\mathrm{diag}(\chi)$. The symmetric conditional refresh $P_i$ on configurations $x,y$ differing at site $i$ is projection onto $(\sqrt{\mu_x},\sqrt{\mu_y})$. Reciprocal weights swap the diagonal entries. Conjugating by parity reverses the off-diagonal signs. Thus $P_i(1/\mu)+S P_i(\mu) S=I$. For $A_\mu=\lambda I+\sum_i w_i P_i(\mu)$ with $\sum_i w_i=1-\lambda$,

$$
\boxed{A_{1/\mu}+S A_\mu S=(1+\lambda)I.}
$$

[Lean checks this matrix equation](../../collection/Inside-Reuse/MirrorBand.lean#L59) for the specified refresh matrices. Their identification with the symmetric Markov matrices follows entry by entry. A mode of value $z$ corresponds to one of value $1+\lambda-z$ in the reciprocal system. The [fixed generator](../Inside-Returns/Driver.md) assigns squared frequency $2(1-z)$, so the two squared frequencies sum to $2C$ in that convention.

## When can one apparatus provide both?

In the sign model reciprocal weights reverse the preference of every bond. If two colours suffice for the graph, flip the sites of one colour. That permutation exchanges the two distributions, preserves the update weights and gives an internal spectral reflection. Applying the permutation to $p$ and then the parity sign prepares the contrast. This still presumes coherent access to $p$ and the controls.

Conversely, suppose a fixed subset flip maps the normalized law to its reciprocal for every configuration at nonzero coupling. The two energy polynomials then agree up to a constant after negation. Both have zero uniform mean, so the constant is zero. The distinct bond products are orthogonal under uniform averaging. Each bond must therefore change sign, which requires two colours. This characterizes the subset-flip method. Other ways of obtaining spectral coincidences are left open.

The [enumeration](../../collection/Inside-Reuse/signals.txt) found at least one successful flip in exactly 51 of the 75 labelled simple graphs on one through four sites. At $v=4/5$ the triangle has a maximum sorted self-pairing discrepancy of 0.1022. The four-cycle has zero within tolerance. Both obey the reciprocal identity. The shortcut depends on topology even though the first value is the same.
