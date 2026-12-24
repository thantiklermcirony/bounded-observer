[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R102/Test.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Can paper notes imitate a quantum clock?

[R102 theorem](README.md) · [Calculations](../../../papers/observation-2026-12-24/Inside-R102/check.py) · [Output](../../../papers/observation-2026-12-24/Inside-R102/results.txt)

**Status.** Proposed test. No new measurements. The task assumes trusted preparations, independent trials through the same fixed channel and no side path from the source to the receiver. The preparation must have no distinguishing label in auxiliary degrees of freedom. The classical device is allowed an arbitrary quantum measurement at input, randomized output decisions, shared classical randomness independent of the input and unlimited classical storage. No shared entanglement or surviving quantum signal may bypass storage.

## A sharp boundary for classical storage

The phase ensemble and labels are those in [the theorem](README.md). If the largest probability of a wrong binary answer on any basis input is at most $\epsilon\le1/2$, the best classical timing score is

$$
S_{\rm cl}=s-c_0(1-2\sqrt{\epsilon(1-\epsilon)}).
$$

**Upper bound.** Any classical record can include, in advance, the random answers to both possible questions. Thus it gives a joint positive operator measure for the binary answer $b$ and phase estimate. Let $p_j$ be the probability of answering yes on input $j$. Positivity bounds every adjacent matrix element of a measurement effect by the geometric mean of the two diagonal entries. Multiply by its phase of unit modulus, sum within each binary outcome and apply Cauchy–Schwarz. The timing score is at most

$$
\sum_{j=0}^{d-2} c_j\left(\sqrt{p_jp_{j+1}}+\sqrt{(1-p_j)(1-p_{j+1})}\right).
$$

Every bracket is at most one. On the first edge $p_0\ge1-\epsilon$ and $p_1\le\epsilon$. For two probabilities $p,q$, squaring their bracket gives at most $1-(p-q)^2$. To see it, use the determinant and dot product of the unit vectors of square roots. The difference $p-q$ is their determinant times $\sqrt{p(1-q)}+\sqrt{q(1-p)}$, with the latter at most one. Thus the first bracket is at most $2\sqrt{\epsilon(1-\epsilon)}$.

**Attainment.** Take $p_0=1-\epsilon$ and all remaining $p_j=\epsilon$. Use the positive square roots of the diagonal effects with probabilities $p$ and $1-p$. Immediately measure each output in the Fourier basis, keeping both outcomes only as classical notes. Concretely with $D=\mathrm{diag}(p)$ and Fourier projectors $F_l$, the joint effects are $\sqrt D F_l\sqrt D$ and $\sqrt{I-D}F_l\sqrt{I-D}$. They sum to the identity. With the phase labels oriented to match the encoding, every adjacent contribution reaches the bound. For subsequent edges the probability vectors coincide. One can destroy the input before learning which score will be used.

| Maximum binary error on each level | Highest mean cosine from classical notes |
|---:|---:|
| 0 | 0.814705700 |
| 0.01 | 0.834792647 |
| 0.05 | 0.858704734 |
| 0.10 | 0.875270125 |
| 0.50 | 0.915646408 |

## A fixed experiment for the R101 reader

Take levels $0,\ldots,7$ representing rest frequencies $2,\ldots,9$. The common shift contributes a global phase. Use weights

$$
w=(884,3094,4760,4250,2380,833,168,15)/16384.
$$

1. Freeze the preparation, memory, readout, trial count and decision rule before acquisition. Randomly interleave the trials. The apparatus during storage must have no access to the trial schedule or question except through the quantum input. Count losses. A missing binary answer is an error and a missing angle scores −1.
2. On 5,000 trials draw one of nine equally spaced phases independently and uniformly. Reveal the request for an angle only after storage. Score the cosine of the difference. Withhold the actual answer.
3. Use 600 trials of each of the eight basis states. After storage request the binary answer “Was this level zero?” Keep the actual level hidden.
4. Require **zero errors** across the 4,800 binary trials and **mean cosine at least 0.875** on the other 5,000. Both are necessary for this decision rule.

For a level with more than 1% true error the probability of zero observed errors is at most $0.99^{600}$. A union bound over eight levels costs at most 0.019241. For independent cosines in $[-1,1]$, the one-sided Hoeffding allowance at tail probability 0.025 is $\sqrt{2\log(40)/5000}=0.038413$ rounded upward. A sample mean of 0.875 therefore leaves a lower bound above 0.83658, exceeding 0.834793. The combined false rejection probability for a classical memory under these assumptions is at most **0.044241**. No look-ahead or selection among devices is covered.

A pass excludes the specified classical intermediate memory. It cannot establish eight-dimensional recovery at that precision. A failure is inconclusive about quantumness. Imperfect state calibration, persistent memory across trials, leakage of the setting or losses selected out of the sample would require a different analysis. In particular the zero-error requirement makes this a demanding first screen.
