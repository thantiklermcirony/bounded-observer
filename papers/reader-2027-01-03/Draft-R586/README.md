# R586 · From measured switches to a law and a distance

**Bounded Observer · 2 January 2027 · Local research draft for independent review**  
[Plain guide](../Where-we-stand-R586.md) · [Interactive comparisons](../R586-links.html) · [Replay log](../R586-replay.txt) · [Previous edition](../Draft-R585/README.md)

Start with [two experiments](Experiment.md). One reveals a connection invisible to an ordinary return test. The other shows why measuring the entire predicted parity contrast can still leave the preparation undetermined.

## When does a model describe every exposed switch?

The first route uses a list of exposed switches. Test their algebra, find the factors, then test whether an unobserved system couples to them. If the tests pass, recover their common law and measure a graph distance in a separate experiment. No graph or list of interactions is specified. These steps assume finite quantum mechanics, specified instruments, controlled timing and a suitable full-rank preparation.

The second route uses one unusually informative switch and independent dimension and frequency bounds. It identifies a nondegenerate spectrum and state. [R585](../Draft-R585/Balance.md) used a different preparation promise and work tests. These routes have different prerequisites and cannot be counted as independent experimental confirmations.

| Question | Written result | Code | Values |
|---|---|---|---|
| Can three readings tell a common motion from a mixture? | [Three](Three.md) | [three.py](three.py) | [results](three.txt) |
| Is the accessible register closed under its own dynamics? | [System](System.md) | [system.py](system.py) | [results](system.txt) |
| How many interactions separate two controls? | [Distance](Distance.md) | [distance.py](distance.py) | [results](distance.txt) |
| Can one port recover an interacting system? | [Thermal](Thermal.md) | [thermal.py](thermal.py) | [results](thermal.txt) |
| Which experiment sees the connection? | [Experiment, section 1](Experiment.md) | [link.py](link.py) · [QASM](link.qasm) | [Aer](link.txt) |

## Which parts of the five-mode example are forced?

[Three](Three.md) gives a finite ideal test of the ten-direction law used in the previous edition. [Hidden](Hidden.md) then classifies all preparation differences invisible through four visits for that law. [Plan](Plan.md) recovers an arbitrary stationary state from 43 settings, with a rational check and an error estimate. The always-on device in [Clock](Clock.md) answers one of the four remaining questions. The generalized dynamics in [Sectors](Sectors.md) can change how many visits are needed.

| Question | Written result | Code | Values |
|---|---|---|---|
| What survives every four-visit experiment? | [Hidden](Hidden.md) | [hidden.py](hidden.py) | [results](hidden.txt) |
| How many scalar settings recover the entire stationary state? | [Plan](Plan.md) | [plan.py](plan.py) · [list](plan.json) | [exact check](plan.txt) |
| Can the 43 settings be run on the end of the chain? | [Protocol](Plan.md) | [sensor.py](sensor.py) · [example](sample.json) | [Aer](sensor.txt) |
| Can one sensor distinguish the alternatives? | [Experiment, section 2](Experiment.md) | [pointer.py](pointer.py) | [Aer](pointer.txt) |
| Can that sensor measure parity without a schedule? | [Clock](Clock.md) | [clock.py](clock.py) | [results](clock.txt) |
| How does mixing particles and holes change the first informative visit? | [Sectors](Sectors.md) | [sectors.py](sectors.py) | [results](sectors.txt) |

## Where the reasoning stops

A hidden clock initialized in a pure state can defeat inference from any fixed finite set of times. A larger connected device can defeat the one-port inference when the dimension ceiling is false. The graph metric depends on which local controls can be used. None of these tests makes the quantum substrate, an underlying spatial dimension or the Hamiltonian of our universe inevitable. All examples are calculations or local simulations. No external hardware or new observations of nature are included.

## Formal scope and replay

The principal results are written arguments. These Lean reductions cover parts of the reasoning, including the noncommutative interruption identity and the order at which a mirrored power series becomes nonzero. They do not constitute a formal proof of the entire physical model.

| Supporting statements | Lean file | Transcript |
|---|---|---|
| Signed read, interruption and conditional identities | [Three](Three.lean) | [log](Three-log.txt) |
| Projection and first surviving echo coefficient | [RecordLaw](RecordLaw.lean) | [log](RecordLaw-log.txt) |
| Masks, finite sums, inequalities and separation | [Steps](Steps.lean) | [log](Steps-log.txt) |

Unpack the directories together. Use Python 3.11.9 with NumPy 2.3.3 and assertions enabled. Run the second command from a matching Mathlib project with Lean 4.37.0-rc2 and replace the example path by the absolute path to the verifier.

~~~text
python -B path/to/Draft-R586/verify.py
lake env python -B path/to/Draft-R586/verify.py --strict --lean --qiskit
~~~

[Verifier](verify.py) · [SHA-256 manifest](SHA256SUMS.txt)

By default eight calculations run after inventory and digest checks. The full command compares all eleven numerical transcripts, checks warnings as errors in Lean and compares axiom logs. QISKIT_PYTHON may specify a separate interpreter. The replay used Qiskit 2.6.3, qiskit-aer 0.18.4, qiskit-qasm3-import 0.6.0 and NumPy 2.4.6 in that environment. Floating-point results can differ across platforms. The circuits are ideal simulations separate from the BO-QVC compiler audit.
