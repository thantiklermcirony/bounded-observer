# Can the three records exist together?

**Daniel John Murray · Bounded Observer R544 · 1 January 2027**

[Calculation](threshold.py) · [Replay](threshold.txt)

One device really has three three-level parts. Another has three alternatives, each of which supports just two parts. Both can have dimension 27. **They can agree on every one of the original fifteen returns.** Four additional returns distinguish the examples below. With larger systems even the traces of every possible word involving at most two families can miss the distinction.

## 1. What the comparison assumes

Take six unitaries in a finite complex matrix system of dimension $D$. Three pairs have been identified. Operations from different pairs commute **exactly**. The normalized full trace $\tau$ is available. In the return formulation these conditions use the One Law, genuine inverses and twelve cross returns equal to one. For the dimension tables each pair must also be noncommuting somewhere. No clock or geometry enters.

Write $`C_i=U_iV_iU_i^*V_i^*`$ for the ordered commutator of pair $i$, $z_i=\tau(C_i)$ and $\omega=e^{2\pi i/3}$. Within each joint irreducible block the three generated algebras are commuting factors. Indeed each centre commutes with all generators and hence acts by scalars. Their product represents the tensor product of their full matrix algebras faithfully by simplicity and with multiplicity one by irreducibility. A block therefore has size $b=d_1d_2d_3$. The full trace averages its block traces with weights $b/D$, counting repeated blocks separately. This is the operational subsystem setting of [Zanardi, Lidar and Lloyd](https://arxiv.org/pdf/quant-ph/0308043), applied within each block.

A **common block** here means that all three $d_i$ are at least three. The null hypothesis is that no such block exists. If $D\le27$, a common block consumes the entire space and all three dimensions are exactly three. With no cap, finding one leaves the other blocks and physical interactions unresolved.

## 2. An observation that must vanish under the null

Put $`H_i=(C_i-C_i^*)/(2i)`$, with the imaginary unit in the denominator. Define

```math
 T=\tau(H_1H_2H_3)
   =-\frac14\sum_{s,t\in\{-1,1\}}st\ \mathrm{Im}\,\tau(C_1 C_2^s C_3^t).
```

The equality follows by expanding the product and pairing conjugate words. On a block this trace is the product of the three local normalized imaginary traces. A commutator has determinant one. In dimensions one and two its trace is real, since the two eigenvalues in dimension two are conjugate. **Every block lacking even one third level contributes zero.** Hence $|T|$ lower bounds the fraction of dimension in common blocks. In particular any nonzero $T$ certifies coexistence. Zero is inconclusive because of cancellation or real traces. With three ideal commutators $\omega I$, $T=3\sqrt3/8$.

This product uses three operations on the same target before taking the trace. Multiplying the three separately averaged readings gives a different answer.

### Two systems of dimension 27

Use the following lists of three commutator eigenvalues.

$$
 A=(-1,i e^{i\pi/3},i e^{-i\pi/3}),\qquad
 B=(i,e^{-i\pi/4+i\beta},e^{-i\pi/4-i\beta}),\qquad
 \cos\beta=1/(3\sqrt2).
$$

Both lists have product one. To realize any such list take the diagonal unitary of successive cumulative products and the cyclic shift. Their ordered commutator has exactly the desired diagonal. The two local normalized traces are $a=(-1+i)/3$ and $b=(1+2i)/9=(1+2a)/3$.

* Use $B$ on all three factors of a single $(3,3,3)$ block. Each local pair is noncommuting and acts irreducibly since the diagonal entries of its cumulative products are distinct and the shift cycles them. All three edge returns are $b$, with $T=8/729$.
* Use $A$ on the two active factors of each of $(1,3,3)$, $(3,1,3)$ and $(3,3,1)$ in a direct sum. Use identities on the missing factors. Each edge again returns $b$ and all twelve cross returns are unchanged. Now $T=0$.

### Even every two-family word can coincide

Use four equal blocks of dimension 27. In each block let three bits determine which factors have the ordinary three-level clock and shift. Inactive factors have two identities. Compare the uniform direct sum over even parity bits with the one over odd parity bits. Every two-bit marginal is uniform in both cases. Thus the normalized traces of **all words of any length** using at most two families coincide. This also covers linear combinations of those separate traces. A protocol that reuses a hidden block across three families goes beyond that observation model.

Only the odd system includes the all-active block, with one quarter of the weight. The two $T$ values are zero and $3\sqrt3/32$. Both systems have $D=108$. Inactive factors count as multiplicity when splitting into irreducibles.

## 3. Two prospective tests using the same target throughout a trial

Both proposals require the exact cross-family controls and tracial input in section 1. They test for a common block conditional on those inputs. Neither can certify commutation from finite data. Both compare the null to the particular ideal case $C_i=\omega I$ with fixed orientations.

**Two paths.** Choose $s,t$ as fresh uniform independent signs. Measure the imaginary part of the corresponding ordered word by a phase-calibrated two-path measurement with binary values $\pm1$, and multiply the outcome by $-st$. Its mean is $T$. A positive result has probability $1/2$ under the null and $1/2+3\sqrt3/16$ in the ideal case. The path comparison requires a controlled word or equivalent reference. Reading just the target output loses the phase.

**Three paths.** On the same tracially prepared target, use successive phase measurements for $C_1,C_2,C_3$. For each prepare a fresh three-path control in an equal superposition, apply the controlled powers $I,C,C^2$ and read the discrete Fourier basis. This is an application of [phase estimation](https://arxiv.org/abs/quant-ph/9708016). The target operators for the outcomes are

$$
 K_j(C)=\frac13\sum_{r=0}^2\omega^{-jr} C^r,\qquad j=0,1,2.
$$

The three squared norms sum to one on each normalized input by Fourier orthogonality. Count a trial as positive only when all three outcomes are $j=1$. Within a block the three probabilities multiply under the full trace. On a one- or two-dimensional factor, conjugate symmetry of the commutator spectrum makes outcomes 1 and 2 equiprobable, so each has probability at most one half. Thus the full positive rate $P$ is at most one half under the null. This is attained by $(2,3,3)$ with commutator spectra $(\omega,\bar\omega)$, $(\omega,\omega,\omega)$ and $(\omega,\omega,\omega)$. The ideal three-level triple gives $P=1$. In general the common weight is at least $\max(0,2P-1)$.

| Measurement | Absolute allowance | Trials | Reject null at | False alarm at most | Miss of ideal at most |
|---|---:|---:|---:|---:|---:|
| Two paths | 0 | 23 | 16 positives | 4.657% | 3.618% |
| Two paths | 0.02 | 29 | 20 positives | 4.892% | 4.258% |
| Three paths | 0 | 5 | 5 positives | 3.125% | 0 |
| Three paths | 0.02 | 8 | 7 positives | 4.483% | 1.034% |

These are prospective binomial bounds, with no trial data. The allowance is an independently justified absolute error in the **whole trial** probability conditional on earlier trials, including all readout and preparation errors. The nonzero allowances are hypothetical. The same tail bounds follow using fresh uniform variables to dominate each conditional Bernoulli probability. Prespecify the sample size, orientation, handling of missing outcomes and one decision rule. Combining tests after seeing the data invalidates the stated guarantee.

The low count for three paths spends extra control per trial. The external control is separate from the target. A single qubit prepared on the preferred eigenvector of a conjugate pair can defeat the bound if the full trace is replaced by an arbitrary state. Reusing one ideal clock and shift three times defeats it if the cross relations are dropped. The trial counts exclude establishing those assumptions.

## 4. How far the original fifteen returns alone can go

Let $`S=\sum_i|\mathrm{Im}\,z_i|`$ and $J=\sum_i\mathrm{Re}(\bar\omega z_i)$. The following are sharp maxima when there is no common block and each pair is noncommuting somewhere. Write $u=\sqrt3/2$ and $v=\sin(2\pi/5)=\sqrt{10+2\sqrt5}/4$.

| Available size information | Maximum $S$ | Maximum $J$ |
|---|---:|---:|
| $D\le27$ | $(32+9\sqrt3)/25=1.903538\ldots$ | $5/2$ |
| $D=27$ | $(12+27u+15v)/27=1.838834\ldots$ | $13/6$ |

The first $S$ maximum occurs at 25 on $(4,4,1)\oplus(1,3,3)$. The second occurs on $(3,4,1)\oplus(1,3,5)$. The two $J$ maxima use $(2,3,3)$ alone or with $(3,3,1)$ added, respectively. The [full dimension table](threshold.txt) covers all sizes through 27.

### Keeping the three numbers can beat adding them

Sort the three absolute imaginary returns as $x\le y\le z$. If $x+y>1$, **each** pair of families must simultaneously have dimensions at least three in some block. Otherwise one of the two imaginary traces would vanish on every block, bounding the sum of their absolute averages by one. Without a common block these three overlaps require three distinct blocks each of size at least nine.

Under $D\le27$ the only remaining alternative is exactly the three nine-dimensional blocks of section 2. Each family is then active in two thirds of the space and $z\le2u/3=1/\sqrt3$. Hence

$$
 x+y>1\quad\text{and}\quad z>1/\sqrt3
$$

force a common block. For example $(0.51,0.51,0.58)$ passes this test despite a sum of just 1.60. Each value is attainable in dimension three by varying a determinant-one diagonal continuously from identity to the central phase $\omega$. The balanced bound $1/\sqrt3$ is attained in the three-block alternative by taking $\omega$ on every active factor. A negative real part of any edge return can replace the second condition since the three-level normalized real part is at least $-1/2$ and one third of the weight is identity in that alternative.

### Exact finite calculation

The normalized traces of determinant-one unitaries have a known geometry, studied by [Kaiser](https://arxiv.org/abs/math-ph/0609082). Here is the support calculation needed for the table. A commutator has eigenphases summing to zero modulo $2\pi$ and every such list occurs by the cumulative-product construction. In any direction $\alpha$ the largest normalized projected trace in dimension $d$ is

```math
 h_d(\alpha)=\max_{0\le k<d}\cos(2\pi k/d-\alpha).
```

Indeed, at an extremum of the sum of cosines under the phase constraint all sines of the shifted angles are equal. If two different angles occur their cosines are opposite, giving at most $1-2/d$ on average. For $d\ge3$ this is below $\cos(\pi/d)$ by $\cos x\ge1-x^2/2$. Equal angles give the stated maximum. The one- and two-dimensional cases follow directly.

For the absolute imaginary vector, take every list of ordered triples of positive dimensions with total block size $D$, excluding common blocks and requiring every family to have dimension at least two somewhere. Each list allows exactly the box from zero to the three coordinates

```math
 \frac1D\sum_{\text{blocks}} b\, h_{d_i}(\pi/2),\qquad i=1,2,3.
```

The upper bound follows by averaging. All intermediate magnitudes are available independently by varying determinant-one spectra in each factor. To reach zero with a noncommuting pair use a nontrivial conjugate pair and ones elsewhere. For a positive intermediate value a continuous path from identity to an extremal central phase suffices. The realizing representation may split further, which cannot create a common block inside a block missing a third level. This gives a finite membership criterion for the imaginary vector alone. Real parts supply additional information.

For scalar maxima the script adds one ordered triple at a time, keeping the best unnormalized sum at each total size and each mask of families already noncommuting somewhere. It starts at size zero with no families and requires all three in the final mask. All future contributions depend only on size and mask, so this recursion exhausts the alternatives. For $S$ use the imaginary projection with aligned signs. For $J$ use $\alpha=2\pi/3$. The script relaxes the individual bound to one above dimension six for $S$ and above dimension four for $J$. Every reported optimum is attained using only exact small dimensions. For $d=2$ take the central phase $-1$ to keep a genuine edge. No system smaller than six supports all three edges.

In the table's exact columns a tuple $(a,b,c)$ represents $a+bu+cv$ for **twice the dimension times the score**. Each comparison uses integer enclosures checked by squaring. Block tokens such as 341 mean $(3,4,1)$. The matrix examples use floating point.

## 5. An exact cost for the simpler single-edge experiment

Suppose each trial may choose just one of the three fixed edges and test the phase $\omega$ on that edge alone. Write $k_i=\mathrm{Re}(\bar\omega z_i)$ and $q_i=(1+k_i)/2$ for its positive rate. Assume independent fresh trials with stable probabilities, $D\le27$ and the same trusted cross relations. A rule with perfect acceptance of ideal all-positive histories requires **at least 32 trials in the worst case** to achieve a false positive probability at most 5 percent. This count applies only to this measurement class.

First, under the null $\sum_i k_i\le5/2$ and $\prod_i q_i\le3/4$. For the sum, any dimension at most two gives $k_i\le1/2$. For the product, if there is no $(2,3,3)$ block up to permutation, each block scores at most $12/5$. A dimension one gives at most $3/2$, two dimensions two give at most two, and the only remaining possibility is $(2,3,4)$ scoring at most $3/2+u$. Arithmetic-geometric mean gives $\prod q_i\le0.9^3$. Otherwise the exceptional block takes 18 dimensions and the remaining fraction $r$ uses at most nine dimensions. Those smaller blocks score at most $3/2$ each. Label the weak edge 3. Then $J\le5/2-r$ and $k_3\le1/2+r/2$. Thus

$$
 q_1+q_2+\frac43 q_3 =\frac{3+J}{2}+\frac{1+k_3}{6}\le3.
$$

Arithmetic-geometric mean proves the product claim.

Test each edge ten times, then use two distinct edges sampled uniformly without replacement. Require all 32 results positive. The null pass probability is at most

$$
 (3/4)^{10}(11/12)^2 < 0.04732
$$

because the mean of the pair products is at most the square of the mean of the three rates. The ideal passes certainly. Conversely the three permutations of $(2,3,3)$ can realize rates $(3/4,1,1)$ up to order by taking the weak commutator $-I$. For any possibly randomized adaptive schedule using at most 31 tests, condition on its random choices along the all-positive path. If edge counts there are $n_i$, the average pass probability across these three alternatives is at least $\sum_i(3/4)^{n_i}/3\ge(3/4)^{31/3}>0.05$. Averaging over schedule randomness preserves the lower bound. If $D=27$ is independently fixed, the sharper $J$ bound instead gives a sufficient 21 uniformly randomized trials via $(31/36)^{21}<0.05$.

These results do not remove the need to check the cross relations. The noisy dimension estimate that dispenses with exact commuting is a different task. No physical experiment or machine verification of this full argument is claimed.
