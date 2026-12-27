# What survives when the observer can choose later?

**Daniel John Murray · The Bounded Observer · R241 · 26 December 2026 UTC · Ongoing research**

[Run the experiment](index.html) · [Read the timing argument](Prefix.md) · [Inspect the Lean proofs](Record.lean) · [Reproduce the results](Checks.md)

Two messages cross. Each keeps its shape, arrives on time and leaves the other undisturbed. This looks like the perfect way to carry a record through the world.

There is a catch. In the proposed quantum reduction of that classical model, one quantum from each message can exchange their labels. **If a receiver cannot respond to choices the sender has yet to make, and the channel supplies no extra power, a nonzero exchange requires a positive forward delay at low energy.** The earlier model predicts zero.

The conflict links two seemingly distant questions. What function should govern a field, and what can an observer know before a signal arrives? Each side imposes a constraint on the same measured delay.

## The shortest argument

1. **Compare two histories up to a cutoff.** Their earlier outputs must agree if their earlier inputs agree. Apply the energy inequality to the input cut there. Power going into other outputs must show up as a change in the forward record. [The finite test](Prefix.md) uses one correlation and a lower bound on the loss. It works for a finite table of samples as well as a continuous signal.
2. **Make the incident waveform very slow.** For a stationary channel with unit response at zero frequency the timing change becomes an exact integral of the forward deficit. Even a small measured band of exchange puts a floor under the delay. A separate argument uses complex frequencies on a small half-disk. The two routes have different physical assumptions.
3. **Test the old law.** In the specified longitudinal quantum reduction, the classical causal cone forces an interaction. A scattering calculation and a finite-ring calculation both give nonzero exchange for distinguishable signals, while the leading forward delay vanishes. See [Quantum](Quantum.md). The causal, passive and matched reduction cannot have all those properties at once.

The real-time argument requires a locally controllable input and a readout referenced to the same freely propagating path. It assumes stable asymptotic particles and a full response channel. A finite gravitating station does not automatically satisfy those conditions. The simpler algebraic cutoff bound needs much less.

## Two repairs for the signal pair

**Keep the original timing for one pair.** Divide the available tension between two preferred signal axes. At full calibrated capacity the stated cone tests and quantum requirements fix equal shares at leading order. Rotate the pair through 45 degrees and a delay appears. The [split law](Quantum.md) gives a concrete nonlinear realization. Additional assumptions are needed to force its entire nonlinear response.

**Keep a common clock for both polarizations.** Allow a delay but require both signal polarizations to propagate together. With a dynamical transverse material and a surviving oblique light mode, the response in the stated action class is forced to be

$$
 V(C)=\sqrt{\det(TI-C)} .
$$

Here $C$ contains the three independent spacetime contractions of two signal gradients. $T$ fixes the vacuum tension. No demand for maximum performance enters this derivation. The determinant form is known in physics. [Determinant](Determinant.md) derives it from the specified wave tests and gives the off-axis stability calculation. [Crossing](Crossing.md) puts both messages and a clock in a nonlinear Einstein solution with moving area. The incoming field directions can change without changing the gravitational solution.

## Three local predictions to tell them apart

The first two numerical columns give the leading delay per unit opposing energy times $T$ in a weak, flat, longitudinal trial. The last column is a **different** experiment. Prepare matched orthogonal null gradients at half the reference load in the original axes and measure both forward squared signal speeds, setting light speed to one.

| Candidate | Original axes | Axes turned 45° | Squared speeds |
|---|---:|---:|---|
| Original trace square root | 0 | 0 | 1/3 and 1 |
| Equal split | 0 | 1 | 1/9 and 1 |
| Determinant | 1 | 1 | 1/3 and 1/3 |

A single measurement can be misleading. At 45 degrees the two repairs agree on delay. At the original orientation the original model and the split agree on delay. The slower speed alone cannot distinguish the original and determinant. Use the paired observations. No laboratory data have been fitted or collected here.

## Put the material back

[The apparatus calculation](Apparatus.md) changes the verdict again. Let one of the two messages be a disturbance of the transmitting material itself. In the calibrated flat reduction, all three unmodified models predict the forbidden combination of exchange and zero delay for this new pair. The signal-only repairs were incomplete.

There is a direct test. Let $c_\perp$ be the vacuum speed of a signal travelling across the material in light units. Denote the low-energy forward phase slope by $\xi$ and the magnitude of the swap amplitude slope by $\zeta$. With the calibrated stiffness plus tension $H$, the model predicts

$$
 4H\xi=1-c_\perp^2,\qquad 8H\zeta=c_\perp^2.
$$

Eliminating exchange eliminates transverse signal stiffness. A partial interaction permits both a positive delay and a positive transverse speed. It preserves the delayed Einstein solution while changing the oblique wave count. A matrix argument controls metric causality under arbitrary tilts on the positive branch. Adding a third independent internal direction can break that guarantee. The internal directions here describe correlations in a particular action.

## What the earlier model still teaches us

* [Smooth](Smooth.md) allows arbitrary twice continuously differentiable dependence on all ten first-derivative contractions of four fields. Its strongest result uses undistorted opposite waves on prescribed changing metrics, a material calibration and two exactly light-speed modes over a range of tilted configurations. They force the old trace response on the connected regions specified there. The proof leaves one scalar ratio requiring calibration and gives an alternative that agrees throughout the calibrated range and differs beyond it. Neither repair retains those two generic oblique light modes.
* [Calibration](Calibration.md) removes a different assumption. Within the trace family the response can be identified over an interval by two ideal biased trials instead of assuming maximum performance. With the paper's illustrative error bars one endpoint limits the portion of a bias interval that could have lost at least 20% capacity to under 6.34%. A narrow loss can still hide.
* [Crossing §4](Crossing.md) replaces the old area floor. A product of two path lengths, a longitudinal spacetime area and a transverse area change satisfy a sharp inequality. Curved boundaries require readings along the boundary. The old four-corner protocol cannot simply be reused. Requiring a minimum propagation speed restores a positive lower bound on longitudinal area per product of signal lengths.

These results concern different sets of premises. The classical rigidity argument does not make the quantum conflict disappear. It identifies what must be reconsidered to resolve it.

## What would decide the issue

The zero-mode test restores moving material on a fixed metric. The quantum dynamics of the gravitating clock and the full medium still need to be checked together. Does the actual low-energy forward current of such an apparatus obey the prefix test with the predicted slope and exchange? A changed leading forward coefficient, inaccessible local controls, missing asymptotic states or a differently calibrated clock can break the inference. A mere choice of a more favorable time zero is not an explanation.

The enclosed proofs do not select all particles or constants, derive the Einstein or quantum postulates, establish a physical apparatus in our universe, or account for subjective experience. The 15 formal declarations cover specific mathematical steps. Analytical arguments, finite computational checks and proposed measurements are kept separate throughout.

[Proof and reproduction map](Checks.md) · [Formal dependency reports](Record-log.txt) · [File inventory](SHA256SUMS.txt)
