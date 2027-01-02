# R600 · A record in three dimensions

**Local research edition · 2 January 2027 UTC · Conditional mathematical results**

[Short paper](../R600-paper/A-Room-for-a-Record.pdf) · [Plain-language overview](../Where-we-stand-R600.md) · [Interactive comparison](../R600-room.html) · [Strict replay](../R600-replay.txt) · [Previous edition](../Draft-R599/README.md)

## Start with one question

When an observer writes a number into matter, the writing itself affects the surrounding world. Can the observer keep a quantum record without that disturbance revealing the number? R599 gave an obstruction when only the length of the room grows. Here the width and height grow too. In the specified projected model, the loss of phase coherence can now fall inversely with volume. A large part of the calculation concerns how this conclusion could fail.

| Read in order | What is established on paper | What to check first |
|---|---|---|
| [Room](Room.md) | Matching powers for the optimal referenced loss in the three-dimensional model | Pressure projection, uniform packet and physical time |
| [Transverse](Transverse.md) | Oblique response through the full writing interval, including a cancellation at one angle and two shifted copies | Launch constraints, symplectic pairing and estimates over harmonics |
| [Ratio](Ratio.md) | A dimensionless three-frequency test separating all six gases in the long-wave limit | Detector gains, orientation, finite-wavelength error and the two shifted lines |
| [Coherent](Coherent.md) | One recovery with noncommuting displacement noise, using neighboring flips | The operator estimate and cubic cancellation in sections 3 to 7 |
| [Projection](Projection.md) | Finitely many canonical pairs can implement the measured response with bounded size scaling | Analytic dependence and regulator choice |
| [Discrete](Discrete.md) | A second construction for classical correlated phase noise, with a converse even without uniform noise | Spectrum and logical calibration |
| [Support](Support.md) | A small list of arrangements cannot suffice under a lower noise bound | Two independent pointer factors |
| [Slice](Slice.md) | With the given 31 letters, degree 15 is the sharp limit for one polynomial error space | Enormous sufficient area and fixed-sum templates |

The main three-dimensional argument assumes the six backgrounds, the material action, its clock, the initial canonical chart and state, fixed spatial bandwidth, the quadratic nonconstant evolution and unrestricted joint recovery. The pressure coupling uses a positive filter. A sharp-cutoff counterexample is retained in Room. There is no nonlinear remainder bound uniform at the recovery accuracy. The analysis neither selects these physical inputs from first principles nor verifies them experimentally.

## Reproduce the numerical checks

Keep sibling folders R595 through R599 beside this folder. Use Python 3.11.9 with NumPy 2.3.3 and SciPy 1.16.2. For the formal checks use the matching Mathlib environment and Lean 4.37.0-rc2. Leave Python assertions enabled. Allow several minutes for the interval calculations with up to three worker processes and for Lean.

    python -B verify.py
    python -B verify.py --strict --lean

The verifier checks the manifest, pinned dependencies, and six Python calculations. Strict mode requires exact equality with local transcripts, including floating diagnostics. [Transfer](../Draft-R599/Transfer.md) specifies the binary64 assumptions of the angle calculation.

| Calculation | Transcript | Scope |
|---|---|---|
| [angles.py](angles.py) | [Odd lines](angles.txt) | 250 carrier harmonics on each of six trajectories |
| [coherent.py](coherent.py) | [Complex Gram](coherent.txt) | Fourier normalization, cubic estimates and small quantum channels |
| [transverse.py](transverse.py) | [Launch](transverse.txt) | Interval response at 0 and 4, forward comparison, 216 launch tests |
| [ratio.py](ratio.py) | [Gas ratios](ratio.txt) | Sharp error budget and 324 leading-order calibration checks |
| [discrete.py](discrete.py) | [Real noise](discrete.txt) | Two charge routes and covariance estimates |
| [slice.py](slice.py) | [Finite letters](slice.txt) | Pressure cost, interpolation, common moments and partial access |

The 43 supporting Lean declarations are in [Transport](Transport.lean), [Transverse](Transverse.lean), [Discrete](Discrete.lean), [Slice](Slice.lean) and [Ratio](Ratio.lean). The main continuum and quantum information theorems remain analytical arguments. The PDF and its rebuild script are separately hashed.
