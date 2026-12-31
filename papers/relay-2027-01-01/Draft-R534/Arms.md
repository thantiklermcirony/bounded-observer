# When is an equal comparison forced?

**R534 · Measurement geometry from a restricted family of comparisons**  
[Formal proof](Arms.lean) · [Exact graph check](arms.py) · [Transcript](arms.txt) · [Experiment](Return.md)

Why give eight possible questions equal weight? We can derive that symmetry from an operational condition on how the comparison responds to blocking particular pairs of paths. No distance between physical objects enters. There is an explicit cost in assuming the paths can be coherently combined.

## 1. The twelve interventions

A writer receives one of 00, 01, 10, 11 and sends one bit. A reader gets that bit and the choice of first or second digit. Number the eight possible trials from 0 to 7 in row order, first digit then second. With a fixed rule at most six trials can be correct. The pairs of misses of **all** six-hit rules are exactly

~~~
02  06  07  15  16  17  24  25  34  35  37  46
~~~

Here 02 means indices 0 and 2. To verify, fix the four encoded bits and two possible answer pairs. These give 256 possibilities. [The script](arms.py) checks the list. Each index occurs in three pairs. These indices describe a finite calculation, not physical locations.

Let $z_i$ be the eight unnormalized returned histories in a real or complex inner product space, $z=\sum_i z_i$, and $z_e=z-z_i-z_j$ when $e=ij$. Measure absolute return weights on the same scale, including any attenuation used to join arms. Blocking must remove only the specified terms without changing any others. A different apparatus at each blocking pattern is outside this model.

## 2. The sharp identity

Because $\sum_e z_e=9z$,

```math
\sum_e\|z_e\|^2-\frac{27}{4}\|z\|^2
=\sum_{ij}\left\|z_i+z_j-\frac14z\right\|^2\ge0.
```

Thus the mean of the twelve blocked weights is at least $9/16$ of the unblocked weight. Equality forces **every returned history to be the same vector**, even in the presence of extra dimensions. Indeed subtract $z/8$ at each vertex. These deviations change sign across each edge. The graph is connected and contains the odd cycle 0,2,4,3,7,0. All deviations vanish. Equal branch probabilities alone would allow different phases and directions. This check rules out those differences on the histories tested.

[Arms.lean](Arms.lean) proves the identity, the bound and vector equality. Its second part starts from [the One Law](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean). For eight marked journeys $p_i$ define the weight of a subset $S$ by

```math
m(S)=\mathrm{Re}\,\sum_{i,j\in S}W(p_i p_j^*).
```

The representation theorem identifies this number with the squared norm of a sum of matrices. The file flattens matrices into a finite inner product space solely to express that identity. **Inside534.Paths.commonFuture** proves from the law and the twelve-mask bound that $W(a p_i b)=W(a p_j b)$ for every common prefix and continuation. The proof gives equality of the represented matrices, hence also of all subsequent squared branch weights. It does not give equality of two physical objects. Sums of amplitudes are not sums of frequencies from separately measured journeys.

## 3. Why the fractions matter to a physical reader

Let orthogonal projections $P_i$ partition a finite system. Let $H$ be a linear contraction describing a successful exit, and $u$ a unit calibration input with $`\|Hu\|=1`$. Put $z_i=HP_i u$. Equality in the blocked test makes $z_i=Hu/8$. Since $`H^*Hu=u`$, taking inner products with $Hu$ gives

```math
\|P_i u\|^2=1/8 .
```

The eight normalized arms $e_i=\sqrt8 P_i u$ are orthonormal. For any scalars $a_i$,

```math
\Big\|H\sum_i a_i e_i\Big\|^2=\frac18\left|\sum_i a_i\right|^2 .
```

The exit on this span is forced to be the equal-amplitude comparison. Its phase convention is fixed by the calibration launch. In particular, if one actually resolves the arms first and keeps a sign record, the exit succeeds with probability $1/8$. Conditional on success every sign is equally likely and every subsequent common test of the returned state is independent of that sign. An external copy of the record would be an extra route.

There is a design interpretation. Suppose a perfect reference launch must pass, but no launch confined to any of the twelve six-arm winning subsets may pass with probability above $3/4$. Then $`\|H\sum_{k\notin e}P_k u\|^2\le(3/4)\sum_{k\notin e}\|P_k u\|^2`$. Averaging the right side gives $9/16$. The identity forces equality. Conversely the equal exit obeys every such ceiling on this span by Cauchy–Schwarz. This is one reason a uniform comparison can be required by the rules of a game.

**Limit.** If the calibration covers just one internal state, another orthogonal sector may transmit everything. For instance take the direct sum of the equal exit and the identity on a second eight-arm space. It passes all the first-sector calibrations and admits a perfect single-arm return elsewhere. To infer the reversible comparison of [Return](Return.md) on a memory space, require the aligned input and equality on a spanning family of that memory with consistent arm identifications, or specify the exit as a trusted operation. In detail, on an aligned subspace $U$ with $H$ isometric and equality for its spanning inputs, linearity gives $`HP_i|_U=H|_U/8`$. Inner products then give $`(P_i|_U)^*(P_i|_U)=I_U/8`$. This identifies the necessary isometries on the accessible arms. It says nothing about unused modes.

## 4. Sensitivity and economy

Let $B$ be the unsigned edge incidence matrix with rows indexed by the twelve pairs. The left-side excess in section 2 is the squared norm of $B$ applied to the deviations $z_i-z/8$. The exact polynomial of $B^\mathsf{T}B$ is

$$
(t-2)(t-4)^2(t-6)(t^2-4t+2)^2 .
$$

The script checks nine integer evaluations by exact determinants, sufficient for degree eight. Its least eigenvalue $2-\sqrt2$ is positive. Therefore the sum of squared deviations is at most the excess divided by $2-\sqrt2$. This constant is attained along a least eigenvector, perpendicular to the constants. For $`D=\sum_i\|z_i-z/8\|^2`$ and nonzero resolved weight $`p=\|z\|^2/8+D`$, the normalized labelled vector has squared overlap $1-D/p$ with the ideal equal vector when $z\ne0$. Thus the total variation distance of any readout from its ideal counterpart is at most $\sqrt{D/p}$ by the pure-state trace distance bound. If $z=0$, use the trivial bound one. This estimate concerns the tested launch. Stationarity across blocking trials is a separate assumption.

How many pairs are needed if positive weights are allowed? For a single weighted version of the identity require all eight incident weight sums equal. Normalize these sums to one. A full-column-rank incidence matrix on the support is necessary and sufficient for equality to force equal histories. A nonzero null vector has zero sum by balance, and supplies a counterexample if rank fails.

The minimum is **ten pairs**. Here is why the enumeration is sufficient. In the polytope of nonnegative edge weights of degree one, an extreme support has linearly independent edge columns of the vertex incidence matrix, or a small signed perturbation would be possible both ways. Leaves force isolated matched pairs. Every other connected component has at least as many edges as vertices and hence exactly as many by independence. All its degrees are two, so it is a cycle. An even cycle admits an alternating perturbation. Odd cycles must occur in pairs since the total number of vertices is even. This triangle-free graph has only eight vertices. Hence all extreme points are perfect matchings. Every feasible support is therefore a union of the seven perfect matchings. The check examines all 51 nonempty distinct unions by integer determinants. One solution in the displayed edge order has weights $(1,1,1,1,1,1,0,2,2,0,1,1)/3$. This minimum concerns this balanced aggregate family only.

The graph method is related to [signless Laplacians](https://doi.org/10.1016/j.laa.2007.01.009). For the broader distinction between path coherence and readable information see [Bagan et al.](https://arxiv.org/abs/1509.04592). The law, reversible controls, repeatable preparation, phase stability and access to path combinations remain assumptions. We have derived a geometry of comparison, without deriving the geometry of physical space.
