# A two-way test in nine directions

[Guide](README.md) · [Pulse theorem](Pulse.md) · [Finite resolution](Lab.md)

Use the massless scalar model of [Pulse](Pulse.md). The laboratory fixes translation units, a time vector $e$ and its dual time label $\tau$ with $\tau(e)=1$. Coordinates on the annihilator of $e$ label spatial variations. There is no spatial distance matrix. Write a normalized principal symbol as

$$
 g_a(r\tau+k,r\tau+k)=r^2-2d_a(k)r-B_a(k,k),\qquad k(e)=0,
$$

where $d_a$ is linear and $B_a$ positive definite. The positive front root is

$$
 r_a(k)=d_a(k)+\sqrt{d_a(k)^2+B_a(k,k)} .
$$

The other root is $-r_a(-k)$. The symbols can be calibrated by following wave crests. The issue here is whether different symbols can avoid producing a particular response to interaction.

**Directional equivalence.** At any fixed nonzero $k$, send a nonzero smooth compact profile in the positive-root $a$ wave and look for the negative-frequency amplitude in a probe of $b$. For an open band of the crossing modes described in [Pulse](Pulse.md), this amplitude is identically zero exactly when $r_a(k)\le r_b(k)$. Equality at the exceptional collinear null ray is never tested by relying on a crossing there. Reverse the roles of emitter and receiver, keeping $k$ fixed. The two band zeros are equivalent to equality of that front root. Measuring each frequency separately need not be feasible. [Samples](Samples.md) and [Lab](Lab.md) give finite alternatives with further input.

**Nine comparisons.** Choose any three basis covectors $k_i$ of the spatial labels. Test both roles at

$$
 k_1,-k_1,k_2,-k_2,k_3,-k_3,\quad
 k_1+k_2,\ k_1+k_3,\ k_2+k_3 .
$$

The two roots measured along a line give

$$
 d_a(k)=\tfrac12[r_a(k)-r_a(-k)],\qquad
 B_a(k,k)=r_a(k)r_a(-k).
$$

The first six equalities determine equal drift and equal diagonal entries. At each sum $k$ the already determined drift gives $B_a(k,k)=r_a(k)^2-2d_a(k)r_a(k)$. Polarization fixes each off-diagonal entry. Thus the two symbols are identical. The converse follows from the matched case in [Pulse](Pulse.md). An overall positive multiplier on an unnormalized wave equation is invisible to its cone.

**Sharpness for this data type.** Fix any at most eight signed directions. Starting at a given $(d,B)$, perturb it by $(h,C)$ satisfying

$$
 2r(k)h(k)+C(k,k)=0
$$

at the chosen directions. These are at most eight homogeneous linear conditions on nine unknowns. A nonzero solution scaled sufficiently small preserves positivity of $B+C$ and keeps every chosen positive root **exactly**. Both ordered tests therefore remain silent. Equality on all directions would imply equality of the coefficients by the preceding argument, so some omitted direction must respond. This lower bound concerns decisions based on the specified directional zeros. It is not a lower bound on arbitrary experiments that record waveform or phase information.

## Connecting the result to the four contacts

Consider a connected graph of these fields with positive quartic pair couplings on its edges. Each edge supports the same experiment. Setting all other fields to zero is an exact consistent restriction. The linearized receiving equation on a single transmitting background has no mixing with the other receivers. Equality along the edges forces one symbol for the graph. This need not hold for more general cross interactions or for a graph with disconnected components.

For the resulting common $g$ take four linearly independent future null forms $\ell_i$ and set $u_i=g^\sharp\ell_i$. They are independent, $\ell_i(u_i)=0$ and $\ell_i(u_j)>0$ for distinct rays. The principal symbol on fields is $g$ times the identity. It is nonpositive on covectors annihilating any $u_i$. The canonical flux for $u_i$ is nonnegative. To see the last point choose a rest frame for $\tau$, write $u_i=\tau(u_i)(1,n)$ with unit $n$, and complete to a spatial orthonormal frame $n,v,w$. The flux divided by $\tau(u_i)$ is

```math
\frac12\sum_a\left[(\partial_t\phi_a+\partial_n\phi_a)^2
 +(\partial_v\phi_a)^2+(\partial_w\phi_a)^2\right]
 +\frac12\sum_{a<b}\lambda_{ab}\phi_a^2\phi_b^2.
```

Here the Euclidean spatial coordinates came from the recovered common form. Thus the four matching conditions of the classical R212 argument are obtained in this subclass **if the two-way silence is supplied**. We already assumed individual Lorentz principal forms, no derivative interactions and this potential. The result explains their alignment in terms of a response criterion. It cannot independently derive the much wider R212 classification from zero inputs.

On the quantum side R211 also requires positive translation generators on the full sector, appropriate commutation and cyclicity, and controls on field growth. The classical flux identity alone supplies none of these operator statements.

## What could justify the criterion?

Ordinary reliability of an observer's memory is insufficient. A pure fast pulse with the receiving field exactly zero is an exact solution for all times. The amplifier concerns perturbations of that solution. Conversely, two crossing pulses in an ordinary common-cone theory can form a time-dependent source. The directional test concerns an **isolated, single, travelling plane profile**. Requiring silence for all possible drive protocols would reject legitimate common-cone dynamics as well. [Repeated drives](Exchange.md) explain one way to interpret a stronger stability requirement without mistaking it for the mere existence of observers.
