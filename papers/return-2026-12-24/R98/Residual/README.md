# How much history must a prediction carry?

[Map](../README.md) · [Source and license](../Hardware/README.md) · [Exact 500 ns certificate](../Certificate/README.md) · [Replay](check.py) · [All delays](results.txt)

**Data result.** At the ten sampled delays from 500 to 860 ns, the outcome tables in this experiment are inconsistent with a fixed, normalized linear description using four coordinates. At 500 ns, even the best such description has root-mean-square error at least **6.361 percentage points** in the underlying 72 final probabilities, under the simultaneous confidence calculation below. This is a retrospective analysis. It assumes independent shots within each delay. It does not identify a new particle, the dimension of space or the precise physical carrier of the extra information.

The experiment, data and original discovery of short-delay memory effects belong to [Rudinger and colleagues](https://arxiv.org/pdf/2103.03008#page=4). They attributed the excess errors primarily to residual readout-cavity photons and studied time-dependent phase shifts. We ask a different quantitative question of [their published counts](https://doi.org/10.5281/zenodo.5146074). How well could **any** normalized four-coordinate linear description reproduce a designated table of future tests, allowing the inner workings to be chosen freely?

## 1 · A cut between past and future

For one delay take one of six preparation histories, followed by either the idle insertion Gi or the measurement Iz. Sum over the intermediate classical result. Stop the description at that cut. Apply one of six suffixes and read the probability of final zero. The common ordered list before and after is the empty sequence, X, Y, XX, XXX, YYY, where X and Y denote the file's Gx and Gy gates. This gives a $12\times6$ table, each entry estimated from $N=1024$ shots. Gi and Iz are the two insertion tables with all 36 entries distinct within each and 72 jointly distinct circuits. This choice avoids duplicated observations inside the noise argument. The code uses the common [data reader](../Hardware/check.py).

Let $Y$ be the unknown mean table and $X$ the empirical table. A fixed qubit state at the cut has trace one and three free real coordinates. Each suffix with a fixed final detector gives a linear functional of the state. Thus all twelve rows must lie in one affine subspace of dimension at most three. This also holds for general normalized four-coordinate linear models, even if none of the fitted states and effects is physically allowed. Neither invertibility nor a Markovian model for the earlier history is required. The common test following the cut is essential.

Write $P=I-\mathbf1\mathbf1^T/12$. The smallest possible squared discrepancy from an affine three-plane is

```math
D(X)^2=\min_{Q}\|PXQ\|_F^2=\sum_{i=4}^6\sigma_i(PX)^2,
```

where $Q$ runs over rank-three orthogonal projections of the six test coordinates, and singular values are in decreasing order. The optimal plane goes through the mean. In an eigenbasis of $X^TPX$ the trace against $Q$ weights each eigenvalue between zero and one with total three, giving the stated minimum. The root-mean-square discrepancy is $D/\sqrt{72}$. Here the squared distances have a specified operational meaning. Each distinct circuit's probability error has equal weight.

## 2 · Finite shot bound

Fix the projector $`Q_*`$ that minimizes the **population** residual for $Y$, using any fixed convention for ties. It is independent of the sample. Under independent bounded shots, the entries of $Z=2\sqrt N(X-Y)$ obey

```math
\mathbb E\exp(\langle v,Z\rangle)\le\exp(\|v\|_F^2/2).
```

This follows from the [bounded-variable exponential inequality](https://doi.org/10.1080/01621459.1963.10500830) applied to each shot. The projection $`Z\mapsto PZQ_*`$ has rank $r=11\cdot3=33$. For $0<\lambda<1$, use an independent standard Gaussian vector $g$ on its range. Integrate first over $g$ and then reverse the order to obtain

```math
\mathbb E e^{\lambda\|PZQ_*\|_F^2/2}
=\mathbb E e^{\sqrt\lambda\langle g,Z\rangle}
\le\mathbb E e^{\lambda\|g\|^2/2}=(1-\lambda)^{-r/2}.
```

This Gaussian is an integration variable. No Gaussian approximation of the counts is used. Choosing $\lambda=1-r/84$ and applying Markov's inequality bounds the chance that the squared norm exceeds 84 by $(84/r)^{r/2}e^{(r-84)/2}$. The sum of these bounds over 39 delays is under 0.002. Dependence **between** delays is allowed.

By minimality at $X$ and the triangle inequality,

```math
2\sqrt N D(X)\le 2\sqrt N\|PXQ_*\|_F
\le 2\sqrt N D(Y)+\|PZQ_*\|_F .
```

Thus with at least 99.8% simultaneous coverage for this family of 39 tables, every fitted model in the specified class obeys

```math
\mathrm{RMS}_{\rm true}\ge \frac{D(Y)}{\sqrt{72}}
\ge\frac{(\sqrt{T}-\sqrt{84})_+}{2\sqrt{72 N}},\qquad T=4ND(X)^2 .
```

There is no search over noise-dependent projectors in the tail probability. Coverage concerns this table design and its 39 delays. It is not a global error rate for every exploratory analysis in the programme. A sequence of pulses within a shot can retain memory while separate repetitions remain independent. Slow drift or dependence across shots can invalidate this calibration.

## 3 · Results and limits

| Delay, ns | $T$ rounded | Lower bound on RMS, percentage points |
|---:|---:|---:|
| 500 | 1910.72 | 6.361 |
| 620 | 1005.29 | 4.150 |
| 700 | 504.33 | 2.447 |
| 780 | 225.61 | 1.078 |
| 860 | 104.06 | 0.190 |
| 900 | 70.49 | 0 |
| 2020 | 24.48 | 0 |

The [replay](results.txt) gives all delays. The first ten require at least five linear coordinates counting the normalization coordinate, or a failure of the common-readout assumptions. A hidden dependence of the later tests on the earlier pulse history suffices to cause failure. There is no claim that five coordinates suffice, that these are independent spatial dimensions or that 860 ns is a universal transition. The test loses sensitivity thereafter.

For exact checking, write the integer matrix of final-zero counts as $C$. Then $4NX^TPX=4C^T(12I-\mathbf1\mathbf1^T)C/(12N)$. Floating-point eigenvalues only suggest rational cuts. Signed integer elimination counts negative pivots of the shifted symmetric matrix using exact leading minors. No zero pivots are accepted. This certifies brackets on the three smallest eigenvalues. Their sum and a rational upper bound on the tail probability give the reported downward-rounded floors by integer comparisons.

The [alternative interval test](../Hardware/README.md) includes a weaker result under cross-circuit dependence. The [Lean certificate](../Certificate/README.md) separately rules out a normalized qubit fit in an explicit box. [Memory](../Memory/README.md) asks whether keeping a little of the earlier history improves a prediction outside the fitted delays.
