# How much can one detector miss?

**Daniel John Murray · The Bounded Observer · R319 · 28 December 2026 · Working study for review**

[Try the detector](index.html) · [Main theorem](Parity.md) · [Exact readings](Legendre.md) · [Rank bound](Rank.md) · [Waves](Bands.md) · [Vacuum](Vacuum.md) · [Reproduce](Checks.md)

A clock pattern varies over 16 layers. A particular detector reports an error of 0.00000115. The sum over four independent detector directions is 0.334085. These are dimensionless coefficients of a weak-source response in the same mathematical system. They measure the excess over a target value for one tangential field orientation. The sum includes the first reading.

**There is an exact limit to this effect.** In a family of free Maxwell fields on a cubic lattice, a fixed detector can miss the leading discrepancy for increasingly many orders as more fields are included. For each fixed rule the discrepancy is nonzero on all sufficiently long finite periods, although it can be arbitrarily small.

## What has to be assumed

There are $d$ copies of the same field. A positive matrix rule samples nearby vertex clock rates, with maximum offset $R$ and distinct grids for different field components. It is linear in those rates. Positions and the clock pattern are supplied. We keep the energy subtraction fixed and require that changing only the clock rates gives zero two-derivative contribution to the bare vacuum response. The [vacuum calculation](Vacuum.md) makes this last condition equivalent to equality of six first-moment matrices. The response of a detector here is a coefficient at zero clock contrast. The construction allows unbounded oscillator occupation.

## What follows

* **One fixed detector.** If the clock pattern has wave number $k$, the first discrepancy in the sum of its four tangential tests is of order $k^{2m}$, where $1\le m\le\min(d,\lfloor2R\rfloor)$. The [construction](Parity.md) attains $m=d$ at $R=d/2$. The rule at that radius is forced on the tangential components up to a common orthogonal change of basis when $m=d$.
* **All detectors.** Sum the leading $k^2$ errors over all four tangential tests and over a complete orthonormal set of detectors. The result is at least $d/2$. If the leading discrepancy occupies just $s$ directions, the [additional bound](Rank.md) is $d^2/(4s)$. Attaining $d/2$ requires the same leading total for every unit detector.
* **An exact formula.** For the construction, the sum over detectors for **one** affected orientation at any allowed $k$ is $1-P_d(\cos(k/2))^2$, where $P_d$ is the Legendre polynomial. The [calculation](Legendre.md) also shows why choosing a detector afresh for each pattern can defeat a test that works for a fixed detector.
* **A travelling signal.** A projected signal can miss an entire spectral line. Changing the profile can split the same detector's signal between two lines. The [wave analysis](Bands.md) distinguishes an energy coefficient from the speed of an individual mode.
* **A second way of counting.** Under the stated assumptions the bare vacuum loss has a term $d k^4\log(1/k)/(120\pi^2)$. This counts all the identical free fields even when a chosen detector misses the leading error. Interactions, gaps and changing the subtraction require separate analysis.

## Why this matters to the programme

Agreement between a selected signal and a proposed geometry can be very accurate while other accessible combinations disagree. The example changes the field content and sampling radius to achieve that accuracy. It is a controlled way to test a proposed inference from limited observations. It supplies no evidence that the extra fields exist. A theory that claims one common geometry has to specify which preparations, detectors and times are physically available, and derive agreement across them.

[Ten Lean statements](Parity.lean) include the finite-dimensional obstruction using two coprime annihilating polynomials. The connection to field sampling, the analytic wave and vacuum results, the rank inequality and the sharp construction have proofs on paper. The [computations](Checks.md) use synthetic models. No empirical confirmation or external review is claimed.
