# Can a local change imitate a global shift?

**Daniel John Murray · The Bounded Observer · 26 December 2026 · [R192 guide](README.md)**

The [published restart study](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/relay-2026-12-25/Inside-R191) lets every finite Hermitian clock through. A stationary perturbation experiment needs something else. **Which changes to the clock can actually be made by a physical source?**

Suppose the source changes a Hamiltonian $X$ into $X-sB$, with a scalar strength $s$ and an unknown Hermitian profile $B$ held fixed. The intended effect is the uniform shift $X-sI$. We have to check the profile. We cannot obtain that check merely by calling the control an energy dial.

## A direct test of two gravitational clock prescriptions

[Five settings, one mean energy](Gravity.md) compares the two homogeneous laws of R186 on the same entangled input with a degenerate reference. For a positive affine matter operator and a nonzero trace-balanced change, a particular fourth difference of the phase-free return variance is exactly zero in the common-rate model and strictly positive in the reduced square-root model. This includes changes that do not commute with the baseline. The proof uses a positive integral of squared matrices.

In the simplest two-state version, a pulse lasting a fixed duration gives another test. The common-rate law predicts a doubling identity. At one chosen timing, the reduced branch gives about 1.82% and 99.24% for two load strengths. The first rule gives zero for both at that timing. A nonlinear source and different timing can imitate the stronger result. The models, load calibration and joint preparation are all supplied. These are predictions for a proposed comparison, with no evidence yet that a physical device realizes those assumptions.

## Three results to try to break

1. [The exact alias](Quiet.md). A rank-one source on a two-state record can pass every comparison at integer ticks, even though it acts directly on only one of the two basis states. A bound on how much the **unloaded** clock changes between ticks provides an independent obstruction. In the specified two-state model, if the unloaded mean survival loss is at most one percent, the local source must give a dark probability above 47% at the chosen phase, against zero for the global shift. The timing and source assumptions matter.
2. [Reverse the load](Signed.md). With a bound on the source strength, two exact comparisons at one tick can force the physical profile to be uniform with no upper bound on the clock spectrum. With unbounded Hermitian profiles, three suitably chosen exact amplitudes suffice. Two can fail. Arbitrarily accurate finite-precision misidentification is still possible in the absence of an additional resource bound.
3. [Check for hidden alternatives](Purity.md). A candidate endpoint test uses two-copy overlaps of $n+1$ inputs. If the operation is a stationary continuous quantum dynamical semigroup on a specified finite record, one ideal duration can constrain a whole trajectory. Hidden memory can invalidate the inference. The quantitative argument includes an explicit second check against near-erasure.

[SignedSource.lean](SignedSource.lean) and [twelve dependency reports](SignedSource-log.txt) check the moment cancellation, exact matrix conclusion and scalar error implications. They prove that two paired levels must agree when their difference is an integer multiple of the period and its magnitude is strictly smaller than one period. The derivation of the matched blocks and displacement bounds, time sampling, and channel proof are on paper. Three further statements verify cancellation of a quadratic fourth difference, the scalar reciprocal identity inside the integral and a numerical implication for two supplied probability bounds. The operator integral proof, spectral calculation of those probabilities and the gravitational model are on paper. The compiler uses the same pinned project as R191. [quiet.py](quiet.py) checks 10,000 qubit evolutions and 6,000 cases of the exact alias. [signed.py](signed.py) builds 6,441 two-setting aliases with exact Gram constraints. [moments.py](moments.py) tests 10,000 two-state examples with bounded input errors in the moment estimates. These are synthetic calculations. In the worked comparison, X is the first Pauli matrix. With the imposed fourth-moment limits, step 1/8 and unit load, the uniform control gives an upper bound below 0.002 on the squared profile discrepancy. The half-record control gives a lower bound above 0.994. [See the calculation output](moments.txt).

## An independent route with a known energy moment

The signed-load proof reduces to an identity with $D=B-I$, the compensated Hamiltonians $Y_\pm=X\pm sD$ and normalized squared matrix norm $m(Y)=\mathrm{tr}(Y^\dagger Y)/n$.

$$
 \tfrac12(m(Y_+)+m(Y_-))-m(X)=s^2 m(D) .
$$

A clock can in principle measure this moment without identifying all levels. If the interferometer supplies $`C_Y(t)=\Re\mathrm{tr}\,e^{-itY}/n`$ in a common energy reference then $m(Y)=-C_Y''(0)$. No commutativity is needed. With $q_Y=2(1-C_Y(t))/t^2$,

$$
 0\le m(Y)-q_Y\le t^2\mathrm{tr}(Y^4)/(12n).
$$

This follows by applying the second-order cosine bounds with fourth-order remainder to each eigenvalue. A **one-sided** exclusion of a proposed highly nonuniform source needs upper bounds on the two *loaded* fourth moments but no such bound on the baseline. In fact if $|q_Y-\widehat q_Y|\le e_Y$ and $\mathrm{tr}(Y_\pm^4)/n\le M_\pm$,

$$
 s^2m(D)\le
 \frac{\widehat q_++\widehat q_-}{2}-\widehat q_X
 +\frac{e_++e_-}{2}+e_X + \frac{t^2}{24}(M_++M_-).
$$

For rank at most $r$, $m(B-I)\ge1-r/n$ from the kernel alone. For the reverse task of rejecting a uniform source by a lower bound, only the *baseline* fourth moment is needed. The large energy cost of estimating the short-time derivatives is explicit. A measurement error of size $\epsilon$ on $C$ contributes $2\epsilon/t^2$ to $e_Y$.

A second route uses the positive reference-free statistic $`|\mathrm{tr}\,e^{-itY}/n|^2`$. This is the cosine average over all pairwise level differences. The corresponding moment is twice the level variance. The same signed combination isolates twice the variance of the source profile times $s^2$. A uniform source of **any** strength has zero variance. Determining which scalar it was requires a phase reference. If the normalization $`\mathrm{tr}\,B/n=1`$ is independently known, a rank-$`r`$ profile has variance at least $n/r-1$ by Cauchy–Schwarz.

## Context and next checks

There are important precedents. [Mayer and Knill](https://arxiv.org/abs/1805.04491) use simplex inputs in process-fidelity bounds for comparison to a target operation. [Wallman and colleagues](https://arxiv.org/abs/1503.07865) relate purity change to the unitarity of quantum noise. Those ingredients have prior art. Evaluate separately the two aggregate observables for **unknown** coherent evolution, the all-duration assertion, the folded spectral argument, and the independently measured idle bound. No novelty claim is made.

The central missing step remains a derivation of the actual generator and allowed source couplings from the physical conditions of a common clock and record. These notes identify ways of testing those assumptions. They do not yet derive them. This source study reports no physical experiment. See also [frame comparisons](Unknown.md), which restrict a different class of free generators.
