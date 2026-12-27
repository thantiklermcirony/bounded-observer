# Go out. Come back. How far?

**Daniel John Murray · The Bounded Observer · R243 · 26 December 2026 UTC · Research in progress**

[Try the experiment](index.html) · [Main theorem](Journeys.md) · [Finite test](Finite.md) · [Formal proof file](Record.lean) · [Replay](Checks.md)

An observer can turn a dial, apply a pulse and return the dial to its starting position. Reversing the order changes the phase of a signal. How much of this behaviour could a finite record reproduce?

**The range reached before returning sets an exact cost.** In the model studied here, one can repeat an ideal comparison indefinitely within that range. A single extra step can expose a difference. A second result explains how to test the dimension requirement with finitely many settings. Both results start with a specified family of operations. Neither presupposes an unlimited physical record.

## One formula to take away

Let $r$ be the visibility of a phase measurement on a prepared state, scaled from zero to one. Require the same state to give the ideal phases for going out by any integer number of steps from $-a$ to $+b$, applying a continuously adjustable pulse and coming back. Assume a single reversible step and a fixed generator. For $a+b\ge1$ and $0\le r<1$, the minimum record dimension is

$$
 \boxed{d_{\min}=a+b+\left\lceil\frac{\pi}{\arccos r}\right\rceil-1.}
$$

At 90% visibility the preparation needs at least six available sites. Each additional step of range costs one more site in the minimum construction.

| Permitted net positions | Minimum dimension | Minimum entropy deficit at that size |
|---|---|---|
| −1 through 0 | 7 | 2.77383 bits |
| −1 through +1 | 8 | 2.96647 bits |
| −2 through +2 | 10 | 3.28840 bits |
| −4 through +4 | 14 | 3.77383 bits |

Here a site is an orthogonal direction in a finite quantum representation. The entropy deficit measures how far the preparation lies from uniform weighting. Its value is measured in bits relative to the indicated record size. The dimension counts neither spatial dimensions nor mental faculties.

## Why the initial observer law matters

[The original exchange law](https://github.com/thantiklermcirony/bounded-observer/blob/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L107) gives an unweighted finite trace. A reversible pulse leaves that trace of a later probe unchanged. A prepared observer can see a change. The full continuous field commutator is impossible on any nonzero finite record satisfying the law. Yet the prepared observer can reproduce the target phases **exactly** over a bounded range. The construction is explicit.

1. [Who sees the pulse?](Observer.md) proves the obstruction and gives a finite example. Calibration at equally spaced phases can miss the error completely.
2. [The cost of a preparation](Cost.md) gives sharp entropy bounds for discrete scans and for a state that sees both the ordinary phase and the loop.
3. [The range theorem](Journeys.md) extends the calculation to arbitrary finite sequences of the two operations. It bounds errors of longer sequences from shorter tests.
4. [A finite dimension test](Finite.md) removes the need for a continuous drive. Six exact returns and a visibility measurement suffice in one example. A noise-tolerant version uses more powers. [The analysis program](finite.py) accepts a table of independent lower bounds.

## Where the phase comes from in a physical model

R242 linked a speed derivative, a combination of gravitational wave potentials and a particle-production coefficient under matching assumptions. This edition studies what an observer can measure on a changing background.

* [Geometry](Geometry.md) derives the weak signal equation for a moving grid with changing area and shape. A scalar in that equation carries the same dimensionless coefficient. Measuring only arrival times misses the scalar.
* [Pulse](Pulse.md) relates it to a finite retarded response. Canonically quantizing the linear probe gives the phase of the ordered operations above. This is an additional premise.
* [Tilt](Tilt.md) supplies a self-gravitating solution with a timelike clock. Two competing laws give disjoint calculated response intervals, **0.22342–0.22361** and **0.24979–0.25001**, under the same source and receiver bounds. The numbers depend on the chosen normalization and geometry.
* [Packets](Packets.md) compares the signal and the physical material twist on a homogeneous blank. A common clock reparametrization and common gain change can cancel in their ratio.

## What remains of the collision prediction

[Dual](Dual.md) eliminates the material connection in an isolated dynamical sector. The massless coefficient survives in an appropriate two-scale limit. At fixed positive mass the four-particle channel closes as collision energy decreases. The two limits cannot be interchanged.

[Exchange](Exchange.md) restores the metric response in a finite classical calculation. Two contributions of opposite sign cancel at a predicted speed. It gives a test with different pulse shapes. It does not yet supply an absolute quantum production rate in that geometry.

## Where the derivation stops

The formal work links the exchange axiom to a constraint on exact phase records. The physical calculation uses Einstein gravity, a chosen material action and clock, compact transverse symmetry and a linear probe. The ordered quantum experiment additionally uses the canonical field algebra. The finite observer uses a separately specified preparation and controls. The original positivity condition alone does not supply those physical inputs.

The calculations establish a conditional route between the branches and an obstruction to identifying the finite record with the full field. The open question is whether the controls and their energy, including source, reversal and readout, can be realized by the same dynamical model within the precision required by the test. The pulse experiment and the isolated collision calculation have different scopes. The example data are synthetic. No laboratory observation or complete theory of nature is claimed.
