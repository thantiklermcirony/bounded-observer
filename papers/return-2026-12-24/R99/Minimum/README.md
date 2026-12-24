# The smallest linear description allowed by the tables

[Research map](../README.md) · [Lean proof](Minimum.lean) · [Exact calculation](check.py) · [Output](results.txt) · [The positive quantum fits](../Construct/README.md)

## Result

At 500 ns, **six linear coordinates, including normalization**, are necessary and sufficient to fit a specified simultaneous confidence region for 72 final probabilities. Six also suffice for the full collection of 39 delays with common linear readouts, allowing a different prepared record at each delay. For a single delay, under ordinary finite-dimensional quantum preparation and readout without hidden side information, the smallest Hilbert dimension compatible with the region at 500 ns is three. The [construction](../Construct/README.md) supplies a qutrit and an alternative with a binary flag.

The minimum concerns tables inside a particular set of sampling tolerances. The true table need not have its smallest possible dimension. Even very small perturbations can increase rank. The physical location and size of the memory are undetermined. A linear coordinate is neither a bit nor a spatial dimension. In particular, a single continuously varying phase entering **nonlinearly** may require many linear coordinates.

We use the measurement design, counts and timing labels of [Rudinger et al.](https://arxiv.org/pdf/2103.03008#page=4), credited with the original discovery of short-delay memory effects. [Data and license](../../R98/Hardware/README.md). This is a retrospective application of the dimension-witness approach. Related background includes [Sikora, Varvitsiotis and Wei](https://doi.org/10.1103/PhysRevA.94.042125), [de Vicente](https://arxiv.org/abs/1809.02414) and the [original reconstruction](../../R96/Origin/README.md). We make no priority claim.

## 1 · An extra linear correction can fail

Use the six histories and six later operations in the ordered list empty, X, Y, XX, XXX, YYY. Each letter denotes a nominal quarter-turn pulse. The first six rows use the idle Gi after the history. The other six use Iz with its reported intermediate result summed out. At a fixed delay write $C$ for the 12 by 6 integer counts of final zeroes, $N=1024$, $X=C/N$, and $H$ for a proposed probability table. The [reader](../../R98/Hardware/check.py) checks all 72 circuits are distinct within the delay.

A normalized linear record with $d$ coordinates has one common normalization. Thus its predictions take the form
$$
H_{ij}=b_j+\sum_{k=1}^{d-1}u_{ik}v_{jk}.
$$
For a quantum record of Hilbert dimension $s$, the real space of Hermitian matrices has dimension $s^2$, with trace fixing one coordinate. A qubit gives at most four. One arbitrary rank-one correction to that table gives at most five.

Build $L_0$ from the row differences $(0,3),(1,4),(2,5),(6,9)$ and the sum of the first six rows minus the sum of the last six, using zero-based indices. Build $R_0$ from the first three corresponding column differences, the sum of columns 0 and 3, and the sum of columns 1, 2, 4 and 5. Divide each row of each matrix by its length to get $L,R$. Both have orthonormal rows. These are contrasts of recorded frequencies. Orthonormalization controls the sampling error and assumes no geometry in physical space.

Since $L\mathbf1=0$, every $d\le5$ description has $\det(LHR^T)=0$. No positivity or specific gate model was used. The last two right contrasts reflect the grouping of the paired axes. We explored different choices before settling on this one.

## 2 · What counts as a fit?

Use both conditions below separately at each of the 39 delays.

1. The total error satisfies $`4N\|X-H\|_F^2\le152`$.
2. For at least one unit right singular vector $v$ belonging to the smallest singular value of $LHR^T$, the projected error satisfies $`4N\|L(X-H)R^T v\|^2\le32`$.

The second condition probes the direction a small model would find hardest to populate. The direction is a property of the candidate table. To prove coverage for the true mean we choose one such vector of the **population** matrix before sampling. This avoids a multiple search over directions of the empirical noise. To show a constructed model fits, it suffices to bound the entire projected squared Frobenius error by 32. [Construct](../Construct/README.md) and section 4 do this.

Assume independent bounded shots across the chosen circuits and repetitions within each delay. Under the true mean, $Z=2\sqrt N(X-H)$ has moment generating function bounded by that of a standard Gaussian vector in every direction, by [Hoeffding's lemma](https://doi.org/10.1080/01621459.1963.10500830). The projected five-vector $LZR^T v$ inherits this bound since $L$ has orthonormal rows and $R^T v$ has unit norm. For either flattened vector $B$ of dimension $a$, average $`\exp(\sqrt{s}\,g^T B)`$ over a fresh standard Gaussian $g$ and use the moment bound in the opposite order. For $`0<s<1`$ this gives

```math
\mathbb E e^{s\|B\|^2/2}\le(1-s)^{-a/2}.
```

Markov's inequality with $s=1-a/t$ yields

```math
\Pr(\|B\|^2\ge t)\le(t/a)^{a/2}\exp((a-t)/2),\qquad t>a .
```

See also [Hsu, Kakade and Zhang](https://www.cs.columbia.edu/~djhsu/papers/quadratic-ecp.pdf). A union bound over 39 delays gives risks below 0.000080 for $(72,152)$ and 0.005541 for $(5,32)$. The full region therefore has **at least 99.43% simultaneous coverage for this specified design**. No independence between delays is required here. This is a fixed-design calculation, with no adjustment for all potential contrast choices during development. It is neither a posterior probability for any model nor protection against correlated shots, drift or selection across other analyses.

## 3 · A numerical exclusion inside Lean

For a singular candidate, the second condition requires

```math
T=4N\,s_{\min}(LXR^T)^2\le32.
```

At 500 ns, $`32.28046<T\le32.28047`$. At 540 ns, $`27.98788<T\le27.98789`$. Only the first delay individually clears 32. The margin is small. A slight increase in uncertainty can change the single-delay finding.

Let $A=L_0 C R_0^T$, $M=N L_0 H R_0^T$, $D_L=\mathrm{diag}(6,6,6,6,1)$ and $D_R=\mathrm{diag}(2,2,2,2,4)$. Before row normalization of the contrasts, the test is equivalent to comparing the quadratic forms

```math
(Au)^T D_L(Au)>98304\,u^TD_Ru\qquad(u\ne0)
```

where $98304=32\cdot3N$. This follows from $L_0L_0^T=12 D_L^{-1}$ and $R_0R_0^T=D_R$. The minimizing direction for $M$ minimizes $(Mu)^TD_L(Mu)/(u^TD_Ru)$. The [proof](Minimum.lean) checks the strict inequality on all vectors by completing five squares with rational coefficients. It derives a contradiction from an admissible singular $M$. It also proves that an arbitrary four-variable affine representation is excluded, and that the [original law with identity weight two](../../R98/Bridge/README.md), normalized preparations, common later tests and **one arbitrary extra outer product** cannot pass. A nonlinearly coupled hidden variable escapes this particular restriction.

The [integer replay](check.py) reconstructs the literal matrix, checks all bounds by leading minors without numerical eigensolvers, and bounds tail probabilities by rational Taylor sums. Lean proves the deterministic implication conditional on the stated admissibility. Sampling, data provenance and the physical interpretation have separate arguments.

**An additional cross-delay test.** Under the stronger assumption of independence also across delays, the five-vectors for four successive settings concatenate to a 20-vector. If every underlying projected matrix in a window were singular, the sum of the four $T$ values would be bounded by its squared norm. The first four sum to more than **85.94969**. With threshold 85 and a union bound over all 36 four-delay windows, the probability of any such rejection of a true all-singular window is below $10^{-6}$. This test permits different null directions at every delay. It locates a failure somewhere in the window. It cannot by itself identify the particular time or the carrier of memory.

## 4 · One common readout over the entire table

Use a shared relation $w\cdot p=0$ among the six probabilities of each row. Take
$$
v=(0,-1,1,0,-1,1),\quad u=(1,0,0,1,-1,-1).
$$
The least-squares fit of $(v+h u)\cdot p$ to zero over the first four delays gives $h=3821/113623$. Rounding $1/h$ to 30 gives
$$
w=30v+u=(1,-30,30,1,-31,29).
$$
The family was suggested by inspecting the full table. For each of the 468 measured row vectors $x$, set $p=x-w(w\cdot x)/(w\cdot w)$. All 2,808 entries of the resulting table are between 0.0145 and 0.9910. At every delay the total scaled squared residual is below **17**. Both confidence conditions follow since the projections are contractions. Even $`4N\cdot39\|\overline{X-H}\|_F^2`$ is below 13. This last quantity would have a separate threshold 152 with failure risk below 0.000003 under cross-delay independence.

Store $1,p_0,p_1,p_2,p_3,p_5$. Recover the omitted entry as
$$
p_4=(p_0-30p_1+30p_2+p_3+29p_5)/31 .
$$
The allowed states are the convex slice of the probability cube obeying this relation. The tests give valid probabilities on that slice. This proves a six-coordinate common readout is sufficient within the region. The large signed coefficients would be unjustified as unconditional classical mixture weights. The construction permits a separate preparation per history and delay. It neither generates that preparation dynamically nor realizes the entire family with a single qutrit.

**A missing-column test.** For each of 420 rows outside the four-delay fit, use the other five observed entries to estimate the held-out XXX result and clip to the probability interval. RMS error is 0.0257668 with five clips. The symmetric relation $v$ gives 0.0278122 with sixteen clips. This uses other observations at the target delay. [Device](../Device/README.md) makes the stronger forecast from the early settings alone with wait time as a controlled input.

## 5 · Where this leaves the physical question

A common readout with freely changing preparations, a common six-coordinate preparation with scheduled tests, and separately fitted positive quantum models have different obligations. Only the first has been proved to fit all 39 tables under **one delay-independent set of effects** in this chapter. The [physical forecast](../Device/README.md) misses several rare outcomes. The [proposed route tag](../Construct/README.md) tests how the missing history could be encoded. Neither the retrospective fits nor a future rejection of one small model would select a universal law.
