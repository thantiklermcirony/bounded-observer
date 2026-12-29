# What has to exist for someone to recover a past event?

**Daniel John Murray · Bounded Observer programme through R406 · 30 December 2026 · Local review edition**

[Read the proofs](Draft-R406/README.md) · [Replay](R406-replay.txt) · [Previous overview](Where-we-stand-R405.md) · [Public edition through R362](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md)

## What changed

Suppose a machine gives you a perfectly entangled pair of qubits and at the end every part of the machine you can inspect looks as it did before. Is it ready to do it again? It can have used up a real resource even when the local readings agree exactly. The resource may lie in how the machine was prepared together with the future inputs. To test that explanation you must be able to replace those inputs independently.

That observation connects the physical cost of keeping a record to the central question of this programme. An observer has to be assembled, supplied and maintained inside the very world the observer is trying to understand. We cannot assume that the reader, its clock, its memory, its reference partners and the source of the next input are permanently available for free. R406 works this out in finite quantum systems where different readings have precise probabilities.

## Three ways to tell the difference

**1. Compare the next outputs with the earlier inputs.** The [previous paper](Draft-R405/Return.pdf) gave an exact return at the minimum memory size. [Return](Draft-R406/Return.md) now includes error. Prepare each probe as half a maximally entangled pair and retain its partner. Four internal states, a closed unitary repeated at every call and a first singlet probability at least 99.9% together imply at least 94.59% on a joint test of the first pair and two delayed returns after one common correction. [A test without learning the correction](Draft-R406/Parity.md) checks a weaker consequence. A device with eight states can pass the initial test perfectly and score only 62.5% on the latter comparison. The first observation does not prove the four-state premise.

Now throw away the earlier partners. Under the same fresh mixed input conditions, the entire later output stream on its own stays within trace distance 0.001 of complete disorder on every finite prefix. This follows in [Supply](Draft-R406/Supply.md). The two predictions fit together. A joint comparison can be almost certain when the part a second reader keeps looks almost random.

**2. Look for energy levels or for an input dependency.** Suppose the memory is stationary before use, all inputs are independent and fully mixed, and the repeated gate conserves the total bare energy. For a four-state memory a singlet probability above three quarters demands a particular energy spectrum. The middle energy must occur twice. The other two energies must be one carrier gap above and below it. A Gibbs memory cannot even exceed one half. Those are testable exclusions in [Energy](Draft-R406/Energy.md). A register commuting with the energy and a register in thermal equilibrium need not have the same populations.

[Capacity](Draft-R406/Capacity.md) gives necessary and sufficient counts by energy for constructing a gate giving a prescribed number of perfect pairs with independent full-rank inputs. Doubling the number of pairs from one to two raises the minimum memory dimension from four to sixteen at a pure initial energy. Two pairs can instead cost four with initial correlations and different gates on alternating contacts. [Loans](Draft-R406/Loans.md) traces the consumption of correlations. [Contact](Draft-R406/Contact.md) shows that one repeated conserving gate in four dimensions cannot achieve those two perfect pairs even with initial correlations. A clock controlling the alternation would have to be counted.

**3. Save different partners of the same stream.** In [the phase example](Draft-R406/Marker.md) we can keep the operation of the device and the state of everything entering it exactly the same while changing the observer's record. After the signal, only even-numbered later partners are useful for this gate. For a thermal excitation probability of 0.1, one stationary qubit gives an optimal entanglement fidelity of 0.8. A more general preparation can match three separate partners and reach about 0.9295. It cannot match four at this temperature. [Screen](Draft-R406/Screen.md) gives explicit constructions and bounds. [The low-temperature formula](Draft-R406/Coefficient.md) counts the usable resonances of any prescribed finite register. It shows exactly how the first improvement over chance changes if the preparation has access to a phase reference.

## What can be learned without assuming the gate

The most direct inverse problem here is [Words](Draft-R406/Words.md). Make four comparisons of coherent superpositions of three calls. With a fixed closed unitary and a hidden state invariant under independently mixed input, perfect comparisons force the occupied hidden interaction to contain the specified two-state operation, up to a spectator. The relevant dimension can be unknown. A [finite error estimate](Draft-R406/Small.md) controls how far later adaptive tests can depart from the prediction over a stated number of calls. The bound can become uninformative at long durations.

Removing stationarity exposes a different possibility. Add a concealed counter that waits for one call beyond the last one tested. It can agree perfectly and then flip the answer. That counterexample prevents the observer from turning a finite clean history into an unlimited forecast by logic alone. Stationarity has a physical meaning here and must be checked or justified separately.

## Where this leaves the full programme

| Branch | What is supported | What still has to be explained |
| --- | --- | --- |
| Observer and formal foundation | The [finite representation work](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal) gives precise results under explicit composition and representation hypotheses. R406 shows how the cost changes when we count the preparation of the apparatus. | What physical principles identify subsystems and select the allowed comparisons, time law and preparations? |
| Quantum records | R406 identifies when a hidden connection can be recovered and when an apparent reset consumes a pre-existing correlation. | Can a bounded observer who can only choose when to look distinguish a quantum memory from a classical record? |
| Matter, forces and constants | There are [restrictions on motion](Draft-R388/Motion.md) and examples of [conserved charge](Draft-R404/Charge.md). | Actual particle content, masses, scales and interactions have not been selected. |
| Spacetime and gravity | [Local reconstruction](Draft-R390/Permanent.md), [transport obstructions](Draft-R404/Transport.md) and the shared-wave calculation separate different levels of geometric inference. | Why should different matter and clocks share a geometry, why this dimension and causal structure, and how does energy change the geometry? |
| Cosmology | Earlier work identifies limits on recovering global histories from finite records. | A dynamics and boundary or selection rule must support independent astronomical predictions. |
| Life and adaptation | [Repair](Draft-R398/Repair.md) and [preparation costs](Draft-R400/Main.md) identify cases where survival or repeated operation needs information. | Under which material conditions do systems maintaining their own records arise? A task needing memory cannot establish that life is inevitable. |
| Human experience | The accessible records and the observer's interventions can be included explicitly in a physical experiment. The [IDA research branch](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/ida) separates measured signals and reports. | No mathematical account here establishes felt experience, a theory of emotional meaning or a therapeutic claim. |

## A rule for choosing the next question

The case for a common theory would become much stronger if accounting for all the instruments and records ruled out rival worlds that otherwise reproduce the known observations. These studies show how to eliminate rivals within a model. They also show why a broad resemblance between branches is weak evidence. The same language of records can be used in worlds with different gates, spectra, dimensions and clocks. To narrow the field, require outputs shared by several observers to be mutually consistent across changes of preparation, time and access.

A particularly demanding test is to take away the interventions used in Words. Give the observer a box that runs on its own. On each new launch the observer can choose when to read it. Could every short list of readings agree perfectly with a classical account while one longer list rules out every such common account? The physical cost of its clock, the maximum waiting time and the information available to a simulator now matter at once.

## Evidence

The [guide](Draft-R406/README.md) links every argument and its checks. Eleven numerical transcripts and twelve Lean statements in two files were reproduced from the staged files. Lean covers the specified scalar and algebraic steps. The operator arguments are written proofs for scrutiny. These are model deductions, designed tests and synthetic examples. There are no new laboratory data or independent reviews. The complete theory remains open. The latest public checkpoint is R362 and subsequent work here is a local research edition.
