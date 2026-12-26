# Two clocks and the energy they can miss

**Daniel John Murray · The Bounded Observer · R235 · 26 December 2026 UTC · Research in progress**

[Try the clocks](index.html) · [Central proof](Clocks.md) · [Exact ambiguity](Inversion.md) · [Reproduction guide](Checks.md)

Two observers leave together and meet again. They take the same two legs in opposite orders. Each remembers how long the transverse leg took. Could observations like these give them enough information to determine the material energy of a region?

**A conditional answer is now possible.** The clocks can recover the form of the required geometric record if their comparisons keep pace with the length of the experiment. The new arguments show exactly where this can fail, even on smooth solutions of Einstein's equation. In another model a continuously coupled clock has a way around the failure. Its own energy is part of the solution.

## The main result

For a family of short clock routes, ask that ordinary durations be known to relative precision and the differences be compared with error proportional to the **square** of the duration scale. Pool the comparison errors across starting positions by root mean square. Require stability of material-energy totals for every smooth spatial window of bounded height and slope. The choices of window can come later.

Under the local trial hypotheses of [the clock theorem](Clocks.md) this permits exactly

$$
 E(g,u)=aG(u,u)+b.
$$

Here $G$ is the Einstein tensor and $u$ is a future unit clock direction. The actual material stress must agree with these readings for an open set of directions to infer $T=aG+bg$. Both constants are free. Varying energy excludes $a=0$.

R234 used a first-derivative error guarantee on the geometry. This result starts from elapsed times between labelled events. It shows why **mean square** control of the relevant rates suffices even without uniform precision everywhere. In the chosen measurement class there are two sharp failures. Relax the error scale at all short baselines by an unbounded factor, or allow the comparison error to concentrate too much, and only a constant scalar response remains stable over all trials.

The argument still assumes a smooth Lorentzian metric, usable event labels, sufficiently local and regular laws on **all** trial geometries and a stability requirement. An observer's finite capacity does not imply those assumptions. An actual instrument has a smallest attainable error. Finitely many probes suffice on compact priors, and their number need not be small.

## What an observer could miss

| Question | Result in its own model |
|---|---|
| Can a vacuum gravitational wave approach a world containing light? | [Yes in metric values](Waves.md). The material-energy difference stays fixed. A shrinking orbit in the hyperbolic space of transverse shapes keeps a finite speed. |
| What if we follow the whole light signal? | [A chain of relays](Transport.md) can amplify a tiny frequency change while keeping the same relay events. The number required grows at least linearly with wave frequency for the comparison studied. |
| What if every sampled answer is exact? | [In a different polarized family](Inversion.md), a finite deterministic sequence of phase queries can be answered identically while the mean energy approaches opposite ends of its full range. A known rate bound restores an optimal inverse-square error with the number of intervals. |
| Will random timing help? | [The answer depends on how the times are chosen](Sampling.md). With a rate bound, a finite random strategy improves the worst root mean square error to order $n^{-5/2}$. Without the bound, countably many possible phase paths and ideal continuous triggers differ sharply. |
| What changes if the instrument itself gravitates? | [A compact classical model](Device.md) includes the carrier stress. Longitudinal clock and light times agree while the mean material energy changes by $1/8$. Four internal phases can recover the missing share away from nodes. |
| Can sensitivity make that information free? | [A conditional quantum bound](Force.md) requires fluctuations in the generalized forces conjugate to the fields. Under the specified coupling, a fixed discrimination advantage at higher wave number costs more integrated fluctuation even when the classical mean energy is unchanged. |

These are distinct models and measurement classes. The positive and negative findings coexist because a clock coupled throughout a journey has different information from a device that only samples endpoint data. The classical device uses balanced internal actions and prescribed material axes. Its mechanical stability, preparation, readout and reaction to quantum stress fluctuations remain open.

## How to read and check it

1. Start with [the visual comparison](index.html) and switch from a quarter cycle to a whole cycle. The material difference stays the same. The signal nearly disappears.
2. Read [the exact wave](Waves.md) and [prior work](Prior.md). The circular geometry and high-frequency effect have published precedents.
3. Follow [the clock theorem](Clocks.md) and its [R234 analytical basis](Base.md). Then use the table above to audit each attempted escape from the measurement limit.
4. [Reproduce the six calculations and 20 Lean declarations](Checks.md). The central classification and inverse arguments are written mathematical proofs for review.

## The next test

The classical apparatus can cancel its extra source terms by balancing two actions. The quantum version loses the signal if both source differences vanish exactly on the state. The decisive unresolved step is to let the apparatus fluctuations **source** the geometry and matter while it is recording the difference. Can a state maintain both sufficient information and a reliable shared geometry within the same dynamical model?

This work gives no empirical confirmation of a complete theory of nature. It draws a sharper line between proposed gravitational dynamics and the records available to an observer inside them.
