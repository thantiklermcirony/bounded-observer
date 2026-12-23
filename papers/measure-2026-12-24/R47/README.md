# Bounded Observer · R47

## Three crossings, one memory

**Working research · 23 December 2026 · Daniel John Murray's programme**  
[Try the experiment](index.html) · [Construction](Crossing/README.md) · [Physical cost](Crossing/Flux.md) · [What it cannot decide](Crossing/Scale.md) · [Verification](verify.py)

Can an observer inside an expanding universe write a record of that expansion while its own energy also gravitates? In one deliberately restricted quantum model, yes. This edition follows a single bit from preparation, through a changing background, into a separate memory. The universe in the calculation includes the detector energy and all four operations.

**First, a failure.** In the original example, waiting through the entire chosen expansion history gives a detector less than $1.8\cdot10^{-81}$ advantage over chance at identifying a hidden unit of load through the specified free dynamics. A reader given a pre-existing correlation with geometry has a different resource. The [information bound](Meter/README.md) distinguishes those two cases.

**Then a different question.** Let the detector accumulate a phase from the expansion itself. Two possible energy histories start and finish at the same energy. One changes level where the third line intersects it. When they meet, their relative phase determines the probability of writing one. The phase measures a weighted integral of inverse expansion. The apparatus never has to subtract two readings of the energy of the universe. It does require coherent interactions that are programmed to occur at particular volumes.

| Experiment inside the model | Probability of recording one |
|---|---:|
| Choose the first energy using the fitted history | Greater than $1-1.13\cdot10^{-10}$ |
| Halve both momentum and electric flux with the same timing | $0.14644661$ within $0.000010$ |
| Keep an ideal record of the path after the split | $0.5$ within $0.000010$ |

The first row is tuned. The second and third rows are controls. No physical apparatus has been tested. [The interactive display](index.html) interpolates the ideal response. The error bound is for the specified discrete experiments.

**The most revealing limit.** The same readings to this accuracy can come from two model worlds in which a rotor must jump nearly $1.74\cdot10^{46}$ steps or just two. The large difference is exchanged for a large change in volume and field normalization. An independently calibrated measurement of a single rotor's unit energy separates the two models. A single successful record cannot tell the observer which microscopic parameters produced it.

## Reading route

| Question | Result and where to check it | Inputs that matter |
|---|---|---|
| Can the stationary example describe the sky? | [Two radial bins](Sky/README.md) require a momentum ratio above 3.74 even in the stated four-error sensitivity box. A fixed function of conserved loads gives one. | Common comoving ruler, homogeneous geometry and momentum calibration |
| Can one field support records and a changing background? | [Model](Sky/Model.md) · [Two-moment proof](Sky/Bound.md) · [Small simulation](Sky/virial.txt). The chosen packet follows a fitted expansion in rms while its instantaneous squared-expansion slope today is twice the smooth reference slope. | A preferred common phase, positive vacuum term, very large occupation and a prescribed state |
| Does an integral of inverse expansion make sense quantum mechanically? | [Probe response](Sky/Distance.md) controls both the inverse and the integrated operator without commuting different times. | Isotropic radiation energy, an expanding branch and a choice of time |
| Can the instrument retain a result? | [Three crossings](Crossing/README.md) · [Window errors](Crossing/Windows.md) · [Short-pulse failure](Crossing/Simulation.md). A fourth operation writes a degenerate tag. | Three energy levels, calibrated couplings and a preparation |
| What must a replacement instrument pay? | [Electric modes and transfer bound](Crossing/Flux.md) · [Scale freedom](Crossing/Scale.md). A low angular harmonic at the stated cost cannot make the original transfer. | A chosen register, vacuum floor, budget, torus and normalization |
| Can these phases determine expansion? | [Resolution](Crossing/Resolution.md). A continuous family can determine a continuous history in the ideal limit. Any finite set leaves arbitrary point values possible under continuity and positivity alone. | Unwrapped phase, independent energy scale and control of errors |

## Other routes checked and their failure controls

These experiments answer different questions about what an internal observer is allowed to inspect. Their resources cannot be silently combined.

* [Uncertain exposure](Exposure/README.md) separates a stationary clock's correlations from a clock marginal that actually changes. Separate systems and one shared square root yield different results.
* [Stationary clock](Physics/README.md) · [Calibration](Physics/Calibration.md) · [Information already present](Leakage/README.md) · [Conditional phase](Leakage/Phase.md). With a fixed preparation, an allowed change of clock calibration can shift optimum success from chance to certainty. At a sharp total load, changing the source must leave detectable information in at least one of the two companion loads under the stated finite conditions.
* [Conserving readout](Readout/README.md) · [Several copies](Readout/Cyclic.md) distinguish energy conservation from lack of a reference angle. For the specified balanced comparison the optimal error with $m$ matched copies is $2^{-m}$.
* [Two signs](Parity/README.md) · [Optimal exchange](Parity/Optimal.md). With eight pairs and a supplied geometric parity bit, the elementary comparison is 99.8047% accurate in the model. Omitting preparation phases gives 50.1953%. A linear law can also reproduce the high score.
* [Vary the phase](Scan/README.md) · [Linear sensor](Scan/Linear.md) · [Weak composition](Scan/Weak.md). Two source settings force an affine calibrated reading on the tested levels under ideal saturation. The square root follows under a square calibration or a further composition premise. Recalibrating the reader can hide a change of law.
* [Physical limit and controlled reference](Meter/README.md). A shared reference could read the hidden bit at a very high interaction cost. The ordinary free evolution cannot supply that comparison.

## Where this leaves the programme

The calculation starts after choosing a spatially flat homogeneous torus, gravitational action, quantization and a time coordinate. It does not derive spatial flatness or the dynamics from boundedness. The distance comparison uses late data already used to choose two coefficients. Its reference expansion is shared with a flat matter and cosmological constant model. It supplies neither a new astronomical detection nor a formation mechanism for the sound ruler. The [data note](Sky/README.md) links the DESI source and both archived numerical inputs.

The next physical question is whether local interactions can supply the flux transfer and coherent switches without reading the total volume. The free field strengths in the example cannot do this. A successful replacement should identify its energy and momentum budget, recover the two controls and retain the final tag. The independent energy calibration should be kept separate from fitting the expansion. Particle selection, inhomogeneous gravity, the origin of living observers and subjective experience remain open.

## Reproduction

From this directory with Python 3.12 and NumPy 2.3.5 run the first command. The second also requires Node and Lean 4.37.0-rc2 with Mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e available on the Lean search path.

~~~text
python -B verify.py
python -B verify.py --lean --display
~~~

The verifier checks the SHA-256 inventory, Markdown and HTML file links and all 14 Python calculations. The archive must be extracted without changing line endings. The [display check](demo-check.js) tests the numerical readouts and controls. The optional Lean run checks both formal sources with warnings treated as errors and compares their axiom logs.

| Formal source | Scope |
|---|---|
| [Reading.lean](Reading.lean) · [Log](Lean-log.txt) | 21 statements on phases, saturation, stability, composition and finite identification |
| [Passage.lean](Crossing/Passage.lean) · [Log](Crossing/Lean-log.txt) | 14 statements on the crossing geometry, energy factors, amplitude and scale algebra and final scalar error |

The 35 statements use only the listed standard Lean axioms. They cover selected mathematical steps. The operator estimates, physical reductions and interpretation are written arguments. Integer and fraction computations check enclosures, while small matrix simulations and distance residuals use floating point. The Background folder supplies supporting texts with unavailable archive links labelled. The separate manuscript, correspondence and submission files are outside this package.
