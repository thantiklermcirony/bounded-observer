# Does erasing a direction hide the difference between waves?

**R464 · Daniel John Murray · Written theorem for review**

[Family, scaling limit and signs](Finite.md) · [A detector](Return.md) · [Checks](erasure.py)

The wave model has three periodic labels and seven allowed positive steps. Here is a route to the common acoustic form using only the response to a displacement near one site. It neither launches a plane wave nor compares speeds. It does require comparing internal components in a common calibration.

## Six small comparisons

Write $A_1,A_2,A_3,A_{12},A_{13},A_{23},A_{123}$ for the seven positive semidefinite matrices of [Finite](Finite.md), indexed by the nonempty subsets of $`\{1,2,3\}`$. Assume the common kinetic calibration there. This test uses continuous initial accelerations or calibrated force measurements beyond the integer-tick experiment. A vector displacement $u$ at the origin with zero displacement elsewhere gives initial acceleration $A_su$ at the positive neighbour $s$ by the second-order wave equation. Equivalently these are the reaction forces of the same stiffness model under a displacement clamp with the sign chosen toward the displaced site.

A receiver discards one position label $k$. At a nonzero remaining positive offset $v$ its column adds exactly two outgoing responses. The negative neighbours have different retained labels because periods are at least four. The comparison matrix is

```math
 C_{v,k}=A_v+A_{v\cup\{k\}},\qquad k\notin v.
```

We work with exact matrix sums. Interference of amplitudes, calibrated forces or initial accelerations can supply such a sum. Adding two probabilities generally cannot.

The test asks whether this map commutes with cycling the internal labels and reversing the sign of the first label. Conjugation by cycles gives every individual sign flip. Thus the off-diagonal entries vanish, and cycling forces equal diagonals. Equivalently the map is scalar. For an internal space of dimension $d\ge2$ a direct check using the $d$ basis inputs determines the whole map. This counts as one **matrix** comparison, with multiple preparations allowed.

Draw the seven subsets as vertices. A comparison joins $v$ to $`v\cup\{k\}`$. Choose six comparisons forming a spanning tree. For example use the edges
$$
 (1,12),\ (2,23),\ (3,13),\ (12,123),\ (13,123),\ (23,123).
$$
**Theorem.** Those six comparisons pass precisely when the long-wave quadratic form $Q(p)$ is scalar on the component space for every $p$. When $Q$ is positive for every nonzero $p$, this is the common cone in [Finite](Finite.md).

For the proof write $T_s=A_s-\mathrm{tr}(A_s)I/d$. A passing edge requires opposite $T$ at its ends. Connectivity and parity yield
$$
 T_s=(-1)^{|s|+1}H
$$
for a single traceless symmetric matrix $H$. This makes $\sum_s(p\cdot s)^2T_s=0$, because every singleton and every pair occurs equally often with the two signs. Conversely, the mixed coefficients of this polynomial force $T_{ij}=-T_{123}$. The diagonal coefficients then give $T_i=T_{123}$. Every comparison passes. This proof works entry by entry even if the microscopic matrices fail to commute.

No disconnected selection of these comparisons suffices when $d\ge2$. Give two components of the graph different traceless matrices with the alternating signs on their vertices. Add a strictly positive scalar baseline with spectral slack on every link and take perturbations small. All selected comparisons pass and the common form fails. Thus six is minimal among tests of individual column matrices. This is independent of the momentum count in [Finite](Finite.md).

## The remaining short-distance signal

For the allowed steps and a passing tree there is exactly one possible traceless part of the symbol, up to the choice of $H$.

```math
 M(k)^\circ=2\mathrm{Re}\!\left[\prod_{i=1}^3(1-e^{ik_i})\right]H
 =-k_1k_2k_3(k_1+k_2+k_3)H+O(\|k\|^6).
```

The finite product follows by expanding over subsets. The imaginary cubic term drops out, leaving a quartic first possible splitting in squared frequency. No splitting survives if even one phase is zero. At the all-$`\pi`$ corner the traceless part is $16H$. At the all-$`\pi/2`$ point it is $-4H$. The full matrices there obey an exact **signed relation between traceless parts**, with a factor of $-4$ from the latter to the former. It does not require a fitted speed or a known scalar background.

This permits a concrete rejection test. If all the column comparisons are scalar yet the two traceless readings violate the signed relation beyond errors, the proposed seven-link model and its calibration cannot both describe the observations. An extra link at displacement $2e_1$ with its own nonscalar response contributes zero at the corner and four times its matrix at the half-corner. It evades the six selected columns on periods divisible by four and at least eight. This is a control outside the assumed family.

**How much does a small error matter?** For the displayed tree, suppose every tree edge has traceless response of norm at most $\epsilon$ in the same matrix norm. Taking $H=T_{123}$ at the tree centre gives each $T_s$ within at most $2\epsilon$ of its alternating value. The six noncentral distances sum to 9 for the displayed tree. Each multiplier $2(1-\cos(k\cdot s))$ is at most four, so the error in the product expression is at most $36\epsilon$ everywhere. In particular the two-reading residual is at most $180\epsilon$, before measurement errors on those readings. A more direct coefficient count below improves that bound.

Pair each singleton with its adjacent pair in the tree. Write $C_1,C_2,C_3$ for those three column matrices and $C_4,C_5,C_6$ for the remaining three. Direct expansion gives
$$
 M(\pi\mathbf1)^\circ+4M(\pi\mathbf1/2)^\circ
 =12\sum_{i=1}^3 C_i^\circ+4\sum_{i=4}^6 C_i^\circ .
$$
So the **sharp error allowance is $48\epsilon$**. Attainment follows by taking $T_{123}=0$, every pair equal to the same traceless matrix of norm $\epsilon$ and all singletons zero, with positive scalar backgrounds. This statement concerns matrix readings in a common basis. Traces, unordered eigenvalues or probabilities alone do not determine a signed matrix residual.

## Why three labels matter here

For $m$ translation labels with all positive nonempty binary steps, define $H_I=\sum_{s\supseteq I}T_s$ for nonempty index sets $I$. The acoustic comparisons set exactly the $H_I$ for $|I|=1,2$ to zero. The inclusion sums are invertible by descending subset size. Hence there are
$$
 2^m-1-m-\binom{m}{2}
$$
free traceless matrices for $m\ge1$. In one and two dimensions the common cone condition leaves no hidden microscopic splitting in this family. Three is the first dimension with room for one. In four there are five.

Equivalently for $m\ge2$, erase all but **two** labels at a time. For a retained pair $i,j$ the three nonzero positive projected sums have traceless parts $H_i-H_{ij}, H_j-H_{ij}, H_{ij}$. Requiring these to vanish for all pairs is exactly acoustic scalarity. Erasing only one label at a time and testing every remaining offset leaves at most one alternating matrix even in higher dimensions. That requirement is stronger once $m>3$.

This is a dimension threshold **for this interaction family**. It does not explain why nature has three extended spatial dimensions. Longer steps can hide microscopic structure even in one dimension. Neither tag calibration nor the local incidence law was derived from boundedness.
