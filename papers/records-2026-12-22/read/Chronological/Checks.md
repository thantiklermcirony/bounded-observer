[All studies](../../ORDER.md) · [Original source](../../collection/Chronological/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce chapter 16

[Guide](README.md) · [Verifier](../../collection/Chronological/verify.py) · [Manifest](../../collection/Chronological/SHA256SUMS.txt) · [Prior checks](../Finite-Memory/Checks.md)

Extract all sixteen folders together. From Chronological, with assertions enabled, use Python 3.12. The test environment used 3.12.14.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

For a fresh compilation put Lean 4.37.0-rc2 and compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the search path.

    python -B verify.py --lean

For the earlier replays as well, allow several gigabytes and run

    python -B verify.py --lean --previous

The packaging comparison preserves all 560 entries of the preceding edition byte for byte against SHA-256 3b7c79783599278183ed4de853a8e03788657b98c5686fd2b5f40787ae9b12ac. The new verifier checks every listed file hash, this chapter's local link targets, the new axiom report and six new calculations against their saved text. Floating-point output can vary across platforms. Prior counts plus this chapter give 411 selected Lean statements and 122 calculation replays. These figures describe coverage.

## Calculations

| Source and log | Scope |
|---|---|
| [sequence.py](../../collection/Chronological/sequence.py) · [log](../../collection/Chronological/sequence.txt) | Resolvent derivative identity, positive remainder and comparison of rates for 144 sampled spectra. Sequences of 12 noncommuting rotations in 240 trials. A correlated two-gate average compared with direct integration. |
| [spin.py](../../collection/Chronological/spin.py) · [log](../../collection/Chronological/spin.txt) | One-spin majority law, Gaussian integrals, power limits, optical survival and 33 independent comparisons against Gaussian quadrature of the full binomial law with ties. |
| [localtest.py](../../collection/Chronological/localtest.py) · [log](../../collection/Chronological/localtest.txt) | Exterior compensating distribution, row integral, access windows, uniform write, endpoint taper and radiation cost. |
| [interval.py](../../collection/Chronological/interval.py) · [log](../../collection/Chronological/interval.txt) | Uniform write by frequency and position integration, exact coefficient, finite bounds, log cross-ratio invariance, symmetry and tilted moments on a closed profile. |
| [clocktest.py](../../collection/Chronological/clocktest.py) · [log](../../collection/Chronological/clocktest.txt) | Discrete phase clock, rational enclosure of the spectral rate, broadband error and area estimates. |
| [contrast.py](../../collection/Chronological/contrast.py) · [log](../../collection/Chronological/contrast.txt) | Common and independent angle noise, Gaussian quadrature and proposed simultaneous acceptance intervals. |

The [interactive comparison](../../collection/Chronological/index.html) is local. Its control logic was tested using a simulated document with all nine dimensions checked against the spin log, plus 89 slider positions checked for reflection symmetry and minimum at the center. Browser rendering was not visually inspected. Numerical examples are model outputs, with no measured experimental inputs. Only specified rational enclosures are certified bounds on roundoff.

## Formal scope

[Sequence.lean](../../collection/Chronological/Sequence.lean) has 17 statements. Its [axiom report](../../collection/Chronological/Sequence-log.txt) records dependencies. Compilation treats warnings as errors. The high, low and mixed lemmas prove the pairwise inequalities in (3) of [Pass](Pass.md) after scaling the high threshold to one. traceSum combines stage costs under the supplied telescoping hypotheses. readerError proves the last numerical implication for both rank cases from explicit hypotheses. Other statements include the qubit inequality, optical margin for the growing spin, the double-angle comparison and the rational cross-ratio identity.

The spectral theorem, matrix evolution, monotonicity and integration steps, asymptotic limits, spin model, quantum field theory, modular operators, clock construction and physical identification are outside this formal proof. [Interval](Interval.md) links the exact external mathematical results it uses. A consistent replay does not establish empirical truth.
