# R583 · What can a record identify?

**Daniel John Murray · 2 January 2027 · Local research edition**  
[Overview](../Where-we-stand-R583.md) · [Previous milestone](../Draft-R582/README.md) · [Short paper](paper/One-Missing-Spin.pdf) · [Interactive comparison](../R583-walls.html) · [Replay transcript](../R583-replay.txt)

The most consequential result here concerns the **difference between observing once on many fresh copies and observing repeatedly on the same one**. A second line asks what changes when laboratories can finally assemble a complete record. A third asks how an interior clock limits geometric inference.

## Reading order

| Question | Written result | Reproduction |
|---|---|---|
| Could perfect one-wait tomography miss an active part of the interior? | [Two exactly matched channels](Alias.md) | [2,592 checks](aliascase.txt) |
| What can a successful sequence actually fix? | [A sharp cap and a unique accessible generator at the energy optimum](Repeat.md) | [Matrix tests](reloadcheck.txt) |
| What if only the size limit is known? | [Two readings and a stability bound](Selection.md) | [Perturbations](reloadcheck.py) |
| How does absence of work constrain frequencies? | [Port-only extraction with finite pulses](Contact.md) | [Six-pulse cycle](contact.txt) |
| What can coordinated ports control? | [Passive ordering and one thermal scale on accessible blocks](Pool.md) | [Lie dimensions](pool.txt) |
| What does a qubit count tell us? | [First passage, local energy and time](Edge.md) | [Catalan counts](edge.txt) |
| Can we reject three-copy passivity using one port? | [291 trials with continuous random delays](Bridge.md) | [Power calculation](bridge.txt) |
| Can we use two fixed durations? | [479 trials with a calibrated drive](Drive.md) | [Exact error control](drive.txt) |
| Does coupling reveal how many qubits exist? | [Trees, loops and silent extensions](Room.md) | [Graphs](room.txt) |
| Can every proper group miss a difference? | [Conserved axes and the exact invisible subspace](Omission.md) | [Perturbations](omission.txt) |
| Does a last missing measurement have an energy consequence? | [First activation and optimal work](Walls.md) | [Exact sorts](walls.txt) · [Ideal Aer](paritylab.txt) |
| Can one travelling clock recover the interior? | [Geometric inversion and finite curvature resolution](Interior.md) | [Synthetic records](interior.txt) |

The capacity in Edge counts identical qubits. The capacity in Repeat counts steps on a ladder. The two size parameters and the assumptions on the hidden state differ. A volume of the universe cannot be inferred from either. The spacetime result assumes a metric class and is a separate inverse problem. No theorem here derives gravity from a quantum port.

## What was formalized

Six Lean files contain 29 named declarations with axiom reports. They handle parts of the written proofs. The full operator selection theorem, the all-time channel construction, the Lie control argument and the spacetime reconstruction have not been formalized.

| Part | Lean | Printed axioms |
|---|---|---|
| Omitted sites | [6 statements](Omission.lean) | [log](Omission-log.txt) |
| Activation | [5 statements](Activation.lean) | [log](Activation-log.txt) |
| Signed work | [3 statements](Cycle.lean) | [log](Cycle-log.txt) |
| Pulse conditions | [5 statements](Contact.lean) | [log](Contact-log.txt) |
| Tail and price inequalities | [5 statements](Reload.lean) | [log](Reload-log.txt) |
| Stability inequalities | [5 statements](Selection.lean) | [log](Selection-log.txt) |

## Reproduce locally

Unpack the whole review archive with its original names. Use Python 3.11 with NumPy 2.3.3 and assertions enabled. For the circuit check use Qiskit 2.6.3, Aer 0.18.4 and qiskit-qasm3-import 0.6.0. Set QISKIT_PYTHON to a separate interpreter if needed. For Lean, use the matching Mathlib environment with Lean 4.37.0-rc2. Run from a configured Mathlib checkout with the full path to the verifier.

~~~text
python -B path/to/Draft-R583/verify.py
lake env python -B path/to/Draft-R583/verify.py --strict --qiskit --lean
~~~

[Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [QASM](cycle.qasm) · [Circuit check](paritylab.py) · [PDF source](paper/paper.py)

The first command verifies every listed file and executes eleven Python checks. The second includes the ideal simulator, exact transcript comparison and six Lean runs with warnings treated as errors. Last-digit or simulator changes across installations can cause strict differences. Inspect any mismatch. The PDF is hashed, with standalone ReportLab source supplied for inspection. No hardware, cloud execution, measured experimental data or external peer review is claimed. Neither this circuit nor these proofs repair the separate BO-QVC level-2 fold tests.
