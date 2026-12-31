# What the proof checker established

**R518 · [Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Target list](comparator.json) · [Questions](Questions.in)**

## Direct result

[Inside518.Bridge.experiment](Bridge.lean) takes the finite R514 device, a positive linear step, three four-record frames, a neutral square identity, four calibrations of signed combinations and a control mean of one quarter. It concludes the lower bound 13/24 on the specified affine function of the twelve comparison readings. [Settings.lean](Settings.lean) defines their signs, weights and the remaining calibrations. The conversion to a trial probability requires normalized preparations, sign probabilities given by the comparator, a weight-preserving step, independent sampling and a common action. The Lean statement is algebraic.

| Module | New Lean declarations | Scope |
|---|---:|---|
| [Mirror](Mirror.lean) | 5 | Nonnegative pairings on four frames, the bound and reduction to R514 |
| [Ray](Ray.lean) | 2 | Physical endpoint from a given square relation and positive starting radius |
| [Bridge](Bridge.lean) | 3 | Frame mixtures, production of the endpoints, direct experimental inequality |
| [Certificate](Certificate.lean) | 7 | Sharp projection test, scalar margins on the four-source data and a Schmidt coefficient estimate |
| [Memory](Memory.lean) | 7 | Vanishing mixed defect from tested positivity, commutation, two versus three preserved coefficient rules |
| [Guard](Guard.lean) | 4 | Three joint readout estimates assuming the specified products and square bounds, both abstract and R514 forms |

The inherited declarations are 27 in [R510](Base510.lean), 15 in [R512](Faces512.lean), 50 in [R514](Inside.lean) and 15 in [R517](Trine.lean). The R512 source is provided here under a distinct filename. The 135 declarations include these 107 inherited results. Settings contains definitions only.

**Written proofs.** Neither the classification theorem nor the full four-record reconstruction has been formalized here. The single-triangle calibration of the four extra combinations, the full map inequality, the equality proof's matrix assumptions, the all-input return rate, the sampling guarantees and the physical interpretation are also written arguments. No number of compiled declarations can certify that an apparatus satisfies the hypotheses.

## Replay

Use Python 3.11 with NumPy, with assertions enabled. The local verification used NumPy 2.3.3. From this directory run

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

The last command requires a prepared Lake environment with Lean 4.37.0-rc2, built Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e, leanexport, con-leche and con-ron on the toolchain path. External dependencies are outside the package. [verify.py](verify.py) checks the manifest, links and saved axiom reports and can rebuild in a temporary directory. [compare.py](compare.py) compares kernel exports against the explicit 28-target file and tests changing the last bound from 13/24 to 14/24. The question templates contain placeholders used only to supply comparison targets. They never enter the solution imports. The two comparison tools check the solution against those statements. They are software checks, separate from independent scientific peer review.

| Reproduce | Output |
|---|---|
| [Four-source algebra](four.py) | [Dimensions and countermodels](four.txt) |
| [Reference and mirror](protect.py) | [Sharp examples and numerical checks](protect.txt) |
| [All-input motion](orbit.py) | [Plane and transverse checks](orbit.txt) |
| [Weaker reference](rival.py) | [Failure of a joint extension](rival.txt) |
| [Prospective trials](trials.py) | [Exact probability cutoffs](trials.txt) |
| [Inherited face checks](faces.py) | [Rank-three calculations](faces.txt) |

AI tools assisted with the mathematics, coding, internal checks and writing. No hardware experiment, independent review or claim of priority is reported.
