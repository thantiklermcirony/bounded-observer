[All studies](../README.md) · [Original source](../../../papers/records-2026-12-25/Inside-R121/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How long can a record last?

**Daniel John Murray · Bounded Observer R121 · 25 December 2026 · Ongoing research**

[Interactive guide](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R121/index.html) · [Verification and proof index](Checks.md) · [Apparatus](Latch/README.md) · [Clock criterion](Horizon/README.md)

Imagine taking a photograph in a world where your camera, its clock, the light and the scene all contribute to the expansion of space. You can calculate what the scene looked like at noon. What physical object could still tell you the answer tomorrow?

The earlier R120 calculation used the expansion itself to identify an inspection time. R121 asks whether the apparatus can do the work and hold the result until a later reading. There are three separate requirements. A signal has to become stable. A reader needs enough time and energy to act on it. The observer must be able to tell which change in the world the stored result describes.

## What has been established in the models

**One encounter, many records.** A wave travelling through a material interaction approaches a limiting position as the background expands. Two pointers pass through complementary gates controlled by an angle in that wave. At any one sufficiently late inspection, the probability of A alone crossing is above 77% for one proposed gravitational coupling and below 36% for the other. The energy of the apparatus enters the same gravitational equation. A family of larger devices gives any finite number of readers the same sign with joint reliability above 97%. Reading many copies of one event still gives one trial. [Construction](Latch/README.md) · [Proof](Latch/Proof.md) · [Many readers](Latch/Many.md)

**A test for shared time.** A change of the time coordinate can fit one energy gap. With three equally spaced levels the two adjacent gaps can drift apart. The difference removes every common change of dial. For the specified reduced Hamiltonians the accumulation of this difference determines exactly when *every* clock in the class admits one common late time law up to a fixed unitary calibration. The class includes angle-dependent interactions and unbounded pointer kinetic energies. [Theorem and proof](Horizon/README.md)

**An inverse problem.** A single terminal observation can hide a change in gravity behind an unknown launch phase. Varying the winding of the material fields while preserving the incident state reveals a second-order coefficient of the terminal scan. For bounded spectator kinetic energy, even correlations with that hidden energy drop out. The ideal coefficient obeys
$$
 2\kappa D^2 B=3\lambda^2(1-z)
$$
in the notation of the [winding calculation](Freeze/README.md). Here $D$ is a fixed load scale, $B$ the response coefficient and $z$ the scan mass. The inversion can be extremely sensitive to noise. The full ideal scan is a separate protocol from the finite two-pointer test.

## The common calculation

In the homogeneous expanding branch the generator takes the form
$$
 C\sqrt{A+D(u)^2+2VM},\qquad V=e^u
$$
in units of initial volume. $A$ contains kinetic motion, $D$ the supplied background and $M$ the material clock and gate. The way different energies scale with volume controls which effects persist.

| Question | Relevant integral from zero to infinity | Consequence |
|---|---|---|
| Can free finite-band kinetic motion settle after removal of a common phase? | $\int du/D$ finite | Yes, in the background-only comparison |
| Is there unlimited background time for a material clock? | $`\int V\,du/D`$ infinite | Yes |
| Does the nonlinear cost of coherent clock energy stay finite? | $`\int V^2\,du/D^3`$ finite | Exactly the universal phase criterion in the stated class |
| Can a background light ray cover only finite comoving distance in three spatial dimensions? | $`\int V^{2/3}\,du/D`$ finite | Yes, on the covering space |

For pure powers $D\propto V^\beta$, the last two borders agree in three dimensions at $\beta=2/3$. At that exponent the winding example can freeze a field while failing the shared clock test. Add a factor $\sqrt{1+\log V}$ to that power and the two borders separate. Agreement in the simple family cannot establish a law selecting three dimensions. [Details](Horizon/README.md)

## What failed and why it matters

1. **Direct switching by the density.** An unchanged homogeneous energy hid a split in propagation speeds and, at the original setting, an unstable mode. Allowing a slower elastic medium recovers stability in the class studied, at a cost growing as the inverse square of switch width. A separate scalar alternative has a classical tracking bound. [Stability audit](Stability/README.md)
2. **Copying with every original charge fixed.** The old angular labels have identical Fourier-charge probabilities. An interaction preserving each charge cannot export this distinction to fresh blanks. A different conserved parity can be copied in a positive kinetic model with a quantitative resource bound. [Parity and the cost of copying](Copies/README.md)
3. **Resolving the copying obstruction.** The paired gates depend on a relative angle. Their torque can exchange individual angular charges while respecting a joint rotation. This explicitly changes the conservation requirement. The gate copies a coarse angular sign. It does not clone the wave or perfectly distinguish the original basis vectors. [Reader scaling](Latch/Many.md)

## What would change the conclusion?

All these are conditional deductions and synthetic tests. The field content, homogeneous geometry, sign of expansion, Einstein action, quantization, probability rule, low-entropy preparation and controllable observables have been supplied. The pointer construction further requires positive background energy, continuous unbounded positions and a sufficient volume ratio of $e^{350}$ even for one pair. Its uniform guarantee is for one chosen late slice. It leaves open the response to repeated interventions. No laboratory observation is reported.

The next sharp question is whether the same information can be read by **spatially separated, finite laboratories** with causal propagation, a known error rate and no change of the background calibration when a reader is added. A local detector could also reveal a breakdown of the homogeneous approximation. A finite angular probability frozen in a global cell alone cannot settle that question.

The [verification guide](Checks.md) identifies where the written arguments end and the machine checks begin. The numerical comparisons and Lean algebra are independently replayable from this directory.
