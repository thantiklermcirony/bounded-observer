# From an internal test to an equation of motion

**Daniel John Murray · Bounded Observer · R339 · Scope, counterexamples and proposed falsification**

[Guide](README.md) · [Detector](Clicks.md) · [Ordered paths](Order.md) · [Theory-wide assessment](Overview.md)

## What can be deduced

The [founding theorem](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) fixes a finite matrix realization for specified return data. Here we additionally supply a common carrier dimension, physically available replicas, exchange projections, blank pointers, a time parameter and the indicated interactions. All claims below concern accessible matrices acting on the **entire tested carrier**.

Consider an affine Hermitian family $H(p)=H_0+\sum_i p_iH_i$ of three real controls, including all scalar offsets. Remove the normalized trace at each setting to obtain $K(p)$. Suppose the redundant double-event probability is zero at some strictly positive hold time for each setting in

```math
0,\quad e_i,\quad -e_i,\quad e_i+e_j\quad (1\le i<j\le3)
```

where both individual signs are tested for all three axes. These are ten settings. The times need not be equal or known. [Clicks](Clicks.md) gives a scalar centered square at each. The traceless part of $K(p)^2$ is a matrix polynomial of degree at most two. Its constant, pure linear, pure square and mixed coefficients are fixed by this list by taking sums and differences. Thus the square is scalar everywhere. Conversely this law forbids the event at all times at all settings. For homogeneous linear responses the three basis controls and their three pair sums suffice.

Write $K_i$ for the centered coefficients including $i=0$. Comparing coefficients yields

```math
\{K_i,K_j\}=2G_{ij}I,\qquad G_{ij}=\mathrm{Tr}(K_iK_j)/D.
```

This real Gram matrix is positive semidefinite. Positive rank, absolute scale and mass require further information. For example separate rate-calibrated [pointer averages](Static.md) can recover the squared gaps. If the control submatrix $g$ is positive definite, $b_i=G_{0i}$ and $m^2=G_{00}-b^t g^{-1}b$, then

$$
K(p)^2=[m^2+(p+g^{-1}b)^tg(p+g^{-1}b)]I .
$$

The trace part of $H$ remains invisible. For $m^2>0$, normalize $K$ at the minimum and orthogonalize the three slopes to obtain four anticommuting Hermitian involutions. The products of the first pair and last pair, each multiplied by $i$, commute and square to identity. Each member flips its own pair's sign and preserves the other. Their four joint sign spaces therefore have equal dimension. Transporting a basis across the flips gives the four-component Dirac algebra up to multiplicity. There is no assumption of a metric for the control coordinates. Their linear structure and meaning as physical momenta would still be supplied.

At zero mass the three active axes admit opposite orientations with the same metric. The [ordered-path experiment](Order.md) measures the missing distinction. The [cross comparison](Window.md) asks whether different carriers have the same quadratic response. These require more physical access than testing one family in isolation.

## A bound that does not need a frequency ceiling can still need a clock

If all that is asked is whether a particular probability is exactly zero, two irrationally related couplings per comparison suffice at any positive time in the ideal mathematical model. No experiment measures an exact zero. A confidence bound needs a prepared state, an error model and a lower bound on how long the signal was able to act. In particular an arbitrarily slow mismatch can look like a pass. A finite instrument can state its tolerance. It cannot certify universal equality without physical input.

## What we can already rule out as an argument for universality

1. **An operating apparatus selects equal speeds.** For any positive $v$ take $H_v(p)=\mathrm{diag}(p\cdot\sigma,v p\cdot\sigma)$. The identical construction works when $v=1$ and when $v=1/2$. In the first case it stays silent. In the second it can produce a reliable record of the failure. Ability to make a comparison does not guarantee agreement.
2. **Identical local passes imply one metric.** Two species with $H_A=p\cdot\sigma$ and $H_B=2p\cdot\sigma$ separately pass every direction and have different quadratic forms. If the B coupling is unknowingly half as strong as A, even a cross comparison of effective rates will agree. Independent relative calibration, or a derived microscopic equality of couplings, is indispensable.
3. **Single-direction spectroscopy selects a common protected factor.** The three matrices $X\otimes I,Y\otimes I,Z\otimes J$ with $J=I$ or $J=Z$ give identical spectra for every real combination. Their ordered signals differ. Resolving this ambiguity requires coherently comparing different orders.
4. **Ten controls determine any dynamics.** A term $p_1(p_1^2-1)B$ vanishes throughout the design. A nonscalar choice of $B$ can break the law elsewhere. A physical range or functional-form restriction still matters.
5. **A stable answer is a permanent answer.** The register in [Window](Window.md) has an explicit late recurrence. A stable result for a finite interval and a record kept for future observers are distinct tasks.

## A prospective experiment that could fail

Use four addressable four-level carriers. Fix the two pointer couplings and validate the alternating input by exchanges on independent matched preparations. Compare blinded generators with spectra $`\{-1,-1,1,1\}`$ and $`\{-1,-1/2,1/2,1\}`$ after random common basis changes and common offsets. Fix $gt=0.35$ and use the two ordinary pointers. The ideal double probabilities are zero and about 0.005077. With ideal preparation 905 independent launches suffice for at least a 99% chance of seeing a double in the second case. This count is **not** a powered comparison in the presence of false events. In particular the specified unfiltered product control in [device.py](device.py) gives about 0.01220 even on the balanced generator.

Before collecting data, specify simultaneous bounds on input leakage, generator mismatch, detector errors and timing, include every failed preparation in resource accounting and choose a decision rule appropriate to those bounds. If the error intervals overlap, report the comparison as unresolved. A result outside the allowed interval would challenge the apparatus model and its assumptions jointly.

An engineered implementation would be an experimental test of the calculation within ordinary quantum mechanics. A physical claim about our universe additionally needs a proposed naturally occurring carrier, justified controls and a reason for the signal to obey this law across fields. The present construction supplies none of those facts by itself.
