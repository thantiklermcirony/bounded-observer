[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Slice/Replay.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproducing the quantum clock results

[Guide](README.md) · [Verifier](../../collection/Quantum-Slice/verify.py) · [SHA-256 list](../../collection/Quantum-Slice/SHA256SUMS.txt) · [Earlier results](../Record-Law/Replay.md)

Extract the four directories together. Open [index.html](../../collection/Quantum-Slice/index.html) for the local comparison. Run the commands below in Quantum-Slice. The replay environment used Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. Use a Python environment with assertions enabled.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py --previous

The verifier checks manifest entries relative to the parent directory, link targets, the archived Lean logs and numerical outputs. The current manifest excludes itself. Different library versions or platforms can produce differences in numerical formatting. Investigate these before relying on a changed result.

## Formal checks

Use Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and the built dependencies on the Lean search path. The toolchain and packages are external. Run

    python -B verify.py --lean --previous

Omitting the previous option limits the replay to this edition. Individual files can also be copied to a configured Mathlib project and checked there, for example with **lake env lean -DwarningAsError=true Relative.lean**.

| Source | Printed statements | Scope |
|---|---:|---|
| [Branch](../../collection/Quantum-Slice/Branch.lean) · [log](../../collection/Quantum-Slice/Branch-log.txt) | 4 | Clock root, sign, scale conversion and background allowance |
| [Readout](../../collection/Quantum-Slice/Readout.lean) · [log](../../collection/Quantum-Slice/Readout-log.txt) | 5 | Two-time bound, slope conversion, load combination, fourth power and endpoint ordering |
| [Relative](../../collection/Quantum-Slice/Relative.lean) · [log](../../collection/Quantum-Slice/Relative-log.txt) | 5 | Common shift, rotation, reciprocal costs and pair inequalities |
| [Current](../../collection/Quantum-Slice/Current.lean) · [log](../../collection/Quantum-Slice/Current-log.txt) | 10 | Cubic coefficient, curl factor, inverse derivative algebra, polynomial derivative and three-zero test |
| [Edge](../../collection/Quantum-Slice/Edge.lean) · [log](../../collection/Quantum-Slice/Edge-log.txt) | 6 | Edge splitting, energy inequality, trigonometric and derivative obstruction |

These **30 statements** add to 88 previously recorded in the three older folders. The reports give axiom dependencies. They do not formalize the complete papers. In particular the continuum limits, quantum operator domains, field commutators, gauge interpretation, statistical assumptions and link to measurements require separate review.

## Calculations

| Program | Output | Checks |
|---|---|---|
| [resolution.py](../../collection/Quantum-Slice/resolution.py) | [log](../../collection/Quantum-Slice/resolution.txt) | Archived radial summaries, covariance bound, independent norm calculation, early extension, multiple frames, time conversion and compact windows |
| [mesh.py](../../collection/Quantum-Slice/mesh.py) | [log](../../collection/Quantum-Slice/mesh.txt) | Three-dimensional tensor variation, alternate trace and oscillating scalar |
| [reducecheck.py](../../collection/Quantum-Slice/reducecheck.py) | [log](../../collection/Quantum-Slice/reducecheck.txt) | Exact two-centre contractions for six metric pairs |
| [rodlimit.py](../../collection/Quantum-Slice/rodlimit.py) | [log](../../collection/Quantum-Slice/rodlimit.txt) | Moment certificates and smooth reduced metric example |
| [split.py](../../collection/Quantum-Slice/split.py) | [log](../../collection/Quantum-Slice/split.txt) | Separation, reflection, tilted response, high-precision test and four-free-field constraints |
| [stencil.py](../../collection/Quantum-Slice/stencil.py) | [log](../../collection/Quantum-Slice/stencil.txt) | Material derivatives, five and six radii, multiple orders and square-root coefficients |
| [edges.py](../../collection/Quantum-Slice/edges.py) | [log](../../collection/Quantum-Slice/edges.txt) | Link identity, frequency estimates, state witness and failed spatial shift |
| [conformal.py](../../collection/Quantum-Slice/conformal.py) | [log](../../collection/Quantum-Slice/conformal.txt) | Oscillator algebra, ordering correction and phases |
| [band3.py](../../collection/Quantum-Slice/band3.py) | [log](../../collection/Quantum-Slice/band3.txt) | Exact finite rank and hidden frequencies |

The nine programs and 22 older ones include examples, related checks and reanalyses of overlapping data. They are not 31 independent experiments. The interactive chart recomputes the late limit from six fixed radial entries and the displayed assumptions. Its precision is for illustration. Use the numerical replay for inference.
