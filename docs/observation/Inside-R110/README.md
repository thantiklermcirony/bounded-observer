[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R110/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A gravitational record from a probe present in the initial data

**Daniel John Murray · Bounded Observer research programme · R110 · 24 December 2026 · Working paper**

[Interactive comparison](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R110/index.html) · [Stationary experiment](Through/README.md) · [Reference clock](Through/Reference.md) · [Reproduction and proof scope](Checks.md)

## Question and answer

Can an observer be part of the gravitational history it uses to detect a hidden record? Here is one conditional existence result. Take a spatial Einstein system with two translation symmetries, prescribed interacting classical fields and a material receiver containing two-level systems. Use the mean stress of the receiver. Prepare two initial states differing only in the sign of a compact seed. The receiver is initially blank, the field writes a sign at the station, and both spacetime histories agree exactly until a local interaction turns on. A later clock phase distinguishes the signs. The receiver changes the geometry throughout the experiment. No later choice of field velocity or injection of a probe is needed.

The earlier R109 construction exposed a hidden value by prescribing a new probe velocity. R110 supplies an autonomous example in a **different matter model**. Its response is built into a kinetic law, a field scale and an initial material gradient. Nothing here shows these ingredients are inevitable. A separate collision calculation stays closer to the earlier target geometry.

## The complete stationary experiment

| Stage | What happens at the station | Derivation |
|---|---|---|
| $T=1$ | The incoming seed is outside the station. The spin is prepared and its mass already contributes to gravity. | [Initial fields](Main/README.md) and [replacement of the carrier by a stationary medium](Through/README.md) |
| $2.25\le T\le2.5$ | A front writes the sign. The local field changes while every gravitational reading is the same between the two histories. | [Front and constraints](Main/README.md) |
| $`2.5<T<4`$ | The station holds the sign without additional incoming data. An optional reference phase is common to the two signs. | [Early stress and clock](Through/README.md) |
| $T=4$ | The scalar field reaches the drive threshold. A stored gradient supplies the interaction. Both signs start with the same value and slope of the coupling as a function of the record. | [Interaction](Main/README.md) |
| $`4<A<5`$ | The geometry and the clock respond together. The transverse area $A$ now differs from coordinate time $T$. | [Coupled evolution](Through/README.md) |
| $A=5$ | The gate shuts, leaving a relative phase available to a local measurement. | [Decision](Through/README.md) and [calibration](Through/Reference.md) |

Write $j_\pm$ for the central normalized durations and include uncertainty from both ramp regions. The interval calculation gives
$$
j_+=1.49332091282,\qquad j_-=1.49290518539,\qquad |J_g-j_\pm|\le7\cdot10^{-8}.
$$
With the stipulated frequency, perfect gain, coherence and final inspection, the conditional probability of a wrong one-spin decision is below $8\cdot10^{-8}$. A gain uncertainty of about 139 parts per million already exhausts the guarantee of disjoint raw duration ranges. Building an opposite reference phase into the early dynamics gives a one-spin bound below **1.41% even with 15% common gain uncertainty**. The difference in gain between the two operations still matters. The [reference calculation](Through/Reference.md) proves the threshold and gives a pair of indistinguishable records at the boundary.

## Why the distinction takes time to appear

In the alternative calculation with a moving carrier, $A=T$ remains exact. After removing the known common carrier contribution, the geometry and the pointer field $w$ obey
$$
\bar B(T)-\bar B(4)=\tfrac12\log(T/4)+\tfrac{3H_0}{8}(T^2-16)-3w(T).
$$
For this drive the constant and first **fourteen** orders of the difference in $\bar B$ vanish at the onset. The fifteenth has a definite sign. This is an explicit example where equal low-order responses conceal a real distinction. The [derivation](Main/Bounds.md) and [exact recurrence](../../../papers/observation-2026-12-24/Inside-R110/Main/spin.py) apply to this alternative. For the stationary clock the area changes and the [identity acquires a history term](Main/Identity.md). Combining the two experiments without this correction would give the wrong law.

## How to challenge the result

* **Change the law.** An exponential dependence is selected within a restricted class by requiring a particular exact balance for all local states. [Another law](../../../papers/observation-2026-12-24/Inside-R110/Main/first.txt) also separates the signs but lacks that exact balance. [Selection and its limits](Main/Identity.md) spell out the extra demand.
* **Increase the drive.** At strength 0.5 the scalar clock reverses before completing a monotone pass in one branch. [The failure is retained](Main/Bounds.md).
* **Change the sensor.** A [moving spin](Main/Carrier.md) samples the pointer directly. A [late pressureless clock](Quantum/README.md) shows why imposing the old area law despite the presence of matter can fail.
* **Change the interrogation.** [Two colliding packets](Collision/README.md) give a fourth-order difference in a spacetime curvature scalar. Either packet alone is blind in that construction. [Two classical phases](Clock/README.md) provide a separate retained-record calculation. These examples have their own initial data.
* **Remove the reference.** The calibrated midpoint is supplied. Can one obtain the needed baseline from the incoming history itself without knowing the two candidate durations in advance? A second unresolved test is stability when the preparation is spatially imperfect.

## Interpretation

A gravitational history can be completely specified over the passive interval and still fail to identify the matter record that will control a later response. What an observer can learn depends on the interaction and on which references it can maintain physically. This is a statement about distinguishability under specified operations.

For context, Kurylev, Lassas, Oksanen and Uhlmann studied recovery of spacetime structure by active Einstein–scalar measurements near an observer. [Inverse problem for Einstein-scalar field equations](https://arxiv.org/abs/1406.4776). The target here is a binary matter record in a chosen model with the receiver included. The example does not imply general inverse uniqueness or priority for active probing.

The result is local to a finite domain of dependence. It uses an extended material continuum, calibrated scales, special symmetries, ideal final readout, standard quantum evolution and an expectation source in classical gravity. It derives neither the quantum rule nor Einstein dynamics from boundedness, and establishes no microscopic material implementation, stable general observer, consciousness or experimental confirmation. The [proof ledger](Checks.md) distinguishes the written arguments, Lean statements and numerical tests.
