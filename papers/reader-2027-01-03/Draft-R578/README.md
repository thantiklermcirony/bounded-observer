# R578 · Can clocks choose a common geometry?

**Daniel John Murray · Bounded Observer · 2 January 2027 · Local research edition**

[Plain-language overview](../Where-we-stand-R578.md) · [Previously in R577](../Where-we-stand-R577.md) · [Run the checks](#reproduce)

Two physically different questions drive this edition. If different kinds of wave serve as clocks, when must they share a geometry? And how much of that common law could a finite observer actually establish from the records it can keep?

## Read in this order

| Step | Result | What is supplied |
|---|---|---|
| 1 · [Relative clock rates](Rates.md) | One scale-free spectral comparison forces a common quadratic propagation law. One more sign condition can select three accessible kinetic dimensions. | A finite, centred, affine Hermitian generator, full rates or extra calibration for zero modes, and a reliable inventory of controls for the dimension test |
| 2 · [Exact number of settings](Few.md) | With at most $k$ distinct kinetic eigenvalues, the worst case needs $2k-2$ nonzero tilt settings. A positive quadrature construction defeats any smaller design. | Exact scalar-only access and unrestricted rest matrix, with the derivative convention in the paper |
| 3 · [Complementary measurements](Dual.md) | Two opposite settings suffice for arbitrary nonzero rest masses with a second reading. Errors give quantitative bounds. | Two calibrated observables and invertible rest matrix for the complete statement |
| 4 · [A finite record](Record.md) | A two-copy exchange detector can recognize the same equality without an inverse. Rare outcomes can make the measurement expensive. | Filters, reference pairs and coherent comparisons |
| 5 · [Propagation](Front.md) | A finite comparison of amplitudes in a periodic walk fixes a pulse metric and a limiting speed threshold. | Homogeneity, unwrapped translations, a scalar recurrence and suitable launches |
| 6 · [Full walk](Rigid.md) and [stability](Stable.md) | In the fixed architecture, one entangled launch and two spatial comparisons determine the finite-range completion. A stronger coherent measurement has a sharp small-error exponent $3/7$ in the specified regime. | The first-step target, reference spin and access to the required spatial amplitudes |
| 7 · [Photons](Bursts.md) | A specific extension to light gives a directional delay test with a lower limit independent of the unknown grid orientation. | A photon identification, cosmological transport and source-lag assumptions absent from steps 1–6 |

These are connected conditional results. One may obtain the same gain identity from either the affine clock comparison or the periodic propagation experiment. The first-order limit is where the two descriptions can meet. A finite-spacing walk has corrections to that limit. It also has a different massive front in the example, which rules out equating the two descriptions at all energies without further work.

## What the observer can miss

* [Repeating a scrambled motion](Recall.md) gives a quantitative alternative between a quaternion action, a persistent invariant and a slow correlation. Identifying these controls with all physical motions remains an assumption.
* [Coherent comparisons](Locality.md) and [directional speed](Transport.md) constrain hidden transport with different access requirements. [Testing the reachable space](Frame.md) handles an unknown ambient dimension and exhibits a hidden clock that spoils an unjustified idle assumption.
* [Agent 3 and the instrument](Collaboration.md) includes the repaired exported circuit, the native simulator failure, and a checked replacement for terminal readout. [Targeting the hidden walk](Angles.md) reports an independent finite decision, its limitations and the cost of a paired control.
* [Sky inputs](Sky.md), the [trial rotation](Orientation.md) and [integer enclosure](cover.py) separate observational assumptions, an attainable fit and the all-orientations bound. These use previously published data, with no new telescope or device measurements.

## What Lean checks

| Source | Verified statements | Remaining written steps |
|---|---:|---|
| [Rates.lean](Rates.lean) · [log](Rates-log.txt) | 5 | The polynomial interpolation and root count are formal. The clock-to-polynomial reduction, spectral theorem application and sharp sampling result are written. |
| [Mass.lean](Mass.lean) · [log](Mass-log.txt) | 4 | Hermitian trace residual, anticommutation, dispersion square and fourth-pulse reversal are formal. Identifying the physical pulses remains a hypothesis. |
| [Dual.lean](Dual.lean) · [log](Dual-log.txt) | 2 | The two matrix proportionalities give the square law formally. Obtaining those proportionalities from measured equality and the stability estimates are written. |

The eleven declarations use the standard axioms reported in the transcripts. The whole physical inference is not a single Lean theorem. The remaining proofs, numerical methods and interpretations require independent scrutiny. AI assisted with research, coding and checks. This is a working edition without independent human peer review.

## Reproduce

Keep the sibling directories in the review archive. The ten archived exported circuits live in R577-Circuit-followup. Use the [verifier](verify.py) with [the manifest](SHA256SUMS.txt). It runs 13 Python checks by default and three more with Qiskit. The strict flag requires the recorded numerical environment for byte-identical transcripts. Without it all numerical assertions run and differences in printed values are reported. Keep the extracted directory free of additional files.

~~~text
python -B verify.py --strict
python -B verify.py --strict --qiskit
lake env python -B /path/to/Draft-R578/verify.py --strict --qiskit --lean
~~~

The numerical checks used Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. The quantum checks used Qiskit 2.6.3, qiskit-qasm3-import 0.6.0 and Aer 0.18.4. Set QISKIT_PYTHON to a separate Python executable if needed. Use a built Mathlib environment with Lean 4.37.0-rc2 and Mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e. No provider access is needed. [Complete replay](../R578-replay.txt).

## What would close the next gap?

Derive an operational reason why an observer built from the same waves must satisfy the comparison, or exhibit a self-maintaining observer in a world where the comparison fails. Requiring a finite record alone has not selected this law. A surviving unequal-speed example would preserve the conditional theorem and defeat the stronger necessity claim. Interactions, particle content and constants, a dynamical spacetime, cosmological history, life and subjective experience remain unresolved.
