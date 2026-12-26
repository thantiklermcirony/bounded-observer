# Can a physical observer write its own decision?

**Daniel John Murray · The Bounded Observer · R221 · 26 December 2026 · Local analytical draft**

[Interactive experiment](index.html) · [Main construction](Flag.md) · [Failure case](Failure.md) · [Reproduction guide](Checks.md)

A laboratory has one contact with a hidden system. Several different launch patterns may carry a particle across that one boundary. Can the laboratory establish how many independent patterns get through, write its own answer, and keep the answer after the particles come back?

**Within a specified quantum model, yes.** A finite clock and a separate memory can do this with all interactions present from launch. No outside agent needs to switch the detector at a chosen instant. One can inspect the memory at any one time in a prescribed finite interval. The clock, synchronized preparation, internal symmetry and available couplings are explicit inputs. An observer still has to prepare the apparatus and interpret the output.

## What is being counted?

A direction here is a linearly independent combination of quantum amplitudes that can enter a hidden system. It need not be a direction in ordinary space. Many physical networks can present the same boundary response. States completely decoupled from the contact can never be counted by it.

Take a laboratory with $n$ accessible one-particle modes. The test asks whether the transfer from these modes into the hidden side has rank $n$. A positive result certifies at least $n$ receiving directions under the model. A negative result can also mean that too few probes were launched. Before the experiment, assume either fewer than $n$ reachable hidden modes or at least $n$ with the first couplings bounded away from zero. Then one can choose a deadline and supply so that the probability of a wrong or unfinished result is small in either class.

## Follow the argument

| Question | Result and assumptions |
|---|---|
| [What reaches the other side?](Leakage.md) | For a single contact, successive leakage probabilities start at powers 2, 6, 10, 14 and so on in time. The constants depend on the two networks. |
| [How much evidence is needed?](Tags.md) | With no trusted orientation and a one-sided guarantee over all lower-rank loss maps, the leading parallel signal count is sharp. It scales as the inverse of the weakest probability. |
| [Can the answer be calculated exactly?](Words.md) | A finite waiting-time law gives the probability. If all directions are active, population probabilities at $n$ different batch sizes determine the full leakage spectrum at a common age. |
| [Must every probe have its own world?](Shared.md) | Identical bosons can use one shared network. A conserved internal label and a local reference transfer the test to the laboratory. This version spends one reference particle per signal particle. |
| [Who writes the answer?](Flag.md) | A changing flag controls a single edge of a [finite clock](Clock.md). A separate three-state memory records the result. A bound includes disturbance by the reader and suppresses later unwriting. |
| [Can small local devices do it?](Local.md) | An alternative uses filled fermionic laboratories, separate identical lanes and an autonomous binary tree. The price rises, and a logarithmic gap remains in the interaction strength. |
| [When would it lie?](Failure.md) | If two labels travel differently, a single hidden spatial site can produce the apparent extra direction. A two-colour example gives a false-positive probability of one eighth. |

The [Lean file](Record.lean) checks 11 ingredients, including the kernel transfer used on the conserved sector. The full analytical arguments remain open to review.

## Three directions in numbers

With three unit-linked laboratory modes and three hidden modes, the weakest leakage probability starts at $t^{10}/518400$. At short times the collective signal cost of halving the deadline approaches a factor of **1,024**. In the [finite calculation](spectrum.txt), approximately 42 million signal particles at time 0.8 and 44 billion at time 0.4 give about 95% instantaneous certification. The interactive version evaluates the finite word law. Its adjustable time sets the scenario. The ideal tag test itself uses no time label.

The [clock simulation](clock.txt) asks a separate question. It couples a 721-position clock to two probes and a memory in a different, fast-return network. At the deadline, the unrecorded signal has returned to zero. The coupled memory still reports a positive result with probability **18.09%**. The restricted network never reports a positive. The small example shows the effect of storage. The reliability theorem needs many more probes.

The R220 factor of 8,192 applied to a different test, with only radiation leaving a three-link chain accessible. These experiments differ in what the observer retains and what the observer is trying to establish.

## Three independent challenges to the construction

* [Unknown age](Relational.md) shows why one return probability can be exactly ambiguous. In the specified two-chain count experiment, an internal comparison restores the known-age limiting precision at four times the particle cost. Enough relative drift makes the readings exactly ambiguous again. A two-level clock can wrap around. The clock study assumes access at a common unknown instant.
* [Holding a record](Hold.md) starts with an incoming bit. It derives a bandwidth cost for a specified minimum transition depth and long holding window. Near-optimal spectral weights approach a Gaussian after rescaling under the stated hypotheses. One finite example uses 145 energy levels to write two copies with a calculated error bound below 0.000135 throughout the window. Both copies eventually unwind. The proof handles the clocked source interface separately from the moving flag above.
* [A thermal comparison](Thermal.md) uses a different dynamics. Two reversible rate laws share the same equilibrium. The observer pays in initial free energy to learn which is present and to hold a label continuously. At moderate log-rate contrast the two leading costs add. The large-contrast coefficient remains between two bounds. The [292-state example](thermal.txt) has uninterrupted correct survival probability about 99.85% under either law. This assumes a bath and counts a different resource from the quantum model.

## What this closes and what it leaves

The main positive result is a model in which the same autonomous evolution detects a difference, writes it and stores it for use. R220 treated the final decision as an available operation. Here a reader is coupled to the moving source during the trial. That removes a timed intervention and exposes a different assumption, the physical availability of a sufficiently precise comparison interaction.

The most direct experimental challenge is the two-colour test. Measure the launch response, the internal-label dependence and the final joint probability separately. The [counterexample](Failure.md) specifies what to change deliberately and how the spurious signal should scale. All results here are theoretical or generated data.

**The next issue for the wider programme** is whether the laws that let matter retain a record also constrain its internal labels to propagate together. A good test must confront the one-site impostor, allow imperfect symmetry and distinguish what can be learned through one contact from what requires a second. Bounded access alone does not supply a Hilbert space, fix the internal symmetry, select a Hamiltonian, or derive a spacetime geometry. This edition makes no claim of a complete fundamental theory.
