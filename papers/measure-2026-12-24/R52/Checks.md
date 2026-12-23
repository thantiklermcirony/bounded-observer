# R52 · What is verified

[Research guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

From this folder use Python 3.12 with NumPy and assertions enabled. The verifier does not install dependencies or modify source files.

```text
python -B verify.py
python -B verify.py --full --lean --display
```

The quick run checks the file set, digests and local document links. It runs the arithmetic checks, small matrix experiments, sampling tests, inverse calculation and other Python checks except the long integrations. The full run additionally regenerates both load histories at three resolutions, regenerates the [input table](observations.csv) from the [solver](solve.py), compares it numerically and uses the inferred parameters to integrate the second load from launch. Individual scripts and reference transcripts are beside each other. Floating-point displays can vary across platforms. A note about a changed display is separate from a failed assertion.

- The time integrator uses the rotating basis and work identity in [the proof](Bound.md). The three meshes are a numerical check, not an interval enclosure of an ODE.
- The analytic guarantees on exact parameter boxes and the early and late probabilities use separately checked inequalities. [The local certificates](Branch/local.py) verify rational upper envelopes for the event probabilities, using the prior moment estimate. No giant Hilbert space was numerically simulated.
- The [four-site replay](Loops/check.py) independently integrates generator eigenvalues and checks rational inequalities bounding phase errors. The [correlation test](Loops/correlate.py) checks both the phase inequalities and a matched pair of environments. The [many-copy test](Loops/many.py) uses the exact exterior energy weights with numerical time integration.
- The [two](index.html) [displays](Loops/index.html) are offline HTML. The display switch adds their Node.js checks. Run the individual checks with `node test.js` and `node Loops/test.js`.

The Lean switch requires Lean 4.37.0-rc2 with Mathlib revision `6ab08a033f29692d52a38863426c26b85ddbd89e` compiled on the Lean search path. Lean is run on source with warnings treated as errors. The tool checks the named theorem counts, compiler reports and reported axioms.

| Formal coverage | Theorems | Report |
|---|---:|---|
| [Inverse, work, rank and coefficient algebra](Trace.lean) | 11 | [Log](Lean-log.txt) |
| [Gap, norm and readout estimates](Branch/Reader.lean) | 8 | [Log](Branch/Lean-log.txt) |
| [Closed path and positive weighted defects](Loops/Loop.lean) | 7 | [Log](Loops/Lean-log.txt) |

The Hamiltonian construction, gravitational reduction, evolution estimates, projection and pulse comparisons, derivation of the local probability bounds and graph power expansions include written mathematical arguments. A clean formal check of these 26 statements cannot certify the full derivations or make their premises empirical facts.
