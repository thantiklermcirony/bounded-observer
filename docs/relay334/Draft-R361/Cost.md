[R361 review draft](README.md) · [Reading guide](../README.md) · [Archived source](../../../papers/relay-2026-12-29/Draft-R361/Cost.md) · [Lean index](../../../proofs/relay334.md) · [Rebuild](../build.py)

# Can small contacts accumulate into a convincing record?

**R361 · Repeated launches with quantum memory · Conditional bound**

[Trial](Trial.md) · [Lean induction](../../../papers/relay-2026-12-29/Draft-R361/Weighted.lean) · [Log](../../../papers/relay-2026-12-29/Draft-R361/Weighted-log.txt) · [Calculations](../../../papers/relay-2026-12-29/Draft-R361/cost.py) · [Output](../../../papers/relay-2026-12-29/Draft-R361/cost.txt) · [Simultaneous questions](Many.md)

A device that remembers earlier launches could save entanglement for later. Requiring it to start separable at every launch would assume this issue away. We can instead start it separable **once**, permit quantum preparation between launches and bound what a small total budget could achieve.

## The result

Use the [same score and threshold](Trial.md). Before each launch allow joint unitary preparation, possibly determined by previous classical records. Charge

```math
B=\sum_\text{preparations}\int\sum_j \sqrt{R_j(t)}\|J_j(t)\|_\mathrm{op}\,dt/\hbar
```

where $J_j$ are the crossing terms and $R_j$ their operator Schmidt ranks. A single term equal to the total interaction is also allowed at **its own** rank. Keep the split fixed, with all quantum environments accounted for. Start from a mixture of products. Free local unitaries, local blank registers, and exchanges of classical records between launches are allowed. Each launch after preparation uses local instruments with no communication until both records are fixed. All launches count. The physical promise below is essential.

For every permitted protocol of this form, with $E$ the event of a valid rejection score,

$$
\mathbb E[1_E e^{-2B}]\le (1-171/51200)^{48000}/(7/8)^{1128}<0.000048.
$$

Consequently $\Pr(E\ \text{and}\ B\le3.45)<0.048$. This covers adaptive budgets and persistent quantum memory. Under the hypothesis that the **total** budget is at most 3.45 on every path, reaching the threshold rejects that hypothesis at a level below 4.8 percent. At zero budget the bound is below 48 per million. This does not estimate the energy used in a particular run, infer a posterior probability or prove that some unnoticed message was absent. It is a prospective confidence statement with a fixed stopping rule.

## One stronger physical promise

At every history the **same** post-preparation instrument, tested on **any** product input in the permitted local support spaces, must satisfy the conditional product score bound $\mathbb E X\ge171/6400$. The two supports must contain the Schmidt vectors of every allowed incoming state. It suffices to reserve fresh, inaccessible mode controls and implement the [path comparison](Path.md) for every product input, or to meet the stated 95 percent mixture promise uniformly. Fault branches must also be local instruments after separation. The [selector construction](Support.md) gives one way of supplying the controls on a restricted subspace.

An average calibration on the actual entangled input does not certify this condition. A bound on the energy of the actual control alone need not hold for all the Schmidt vectors. Coupling the labs while generating or answering the questions also falls outside this proof. This is a different issue from allowing such coupling **between** launches.

## Preparation and memory

Refine local outcomes to individual Kraus operators. Track one pure branch at a time, retaining local purifications, and recover coarse records by summation. For a possibly unnormalized vector $\psi$ let $\nu(\psi)$ be the sum of its Schmidt coefficients, the trace norm of its coefficient matrix. For normalized vectors the memory potential $a=\nu(\psi)^2$ is at least one.

If $J$ has operator Schmidt rank $R$, then $J$ applied to a unit product has Schmidt rank at most $R$ and norm at most $`\|J\|`$. Cauchy–Schwarz, Schmidt expansion and the triangle inequality imply $`\nu(J\psi)\le\sqrt R\|J\|\nu(\psi)`$. In the interaction picture local factors preserve both ranks and norms. Integrating the differential inequality gives $\nu(\psi_{\rm prepared})\le e^b\nu(\psi)$ at charge $b$. This loose rate is useful because the squared potential also controls the local trial.

## Spending the memory

Write $K_i$ for the product Kraus operators of the launch, including the outcome refinement, and $X_i$ for the score. With $z=7/8$ and $m=1-171/51200$, every normalized product $\phi$ in the prescribed spaces satisfies

```math
\sum_i z^{X_i}\nu(K_i\phi)^2
=\sum_i z^{X_i}\|K_i\phi\|^2\le m.
```

The equality holds because a product stays product on each refined branch. The inequality is the chord estimate in [Trial](../../../papers/relay-2026-12-29/Draft-R361/Trial.lean). For the Schmidt expansion $\sum_j s_j\phi_j$ of the prepared state, triangle inequality followed by the Euclidean triangle inequality on the list of outcomes gives

```math
\left(\sum_i z^{X_i}\nu(K_i\psi_{\rm prepared})^2\right)^{1/2}
\le \sum_j s_j\left(\sum_i z^{X_i}\nu(K_i\phi_j)^2\right)^{1/2}
\le \sqrt m\,\nu(\psi_{\rm prepared}).
```

Since the unnormalized square on branch $i$ is its probability $p_i$ times the next normalized potential $a_i$, the **node bound** is

$$
\sum_i p_i e^{-2b}z^{X_i}a_i\le m a.
$$

Zero-probability branches may be omitted. Local operations with classical messages between launches give the same estimate with $z^{X_i}=m=1$ for that separate stage. They may be folded into the outcome tree, as may several preparation segments with branch-dependent charges. A conditional product start has potential one. An initial pure entangled resource would instead multiply the bound by its initial potential.

Iterating and using $a_{\rm final}\ge1$ gives the result. On a successful path $z^{\sum X_i}\ge z^{1128}$. At $B\le3.45$, $e^{2B}<1000$ by the [rational calculation](../../../papers/relay-2026-12-29/Draft-R361/cost.py). The [Lean file](../../../papers/relay-2026-12-29/Draft-R361/Weighted.lean) verifies the discounted finite-tree argument and the numerical probability implication **assuming** the node and event-weight inequalities. The Hamiltonian and instrument reduction above is a written proof.

An equivalent perspective is that no reservoir of correlation is free if it had to be prepared after the initial split. This sharpens the interpretation of a test. It leaves open the origin of the split, the protected input supply and the law restricting crossing Hamiltonians. See also the wider treatment of [spectral entangling strength](https://arxiv.org/abs/2509.12014).
