# A record carried by the source of expansion

Local R46 gravity audit · Conditional theory · No observational data

Can an autonomous clock live in the gravitational constraint instead of following a prescribed background? In a homogeneous quantum reduction of the [return field](../Earlier/Return-Field-Dynamics.md), the answer depends on what the record must do.

* **A physical record.** One set of relative rotor momenta changes the evolution of a separate pointer. At a fixed increase in log scale the pointer states become distinguishable with certainty by a specified phase projection. A coherent input entangles the systems. No custom gate enters the Hamiltonian.
* **A limit on that record.** Reversing the recorded phase alone cannot change any later disjoint output under free evolution, even with adaptive tests confined to the rest. A supplied control that mixes the pointer momenta can change this conclusion.
* **A gravitational test.** Two preparations have identical mean expansion, variance and mean energy density on every common volume slice, yet give opposite signs. Any finite number of power moments can be matched at growing resource cost. Matching the complete initial expansion distribution removes the difference when source and apparatus start independently.
* **A clock cost.** An equally spaced Feynman propagation chain can be encoded exactly. Changing the source energy spoils its first perfect transfer. A sharp, unread measurement of expansion suppresses final arrival to $\binom{2L}{L}/4^L$ for $L$ links. Encoding an arbitrary gate list requires a designed preparation and readout.

| Local argument | Scope |
|---|---|
| [Geometry and record](Geometry.md) | Units, physical phase experiment and obstruction to disjoint reports |
| [What finite records miss](Moments.md) | Small example, finite-moment construction and complete-law converse |
| [Cost of the clock](Chain.md) | Exact chain embedding, dispersion and expansion resolution |
| [Independent checks](check.py) · [Output](results.txt) | Exact moment identities and numerical tests of the finite dynamics |

Run `python -B check.py` with Python 3.10 or later and NumPy. The saved run used Python 3.12.14 and NumPy 2.3.5.

## Place in the programme

[Whole](../Earlier/Whole-README.md) and [Inside-Forecast](../Earlier/Inside-Forecast-README.md) use a classical expansion and a designed force. [Collective](../Earlier/Collective-Clock.md) and [Inside-Experiment](../Earlier/Inside-Experiment-Internal.md) include the energy of a finite clock through an assumed mean source. Here the expanding branch of the constraint supplies the quantum generator. Its square root changes relative phases. This is a different regime from the [semiclassical initial-data construction](../Earlier/Quantum-Initial-README.md).

The model assumes a compact homogeneous flat universe, zero cosmological constant, a reduction before quantization and access to relational volume slices. Its matter is stiff. The [earlier sky test](../Earlier/Return-Field-Sky.md) already gives reasons to reject using the free field alone as realistic cosmology. The calculation supplies no localized body, microscopic actuator, calibration apparatus, or selection of an algorithm. There is no Lean certification or empirical validation here.
