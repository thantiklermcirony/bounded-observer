# Can the clock itself travel?

[Research map](../README.md) · [Finite clock](../Engine/README.md) · [Propagation](../Cone/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Link.lean) · [Report](Lean-log.txt)

A clock can tell time because two different energies maintain a phase relation. Giving those energies to a moving object creates a test. Can we still read their relative phase after we let the object interfere with itself and write down the exit port?

## Two models with the same readings at rest

Use units in which the limiting speed and $\hbar$ equal one. Take two of the eight clock labels, with positive-branch rest energies 2 and 9. On each label use

$$
H_j(p)=C_j I+pX+m_j Z,\qquad E_j(p)=C_j+\sqrt{p^2+m_j^2},
$$

with Pauli matrices $X,Z$. Try $(m_1,m_2)=(2,9)$ with zero offsets, or equal masses 2 with $(C_1,C_2)=(0,7)$. At zero momentum the upper states have the same energies in both models. Both have unit limiting speed. At momentum 12 the positive energy gaps are 2.834475 and 7. A common Lorentz energy origin with the usual mass shells would exclude the second assignment. We allow it here to expose the missing input. The block decomposition is reducible, outside the irreducibility premise in Cone.

Send momenta $+k,-k$ through equal arms for time $t$. Write $U,V$ for the corresponding evolutions. The difference port has Kraus operator $(U-V)/2$ and its effect is scalar on each label,

```math
f_j I=\frac{k^2}{k^2+m_j^2}\sin^2(t\sqrt{k^2+m_j^2})\,I.
```

This follows by expanding the two matrix exponentials. Common offsets cancel within each effect. Set $k^2=65/3$ and $t=\pi/(2\sqrt{77/3})$. The two angular frequencies in the mass model are in the ratio 2 to 1. The port probabilities are $65/77$ and zero. In the offset model both equal $65/77$.

## The cost of recording

Give the two phase signs $(|2\rangle\pm|9\rangle)/\sqrt2$ equal prior probability with the same initial spin. Keep the port label and all remaining internal degrees of freedom. Inside each port the difference of the two unnormalized conditional density matrices has two nonzero eigenvalues of opposite sign and magnitude $\sqrt{f_1 f_2}$ or $\sqrt{(1-f_1)(1-f_2)}$ when that magnitude is positive. The optimal binary discrimination probability is therefore

$$
P=\frac{1+\sqrt{f_1 f_2}+\sqrt{(1-f_1)(1-f_2)}}2.
$$

It is **69.7386%** in the mass example and **100%** for offsets. A reader asking only for the energy label succeeds perfectly in both examples. If the two ports stay coherent the whole isometry can be reversed. The intervention matters.

Define $r_n$ by the real part of the normalized trace of $(U^\dagger V)^n$. The effect is $(I-\mathrm{Re}(U^\dagger V))/2$ using the Hermitian part. With uniform spectral weights the identity

$$
1+r_2-2r_1^2=8\mathrm{Var}(f)
$$

makes the spread visible through two returns. For all eight clock frequencies assigned to masses, this statistic is 0.717611076 in the same experiment. Zero variance at a particular setting does not settle every setting.

## Where the proof joins

The first Lean theorem checks the polynomial identity for a supplied finite weighted mean. The second combines the rank condition in [Port](../Port/README.md), the two consecutive minors in [Choice](../Choice/README.md), the [R100 early bound](../../R100/Delay/README.md) and the [Engine](../Engine/README.md) score. It requires the completion bound as a hypothesis at zero tail. The clock construction, interferometer, interpretation of the return moments and discrimination calculation are written arguments with separate numerical checks.

This leaves a precise question. How much usable timing information survives the record if we ask for the best estimate of a continuous phase, instead of exact preservation of a binary sign?
