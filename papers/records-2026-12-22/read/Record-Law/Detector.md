[All studies](../../ORDER.md) · [Original source](../../collection/Record-Law/Detector.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can the detector keep both charges intact?

**Finite quantum construction · 21 December 2026**  
[Guide](README.md) · [Two clock patterns](Modes.md) · [All gates](../../collection/Record-Law/detector.py) · [Results](../../collection/Record-Law/detector.txt)

An isolated phase is hard to read in a system with conserved quantities. A measurement can itself require a reference or exchange the quantity whose conservation is at issue. The [Wigner–Araki–Yanase literature](https://arxiv.org/abs/1012.4362) makes this concern concrete. Here a finite reference and a charge-neutral output suffice. This is a controlled example within the two-harmonic model.

## 1. Keep track of every charge

Use the two quantum bits of [the clock model](Clock.md), a reference bit $R$, three copy bits and a destination bit. With $Z_i$ the Pauli sign of bit $i$, the total time and material charges are
$$S=Z_1Z_2+Z_R,\qquad P=-(Z_1+Z_R)/2.$$
Copies and destination carry zero of both charges. Their neutral degeneracy is an input. Encode
$$|0_L\rangle=|001\rangle,\qquad |1_L\rangle=|100\rangle$$
on the first two bits and reference. Both basis states have $S=P=0$. Every unitary on this code subspace extended by the identity elsewhere therefore commutes with both charges.

Start at $|0_L\rangle$ and four zero bits. Apply the logical Hadamard to prepare the equal superposition. The two profile velocities are $1+\cos x$ and $1+\cos 2x$ in either order. Each lasts one unit. Include the reference in the uniform part of the [fifth-order model](Modes.md), using generator $S\langle f\rangle+\lambda Z_1\langle V f'\rangle$. Its two terms commute. Each ramp gives a unitary $\exp[-i(S+\lambda I_j Z_1)]$ where $I_j$ is its scalar spatial and temporal integral. The independent trigonometric calculation gives

| Path | First integral | Second integral | Sum |
|---|---:|---:|---:|
| First harmonic then second | −0.125 | −136 | −136.125 |
| Second harmonic then first | −128 | −32.125 | −160.125 |

At the end of either path the uniform part has done nothing to the code. In its basis the state is $(e^{-i\theta},e^{i\theta})/\sqrt2$ with $\theta=\lambda\sum I_j$.

## 2. The same physical readout for both paths

Fix the detector angle in advance at $\theta_{\rm ref}=-136.125\pi/96$. Apply $\exp(i\theta_{\rm ref} Z_1)$ followed by the same logical Hadamard. Both gates commute with the charges. Toggle all three copy bits controlled by the logical 1 projector. Allow any one copy flip, then toggle the destination by the majority of the copies. This copies a binary basis label, preserving any superposition in the enlarged circuit. No arbitrary unknown quantum state is cloned. Interpret destination zero as positive.

$$p_+=\cos^2(\theta-\theta_{\rm ref}).$$

| Law | First then second | Second then first | Difference |
|---|---:|---:|---:|
| No added phase, $\lambda=0$ | 0.064956504 | 0.064956504 | 0 |
| Local fifth-order example, $\lambda=\pi/96$ | 1 | 0.5 | 0.5 |

The [interactive plot](../../collection/Record-Law/index.html) also permits both ramp amplitudes to be scaled by $A$ between zero and one. Each phase integral then scales as $A^4$ since $V$ is cubic and the spatial derivative of the advance is linear. For the two pure outputs the trace distance is the absolute sine of the phase difference, unchanged by the common readout unitary. The detector is calibrated to the specified alternative. Calibration stays identical in all four entries. The experiment is sensitive to **relative** phase between states with the same total charges. With the added term present, the reading changes even though the detector, its reference and the controls never take the system out of a fixed total charge sector.

The example contains a dimensionless choice of coupling. No value of $\pi/96$ has been inferred from observations. The test distinguishes two explicitly chosen rules. Independent calibration is necessary before applying such a comparison to nature.

## 3. One autonomous finite implementation of the sample times

Each forward programme has seven gates including the possible copy fault. Append their inverses in reverse order. Store path and error choices in neutral registers that are read as controls. For either fixed law let $U_j$ be the controlled gate in row $j$ and introduce a neutral fourteen-state clock. A single tick is
$$U=\sum_{j=0}^{13}|j+1\bmod14\rangle\langle j|\otimes U_j.$$
It is unitary, commutes with both total charges and returns all registers to their input after fourteen ticks. Any starting clock row gives a cyclic permutation of an identity product. The seven-bit gate test checks every column in every forward branch. The additional clock and three programme bits give $14\cdot8\cdot128=14336$ dimensions for either fixed rule. The full block statement follows algebraically. The programme is supplied, not learned. Record the outcome at row seven. Inserting an irreversible measurement or retaining an external copy breaks the unmeasured return argument unless the record is also accounted for.

A finite spectral logarithm as in [Counterworld](Counterworld.md) gives a time-independent Hamiltonian commuting with both charges. This implements the sampled times. It makes no claim that the intervening evolution is spatially local or that the prescribed continuous clock profiles arise spontaneously in the finite device.

## 4. A concrete statistical comparison

Run 128 independent preparations per path and select the fifth-order example if the observed difference in positive fractions is at least 0.25. Suppose each path's probability differs by at most 0.02 from its predicted value. The margin under either model is at least 0.21. For 256 independent indicators with signed weights of magnitude $1/128$, the one-sided [Hoeffding bound](https://doi.org/10.1080/01621459.1963.10500830) is $\exp[-128(0.21)^2]<0.00354$ under either specified law. This is an error bound conditional on the preparations, calibration, independence and specified noise. No physical trials were conducted.

The takeaway for the larger theory is a limitation. Exact charge conservation, a finite quantum clock and a recoverable output can coexist with detectable order dependence. Forcing agreement needs physical input about how a change of clock profile acts.
