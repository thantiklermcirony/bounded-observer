# R504 · When a record can check the world that produced it

**Daniel John Murray · 31 December 2026 · Ongoing research**

[Study guide](Draft-R504/README.md) · [Central proof](Draft-R504/Keeper.md) · [Formal limits](Draft-R504/Kernels.md) · [Reproduction](R504-replay.txt)

A machine gives two people the same bit. They compare it as often as they like and never disagree. Is that enough to establish what happened?

Consider two devices. One lets the two people bring their records back together and undo the copy. The other quietly left another copy somewhere they cannot reach. They behave identically on ordinary classical bit tests. Offer them a different input, one for which the relative sign matters, and the difference can become total.

## What we can now prove

In a specified finite real quantum model, two checks on the copying device bound the strength of a reference the observers can make. With 90% correct copies, an 80% chance of recovering a second kind of input still permits a useless reference. At 82.5% recovery, an explicit preparation guarantees strength at least 0.25. These are exact thresholds for the stated two-input guarantee, not trial estimates.

An ideal reversible copier can both create the reference and help read it. Three local binary readings identify a turn whose square is minus the identity. Comparing two independent reference pairs then tests which operations preserve this structure. If each side separately preserves it, the allowed operations have a complex description. Within either fixed relative orientation the whole generated system can be reconstructed from the protected local comparisons.

For reversible continuous motion, the [same operation converts the generator of motion into a symmetric observable](Draft-R504/Keeper.md#5-from-the-protected-reference-to-a-law-of-motion), giving Schrödinger form in the chosen time units. Many different laws pass. Which motion occurs in nature remains a separate question.

## What real records let us infer

![Delft observations and the permitted intervals from two settings](Draft-R504/Delft.svg)

We reanalysed the [public Delft network data](https://data.4tu.nl/articles/_/13600589/3). On the two direct links, keeping every outcome frequency from two measurement settings narrowed the permitted range of a third correlation by **19.8% to 31.6%** across the four groups. After entanglement swapping, the corresponding gains were below 2%. The measured third-axis values fall inside all the derived ranges, including the pooled group.

The [calculation](Draft-R504/Delft.md) is retrospective. Those ranges assume the reported central estimates and common calibrated qubit axes. They are not sampling confidence intervals. This checks an information limit shared with ordinary quantum mechanics. The source experiment did not test our proposed dynamical mechanism.

## Three safeguards that changed the answer

| Observation | What can escape it | How the calculation addresses it |
|---|---|---|
| A reference comes back looking fresh | The old answer can still be correlated with a hidden label | [Keep the label in the audit, or compare a later related task](Draft-R504/Reuse.md) |
| Eight observers each report 90% accuracy | They may have inherited the very same error | [Condition on previous reports and track actual access](Draft-R504/Fragments.md) |
| A clock checks many times | A fast reversal can occur between visits | [Random waits and a separate check for reset drift](Draft-R504/Motion.md) |

## A direct test that could fail

Choose one challenge time $s$ between zero and $T$ before seeing any outcomes. Use the [signed comparison](Draft-R504/Keeper.md#3-read-the-effect-of-an-operation-using-two-fresh-copies) in three groups, with the same preparation in all of them. Record the mean with no operation $M_0$, the mean at the challenge time $M_s$, and the mean $\bar M$ after [two independent exponential waits](Draft-R504/Motion.md#2-the-optimal-ratio-with-a-stationary-reset) of mean $T/2$ each. The last inspection can come after $T$. Keep every trial and specify in advance how to deal with any apparatus failure. Unmodelled losses invalidate the comparison.

The stationary model requires
$$
2\bar M - M_0 - M_s \le 0 .
$$
Indeed, $M_0-M_s=t^2 D(s)$ and $M_0-\bar M=t^2\mathbb E D(U)$, with $t$ the common reference strength. The optimal timing inequality gives the result directly. Neither the sign nor the size of $t$ has to be fitted. A vanishing reference leaves the test without power. Independent calibration of a usable reference is important.

For example, take 150,000 random-wait trials, 75,000 idle and 75,000 challenge trials. Under independent repetitions with scores in $[-1,1]$, the one-sided 5% rejection threshold for the observed combination is **0.01788**. For group sizes $n_i$ and weights $w=(2,-1,-1)$, [Hoeffding's inequality](Draft-R504/Motion.md#5-finite-data) gives a tail bound $\exp[-h^2/(2\sum_i w_i^2/n_i)]$ at excess $h>0$. Allocating trials in proportion to $|w_i|$ minimizes the sum at fixed total $N$ by Cauchy–Schwarz, giving $h=\sqrt{32\log(20)/N}$. The threshold is rounded upward. Choosing the challenge after inspecting the data, repeated testing or shared errors requires a different analysis.

This proposed test has not been run. An excess challenges the assumptions together, including the timer, reset, source independence and dynamical model. Passing one challenge does not establish the law at all times.

## What remains to be established

The derivation begins with a real linear description of operations, a split between laboratories, trusted sharp controls, access to independent fresh trials and a way to distribute pairs. The timing argument additionally assumes continuous time-homogeneous dynamics and a specified timer law. No spatial dimension, preferred spatial metric or external observer enters the central algebra. Real numbers, an ordering of interventions, control over the apparatus and a rule assigning probabilities already do.

The next test is whether the *same* finite apparatus can prepare independent blanks, distribute the reference, keep a readable record and renew the conditions for its next observation, with all leftover memory and costs included. The mathematical alternative is real. A machine can imitate the required statistics using a persistent unreported variable. The question is what future observation could tell those implementations apart.

The programme remains open on a universal dynamics, the selection of matter and constants, cosmology, the origin of living observers and subjective experience. The 24 machine-checked statements settle specified algebraic deductions. None certify a unique theory of nature.
