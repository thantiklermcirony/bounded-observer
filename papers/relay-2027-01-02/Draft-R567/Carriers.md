# When does a common two-point law give a local field?

**R567 · Main synthesis · Conditional mathematical result**  
[Instrument](Pulse.md) · [Matrix theorem](Matrix.md) · [Signal cost](Limits.md) · [Paired routes](Pair.md) · [Exact checks](crossing.py) · [Output](crossing.txt) · [Lean steps](Reader.lean)

Two readings of the **same** equilibrium agree on all second moments. One keeps the order of operations on a common carrier. The other reads scalar expectations using a probe. At unit variance their limiting fourth moments are **2 and 3** respectively. This note gives a continuous choice of weights between those regimes, a binary experiment, and a test of locality. The choice of how to combine records is physical input.

## 1. The cost of observing a fluctuation

Take [the R566 model](../Draft-R566/Fluctuations.md) and a nonzero transverse smooth test $f$ with compact support away from zero momentum, normalized to $V(f,f)=1$. Use $D=\sqrt{\beta/q}$, $a=m^{-1/10}$ as in [Pulse](Pulse.md). Compare two laws on unknown doors with equal priors. One is the stated equilibrium. The other is the explicit image of that law in [Limits §3](Limits.md), suppressing this test. They have the same order of short-word and commutation accuracy. The second law is a constructed alternative. We do not infer that it describes another equilibrium.

**Query theorem.** The cost of a fixed positive distinguishing advantage, for example success at least $2/3$ for all sufficiently large sizes, is of order

$$
 \frac{D}{a}=\frac{1}{a}\sqrt{\frac\beta q}.
$$

For the lower bound the coupled tuples differ by $O(a/D)$ in each door with probability tending to one. Replacing queries one at a time bounds trace distance by the number of calls times this operator error, including controls, inverses and any intervening channels. For the upper bound, compile the single-bit [pulse](Pulse.md). The [matrix law](Matrix.md) gives the limiting fringe on the equilibrium as

```math
 b(s)=\int_{-2}^2 e^{isx}\frac{\sqrt{4-x^2}}{2\pi}\,dx
 =\sum_{k\ge0}\frac{(-1)^k s^{2k}}{k!(k+1)!}.
```

This follows by integrating the power series using the Catalan moments. On the suppressed alternative the fringe tends to one by $|e^{ix}-1|\le|x|$ and the vanishing normalized second moment. A paired carrier gives the squared modulus of each fringe. At $s=2$, $`-0.034<b(2)<-0.032`$ by the [rational series check](crossing.py). Declare equilibrium on the minus outcome. The limiting success is $(3-b(2))/4$ for the ordinary carrier or $(3-b(2)^2)/4$ for the paired one. Both exceed $2/3$. Each paired call costs at most a constant number of elementary calls if access to the conjugate representation is also allowed. The same hybrid bound applies directly to paired queries by the tensor product inequality.

This is an asymptotic comparison with a specific suppressed signal, and counts uses of the doors. Even the matching upper bound is enormous at $\beta=q^{96}$. Nothing in this calculation proves a universal temperature law, an optimal laboratory design or a lower bound for guessing a theoretical mean without sampling a system.

## 2. How many independent carriers?

Take one equilibrium tuple. For a finite list of real weights with $\sum_j w_j^2=1$ define

$$
 A_f=\sum_j w_j B_f^{(j)},\qquad
 \kappa=\sum_j w_j^4,\qquad N_{\rm eff}=1/\kappa .
$$

Here $B_f=M_f/\sqrt q$ from [Matrix](Matrix.md). The superscript places the same matrix on a different tensor copy of a maximally mixed carrier. Use normalized product trace. The matrices depend on the **same** tuple, so no independent draw of the five operations is assumed. Independence comes from the product input on the carriers. A fixed trace fringe can also be implemented with one recycled carrier reset to its mixed state between complete comparison words, retaining the path bit. This needs a reset resource.

The following limits hold in probability over the tuple and allow the finite list of weights to change with $q$. The right sides may also vary with $q$, in which case the statements bound the difference by $o_{\Pr}(1)$.

**Pairing rule.** For any fixed ordered trace of $A_{f_1}\cdots A_{f_{2k}}$, take all pairings of the positions. Each pairing contributes the product of its covariances $V(f_i,f_j)$ times the probability that, on independently coloring each pair with color probabilities $w_j^2$, no two crossing chords have the same color. Odd words vanish in the limit. Equal weights on $n$ carriers give the number of proper colorings of the crossing graph divided by $n^k$.

**Proof.** Expand the trace over assignments of positions to carriers. The subword at each carrier retains its order. A singleton gives exactly zero because every $B_f$ is traceless. For a fixed partition of positions into subwords of sizes $d_j\ge2$, the sum of absolute weights over distinct assignments is at most $\prod_j\sum_i |w_i|^{d_j}\le1$. Thus the convergence in [Matrix §4](Matrix.md) may be applied to each of the finitely many word types with a total error uniform in the number of carriers. Within each carrier only noncrossing pairings survive. Regrouping by the full pairing gives precisely the stated coloring rule. Related crossing-graph formulas occur in [central limits for graph-dependent independence](https://arxiv.org/abs/2411.13062). Here the colors correspond to a choice of register in the five-door calculation.

There is just one crossing pairing at order four. It receives weight $1-\kappa$. Hence, writing $x=V(f,f)$, $y=V(g,g)$, $z=V(f,g)$, and suppressing the errors,

```math
 \begin{aligned}
 \tau(A_f^2)&=x,\qquad \tau(A_f^4)=(3-\kappa)x^2,\\
 \tau(A_f^2 A_g^2)&=xy+(2-\kappa)z^2,\\
 \tau(A_f A_g A_f A_g)&=2z^2+(1-\kappa)xy,\\
 \tau([A_f,A_g]^\dagger[A_f,A_g])&=2\kappa(xy-z^2).
 \end{aligned}
```

Thus $\kappa$ can be read either from the fourth moment or from a commutator of two orthogonal unit tests. For $n$ available carriers, $\kappa\ge1/n$ with equality at equal absolute weights by summing the squares of $w_j^2-1/n$. More carriers help only if no single one continues to dominate.

This count is incomplete at order six. With squared weights $(1/2,1/2)$ or $(2/3,1/6,1/6)$ one obtains the same $\kappa=1/2$. Three mutually crossing pairs have valid coloring probabilities zero and $1/9$. Use an ordered word $fghfgh$ with three mutually orthogonal unit tests to isolate the difference.

## 3. An order experiment with one bit

Choose two orthogonal unit tests in the same annulus. For example use disjoint smooth even opposite pairs of angular patches and project a constant vector into their transverse planes, then normalize. With each carrier compare the ordered loop

$$
 e^{isw_jB_f}e^{isw_jB_g}e^{-isw_jB_f}e^{-isw_jB_g}
$$

to the identity. Negative pulses can use exactly the reverse of the positive route. Retain the control coherently and reset only the carrier between comparisons. The off-diagonal control element is multiplied by the complex normalized trace of each loop or its conjugate depending on convention. For a fixed finite weight list, the limiting real fringe is

$$
 \mathcal C_w(s)=\prod_j\left[1-(1-b(sw_j)^2)^2\right].
$$

Indeed the two generated algebras are free in the limiting trace, meaning alternating products of centered elements from different algebras have zero trace. For polynomials this follows by grouping the noncrossing pairings into successive single-test blocks. An alternating pairing between blocks with no internally isolated block is impossible. Choose the shortest bridge between distinct blocks of the same test. An intervening complete block must pair internally, since it cannot cross that bridge or make a shorter one. Centering removes exactly the terms with an isolated block by inclusion and exclusion. Exponentials follow by polynomial approximation on the bounded spectra in probability.

For unitaries $U,V$ from the two algebras, expand around the respective means $u,v$. Only the constant term and the two same-algebra pairs survive in $\tau(UVU^\dagger V^\dagger)$, giving $|u|^2+|v|^2-|uv|^2$. This proves the formula. For paired hardware the fringe is $\mathcal C_w(s)^2$. For fixed $w$ the total door cost at fixed $s$ is $O_f(D\sum_j |w_j|/a)$, with an analogous contribution for the second test. The bound concerns a single launch. Statistical precision is a separate cost.

At $s=2$ one carrier gives nearly zero fringe. With $n$ equally weighted independent carriers the fringe tends to one as $n$ grows after the size limit. The small-$`s`$ expansion starts with $1-\kappa s^4$. The [exact calculation](crossing.txt) gives intermediate values and rigorous series enclosures. This experiment distinguishes the two uses of a register through a probability. Comparing two-point functions alone would miss the difference.


### Resources when the number of carriers grows

The joint trace theorem permits a growing number of weights. Here is one direct simultaneous reading at equal weights. On the event $`\|B_f\|,\|B_g\|\le3`$, whose probability tends to one for the unit tests, a cycle at exposure $h=s/\sqrt n$ has group-commutator unitary $C$ with $`\|C-I\|\le 2|h|^2\|B_f\|\|B_g\|`$. This follows by commuting $e^{ihB_f}-I$ with $e^{ihB_g}-I$. Its logarithm for small $h$ has zero trace because the path from zero has determinant one and no eigenvalue at $-1$. Consequently $|\tau C-1|=O(h^4)$ by the exponential remainder and $|(\tau C)^n-1|=O(s^4/n)$.

A sharper expansion uses $\log C=-h^2[B_f,B_g]+O(h^3)$ by multiplying the Taylor series with bounded remainders. Hence

```math
 1-\tau C=\tfrac12 h^4\,\tau([B_f,B_g]^\dagger[B_f,B_g])+O(|h|^5).
```

For $n\to\infty$ the minus probability times $n$ converges in probability to $s^4/2$ for orthogonal unit tests. The pulse compilation error per copy is bounded by $P_m O(\log(q)/q)$ uniformly for bounded exposures. Thus this relative prediction survives compilation for $n\le q^{1/3}$ growing to infinity. Total length is $O_f(\sqrt n D/a)$ per launch with ideal resets. The one bit must retain coherence over that length. Estimating a small probability to fixed relative precision costs order $n$ independent launches by elementary binomial variance for this estimator.

More generally $1=(\sum w_j^2)^3\le(\sum |w_j|)^2\sum w_j^4$ by Hölder. Equal weights minimize both collision at a given carrier count and the required sum of absolute exposures at those attained collision values. This is a bound on the stated exposure schedule. It does not exclude alternative circuits or readings. [Explicit finite tensor and reset checks](order.py) and [a separate Gaussian matrix control](order.txt) illustrate the experiment.

## 4. When can the result represent a local field?

The following are equivalent within this family of ordered trace readings in the scaling limit.

1. The largest squared weight tends to zero.
2. The fourth moment tends to three on a unit test.
3. All ordered moments tend to the ordinary Gaussian pairing rule of the [R566 scalar probe](../Draft-R566/Fluctuations.md).
4. The normalized squared commutator tends to zero for a pair of linearly independent tests in the covariance norm.

Indeed $(\max_j w_j^2)^2\le\kappa\le\max_j w_j^2$. For a fixed pairing with $h$ crossings the probability of a forbidden color coincidence is at most $h\kappa$ by a union bound. The second and fourth order formulas give necessity. This is a statement about product traces. The definition of spatial locality in a physical field theory requires an additional step.

### Two positive reconstructions

Use the limiting Euclidean moments on conserved currents, after choosing the time mirror of R566. The annular restriction applies to the efficient pulse. The moment theorem itself allows general smooth compact momentum tests, and the limiting forms extend by covariance-norm continuity. Smooth conserved currents compactly supported in position can be approximated in that norm by multiplying their Fourier transforms by even smooth annular cutoffs expanding to all nonzero momenta. This is a statement about the limit. A finite frequency window cannot give exact position support.

On the positive Euclidean time side, write $K_E j$ for the spatially transverse part of $`\int_0^\infty e^{-\omega t}j(t,\mathbf p)\,dt`$, with $\omega=|\mathbf p|$. Use measure $d^3\mathbf p/((2\pi)^3 2\omega)$. The [conserved reflection calculation](../Draft-R566/Gauge.md) gives exactly $\langle K_E j,K_E k\rangle$ for the two-point reflected form. Time shifts of the source give the contraction $e^{-s\omega}$ for $s\ge0$.

For the Gaussian moments, subtract internal pairings on each side of the mirror by Wick ordering. Across the wall all bijections between the two equal-length lists contribute. This is the symmetric tensor inner product with the usual factorial normalization. For noncrossing moments use the ordered Wick recursion

$$
 W(j_1,\ldots,j_n)=X(j_1)W(j_2,\ldots,j_n)
      -V(j_1,j_2)W(j_3,\ldots,j_n),
$$

with $W()=1$ and $W(j)=X(j)$. Here $V$ uses the Euclidean currents before reflection. Equivalently take the left creation operator on full tensor space and its adjoint. Their sum has the noncrossing moments because removal acts on the most recently added factor. The recursion leaves just the tensor of the indicated arguments on the vacuum. Reflection reverses order in the adjoint product. Only the order-preserving match from one unreflected list to the other remains, giving the full tensor inner product on the reflected one-particle space. Unequal degrees are orthogonal. This proves reflection positivity in both cases, and product copies preserve it. The full tensor ordering lacks permutation symmetry, so positivity alone cannot establish locality. These constructions are standard in [Fock space Wick calculus](https://arxiv.org/abs/math/0303045).

### A spacelike test on the resulting fields

Continuing positive-energy time translations gives $e^{-it\omega}$ on each one-particle factor. For a real compactly supported conserved spacetime current write $K j$ for the transverse spatial projection of its positive-energy Fourier restriction $(\omega,\mathbf p)$ with the same measure. Take the sum of creation and annihilation with wavefunction $K j$ on symmetric or full Fock space respectively. The positive-energy two-point function for conserved currents continues the reflected kernel. For pairwise time-separated supports with the list in the corresponding time order each contraction is the continuation of its Euclidean time factor, with the time component Wick rotated. All higher ordered functions follow by the same pairings. This constructs two free realizations on conserved smears. It requires a choice of time and positive-energy continuation. It is not a derivation of microscopic real-time evolution of the doors.

On the mass shell, conservation permits replacing the transverse product by the spatial current product minus the temporal one. Hence $`2i\,\mathrm{Im}\langle Kj,Kk\rangle`$ vanishes for spacelike separated supports. Indeed its scalar commutator distribution is proportional to the spatial inverse Fourier transform of $\sin(|\mathbf p|t)/|\mathbf p|$, the difference of the outgoing and incoming spherical kernels supported on $|\mathbf x|=|t|$ in three space dimensions. This follows by integrating over angles, or by the Fourier transform of uniform surface measure on a sphere.

On symmetric Fock space the field commutator is precisely this scalar times identity on the finite-particle domain. It vanishes at spacelike separation. These are the free Maxwell correlations on conserved currents. Smearing the field strength against a compact antisymmetric test tensor corresponds by integration by parts to such a conserved current.

On full tensor space the same vacuum scalar vanishes there. But the commutator applied to the vacuum also has the two-particle part

$$
 Kj\otimes Kk-Kk\otimes Kj .
$$

Its squared norm is twice the Gram determinant of $Kj,Kk$. Choose a nonzero compact spatial curl current with a smooth compact time envelope having nonzero mass-shell restriction, and a sufficiently large spatial translate. Their supports are spacelike separated. The translation multiplies the wavefunction by a phase nonconstant on an open set of its support, so this determinant is positive. For the weighted product field the two-particle vectors in different carriers are orthogonal and the squared norm is multiplied by $\kappa$. The two-point functions and the light cone have therefore left a real ambiguity at fourth order.

**Conclusion within this family.** Any limiting nonzero collision weight violates spacelike commutation for these fields. If $\kappa\to0$ the ordered functions converge to the symmetric Gaussian reconstruction and the obstruction vanishes. Locality selects one endpoint of this measurement family. It is an added condition. No claim is made that every possible implementation needs many carriers. In particular the R566 scalar-probe expectation already gives the Gaussian sequence through a different operation. No signal between separated experimenters follows from noncommutation on a shared register.

## 5. What this leaves open

The [joint recording theorem](Records.md) supplies a second selection criterion for this same limit. [Two finite pointers](Route.md) achieve the error order on unknown doors under coherent control. The claim is about simultaneously approximating two fluctuations in a specified input. It does not establish that copies arise spontaneously or remain available.

We have an explicit instrument and an answer to a question that two-point data cannot decide. The same five operations can support an order-sensitive matrix reading and a local free-field reading. The next physical issue is whether the dynamics of independently retained records itself selects the latter reading. The model still supplies the action, the spin couplings, the place to make copies, the equilibrium regime and the coherent controls. No interacting matter sector, selection of spacetime dimension or gravitational field equation follows from this calculation.
