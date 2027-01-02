# R589 · Readers inside the law they measure

**Bounded Observer · Local research edition · 2 January 2027**  
[Plain guide](../Where-we-stand-R589.md) · [Three experiments](../R589-reader.html) · [Strict replay](../R589-replay.txt) · [R588](../Draft-R588/README.md)

Start with [When the travelling reader needs its own memory](Record.md). A dynamical difference hidden from every separate Z reading can become a necessary record in a finite observer under the same total Hamiltonian. A second line of work asks whether exchanging records can determine the geometry of the paths and the clock itself. The two results use different assumptions. They have yet to be realized together in one model of moving observers.

## From an unknown law to a useful record

| Question | Result and assumptions |
|---|---|
| [Can a single contact see a spin’s direction?](Pointer.md) | One extra two-state system suffices at every calibrated tilt with both longitudinal and transverse components. The time cost grows like the inverse smaller component. The coupling uses only Z on the target, including a known bias. |
| [Can a reader move between the targets?](Travel.md) | The unknown free dynamics remain on. One time-independent 256-edge path gives a rigorous worst score just over 99.09815%, counting every absence. The path and its bandwidth are supplied. |
| [Does the observer actually need the stored bit?](Record.md) | With a stationary memory the same path gives at least 98.04% across an interval. For initially mixed targets and no new queries, eliminating the local distinction caps the best global decision at 78%. |
| [Can the target be restored?](Reference.md) | Extra control axes permit exact return of arbitrary target states. In the specified two-branch class the shortest time is $\pi/2$ and the two-spin minimum interaction action is $\pi\sqrt6/2$. A common pulse conserving both additive free energies cannot read the sign. |
| [Can output symbols calibrate an unknown reader?](Interior.md) | A four-level instrument with fresh blanks admits finite, exact self-calibration. A shorter test excludes complete measure-and-prepare replacement under an error budget. A larger hidden memory can imitate any finite record tree without a dimension cap. |

A sign sensor and a state-parity instrument perform distinct operations. The self-calibration theorem is demonstrated on its own instrument. It has not certified the 256-edge reader from its data.

## From reciprocal records to clocks

| Question | Result and assumptions |
|---|---|
| [What microscopic condition would suffice?](Rings.md) | For a labelled finite Hamiltonian, isolated chordless rings with zero thermal phase slope at one positive temperature characterize a diagonal real gauge. With reciprocal port access this suffices for symmetric transmission. Whole-machine equilibrium alone fails. |
| [Which journeys force one cone?](Common.md) | Under affine translations, convex earliest-arrival cones and regularity, ties of reversed triangles and mixed-signal round trips at rest and a spanning set of drifts force one Lorentz cone. Untested directions retain precisely described freedom. Finite data give approximate tests. |
| [Can one calibrate time by order?](Echo.md) | In this cone model seven ties among five rays fix two echo multipliers with incommensurate logarithms. Complete paired returns determine affine time up to scale inside a bounded window. Finite records give brackets. |

The crossing from a finite detector to this geometry would require **moving internal assemblies** with a derived travel law and matched access at both ends. A stationary receiver alone cannot establish that. Common-cone kinematics leaves interacting boost symmetry, curvature, gravity, particle content, initial conditions and subjective experience open.

## Reproduce the edition

| Verification | Source | Output |
|---|---|---|
| Direct sensor and tilt families | [pointer.py](pointer.py) | [log](pointer.txt) |
| Scheduled triples, Qiskit and Aer | [triple.py](triple.py), [same](same.qasm), [opposite](opposite.qasm) | [log](triple.txt) |
| Path propagation including missing contacts | [travel.py](travel.py) | [log](travel.txt) |
| Integer enclosure for the finite path | [certify.py](certify.py) | [log](certify.txt) |
| Stored record and time window | [window.py](window.py) | [log](window.txt) |
| Exact-return detectors and conservation | [reference.py](reference.py) | [log](reference.txt) |
| Unknown reader and dimension tests | [interior.py](interior.py) | [log](interior.txt) |
| Thermal slopes, cancellations and reversal | [rings.py](rings.py) | [log](rings.txt) |
| Moving signals and nonquadratic controls | [common.py](common.py) | [log](common.txt) |
| Clock from arrival order | [echo.py](echo.py) | [log](echo.txt) |
| Pointer matrices and spectral phases | [Pointer.lean](Pointer.lean) | [7 declarations](Pointer-log.txt) |
| Metric bounds on memory | [Witness.lean](Witness.lean) | [6 declarations](Witness-log.txt) |
| Propagation from a spanning set | [Reversal.lean](Reversal.lean) | [5 declarations](Reversal-log.txt) |
| Echo polynomial and rational obstruction | [Echo.lean](Echo.lean) | [7 declarations](Echo-log.txt) |

The 25 Lean declarations cover the stated algebra and implications. The spectral interpretation, interval verifier, physical circuit, continuous geometry and empirical premises are outside those checks. The path certificate uses integer arithmetic with an accompanying error proof. All physical examples are synthetic.

Unpack the directories together. The basic check uses Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. For full strict replay, use a matching Mathlib project with Lean 4.37.0-rc2 and the absolute path to the verifier. QISKIT_PYTHON can point to a separate interpreter. The circuit replay used Qiskit 2.6.3, qiskit-aer 0.18.4, qiskit-qasm3-import 0.6.0 and NumPy 2.4.6. Floating-point text can vary by platform. No hardware or provider is required.

~~~text
python -B path/to/Draft-R589/verify.py
lake env python -B path/to/Draft-R589/verify.py --strict --qiskit --lean
~~~

[Verifier](verify.py) · [Manifest](SHA256SUMS.txt)
