[R361 review draft](README.md) · [Reading guide](../README.md) · [Archived source](../../../papers/relay-2026-12-29/Draft-R361/Leak.md) · [Lean index](../../../proofs/relay334.md) · [Rebuild](../build.py)

# How much contact could the clocks have missed?

**R361 · A second action bound from a local projection**

[Two modes](ContactClock.md) · [Three modes](Path.md) · [Preparation cost](../../../papers/relay-2026-12-29/Inside-R360/Seed.md)

Suppose the readers' initial state is a mixture of products. Charge all subsequent interaction through the completion of question generation at most $\alpha$ in each classical branch. After that stage allow an additional interaction of at most $\beta$. Here both budgets use the integrated norm of cross terms divided by $\hbar$. We require the audit and play ensembles before answering to have the same coherent description from Path. Measurements and all motion after separation, apart from the residual allowance, are local. Record the questions in their prescribed basis with no hidden access to a second basis. Keep the original question values protected when allowing residual contact. No assertion about natural clocks is implicit.

For the path representation the pre-answer state in a purified branch can be written with a left and right question label. The endpoint-dependent phase of [Path](Path.md) is a local convention. Rephasing must take place before using the extra contact, or be absorbed by conjugating that operation. The original play probabilities are unchanged by the convention when the labels are treated as records. In the single-qubit version simply use the question qubits.

Write $D=\delta_L+\delta_R$ for the two path defects, equivalently the sum of the two probabilities of a minus in the complementary basis. They refer to the common state prior to the residual interaction. Assume $D<1$. Put

```math
p_0=1-D,\qquad e_0=\min\{1/2,\sin^2(\min(\alpha,\pi/4))/p_0\},
\qquad w_0=\frac12+\frac14\sqrt{1+4e_0(1-e_0)} .
```

The raw win probability obeys

```math
\boxed{W\le \cos^2\!\left(\max\{0,\arccos\sqrt{w_0}-\arcsin\sqrt D-\beta\}\right)}.
```

The bound applies within each branch if the inputs are fixed and also with $D$ averaged over a shared classical past, as shown next.

## Projection and conditioning

Project both questions onto the plus direction in their respective complementary bases. The joint probability $p$ is at least $1-D$ by the union bound. In the projected comparison the two settings are now fair and independent of the remaining state when read. The projection is only a proof device. It would be incorrect to keep only favourable experimental trials.

In a purified branch let $M$ be the coefficient matrix across the cut. If $\alpha\le\pi/4$, the product-overlap argument gives squared distance at most $\sin^2\alpha$ in Frobenius norm to the best unnormalized rank-one approximation. Projecting both sides of $M$ cannot increase that squared error, since the approximant still has rank at most one and both projections are contractions. Thus, for branch success weight $p_j$ and largest normalized squared Schmidt amplitude $s_j$ after projection,

$$p_j(1-s_j)\le \sin^2\alpha.$$

Zero weights are omitted. The projected mixture reweights each initial branch by $p_j/p$. Consequently the weighted mean of $\min(1/2,1-s_j)$ is at most $e_0$. At larger $\alpha$ this follows immediately from the cap. For each projected branch use the two-observable block bound in [R360](../../../papers/relay-2026-12-29/Inside-R360/Seed.md) with the actual largest coefficient, using the usual quantum ceiling if it is below $1/2$ in squared magnitude. Concavity and monotonicity of the displayed function of $e_0$ give projected success at most $w_0$ in the absence of residual contact. This projection penalty is necessary because a selected subensemble can be more entangled than the source.

## Returning to the actual experiment

Purify the classical mixture with orthogonal labels retained outside the response operation. The actual pre-answer vector and its normalized projection have overlap $\sqrt p$. Their angle is at most $\arcsin\sqrt D$. The extra interaction increases the comparison angle by at most $\beta$. Measuring the win event can only reduce the statistical angle, giving the claimed bound. Its assumptions permit no accessible free entanglement in an omitted environment. A residual interaction present **during the calibration itself** needs a separate allowance.

## How to read it

At a perfect audit and exact isolation this reduces to the sharp late price of R360. At zero prior action the separate [exact curve](Frontier.md) is stronger. For intermediate values the bound is sufficient. It does not demonstrate simultaneous attainment.

The [numeric comparison](../../../papers/relay-2026-12-29/Draft-R361/leak.py) gives illustrative lower limits for the initial action at the ideal win rate and compares with the additive estimate in [ContactClock](ContactClock.md). The budgets must describe the same physical split, including any relays. A compulsory timing error or accessible common record cannot be deleted for convenience.
