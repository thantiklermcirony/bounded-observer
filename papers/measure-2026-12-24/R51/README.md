# R51 · Can a universe keep a record of itself?

**Bounded Observer · 23 December 2026 · Ongoing mathematical research**  
[Interactive example](index.html) · [The action](Action.md) · [Two histories fix the clock](Stream/Two.md) · [What expansion reveals](Inverse.md) · [Reproduce](verify.py)

Imagine four universes. Light carries two signs, one arriving later. A piece of matter records both. The energy it captures changes how fast the universe expands. **All four universes still have exactly the same spacetime geometry.** A local observer can distinguish them by reading the apparatus. Every measurement of the unperturbed metric, even far into the future of the write within our interval, leaves the signs unknown.

This is an existence result for finite-time classical solutions. In R50 the light recorder was passive. Here the incoming fields, internal clock, current, stored energy and metric satisfy the same coupled equations. Writing preserves the field profiles by matching a varying Maxwell coefficient to the current. There are two designs. Neither gives a unique physical law of nature.

## The strongest part

A [constant receiver](Stream/README.md) works without a table of the expansion history. A moving wave on an internal line holds the recent signal. At one spatial point, four simultaneous readings of five bits each suffice to distinguish the signs. The readout interval is finite. The quantizer scale and tap positions are specified. A physical amplifier is still missing.

Allow the clock rate to be an unknown function of density, and the electromagnetic coefficient to be an unknown function of clock reading. Require the *same* two functions and the *same* constant receiver to preserve the selected waves as they propagate in two differently loaded universes. In this family the answer is forced,
$$
 \frac{D\chi}{H_0}=(n/n_i)^{1/3},\qquad Q(\chi)=1-Kw\chi .
$$

[Two histories suffice](Stream/Two.md) because one expanding history runs ahead of the other. If the two clocks agree on the same wavefront, any departure of their shared rate function from its launch value would already have had to occur earlier. The proof includes the gravitational feedback that orders the histories. It requires exact profiles over an interval. Two isolated measurements cannot do this.

A [programmed receiver](Writes.md) instead knows the expansion in advance. Three individually positive lines leave two stationary differences. In the illustrated case it raises the expansion rate by 0.9843% compared with free light at scale 1.5. This is a model comparison under chosen parameters. Four later scale readings recover the deposited energies when the reference current and quiet intervals are known. The [interactive example](index.html) shows this second device.

## Where claims can break

| Question | Answer under the stated assumptions |
|---|---|
| How many independent Maxwell sectors? | [Three are necessary and sufficient](Beams.md) for pointwise nonzero isotropic stress with zero flux and no other anisotropic source. The example uses two waves and one parallel electric and magnetic pair. |
| Can the expansion alone establish that a record exists? | [No](Inverse.md). A subluminal perfect fluid mimics an entire continuous-receiver expansion without storing either sign. [Two preparations](Stream/Discriminate.md) defeat a single common total barotropic law. |
| What if the measurements are sparse? | [Sharp finite bounds](Finite/README.md) include impulses, smooth transfer, unknown readings and cases with open endpoints. |
| What if the response is slightly wrong? | In a [separate six-field propagation test](Detune/README.md) a mismatch lets the product of the signs enter transverse pressure. |
| Does it withstand disturbances? | [A shear mode](Shear/README.md) exposes unbounded growth in a frozen fluid calculation. [An elastic extension](Stability.md) gives a wavelength-independent energy estimate in the outgoing linearization. It adds a material reference metric. |
| Can the receiver return the energy? | A [different classical line](Line/README.md) does this under an ideal echo law. The gravitating solutions stop before any return. |
| What about quantum noise? | The [quantum test](Quantum/README.md) separates reproducing mean signals from matching all probes. Ideal instantaneous response carries a high-frequency noise obstruction under the stated commutator assumptions. |

## What remains to be derived

The starting point already contains general relativity, three spatial dimensions, a flat spatial torus, matter with a specific pressure law, Maxwell fields, classical internal continua and prepared initial data. The material and geometry are dynamical. Their form is supplied. Even the clock theorem uses the requirement of undistorted propagation, which an ordinary recording system can violate. There is no argument here that bounded observation alone forces this requirement.

A useful next test would replace the continuous line with a finite set of modes and a specified readout. Hold the response fixed across both loads. Bound waveform error, readout noise and gravitational stress together, and check whether a useful record survives the first return. The classical solutions, the linear energy estimate and the separate quantum restrictions do not yet supply that system. No cosmological observation is claimed.

## Reproduction

Use Python 3.12 and NumPy with assertions enabled. From this folder run

```text
python -B verify.py
python -B verify.py --lean --display
```

The first checks [file hashes](SHA256SUMS.txt), internal links and eight computations. The optional switches add Lean 4.37.0-rc2 with Mathlib at revision `6ab08a033f29692d52a38863426c26b85ddbd89e` on the Lean search path, and Node.js for the display. Open [the demo](index.html) directly in a browser. The local [capture](capture.txt) and [principal matrix](principal.txt) outputs and the supporting folders contain reference runs.

[Capture.lean](Capture.lean) has 12 theorems with [axiom output](Lean-log.txt). [Order.lean](Stream/Order.lean) has five with [axiom output](Stream/Lean-log.txt). These cover selected rank, balance, inverse, order and clock arguments. The field variations, full solution, inequalities involving integrals, energy estimate and physical interpretation are written mathematics.
