# Two readings from inside an expanding world

**Bounded Observer · R50 · 23 December 2026 · Research in progress**  
[Interactive scalar experiment](index.html) · [Light and gravity](Light/README.md) · [Run the checks](verify.py)

Imagine receiving two flashes. Someone who knows everything about how the universe expands still cannot tell which way either flash is polarized. Someone who watches the first flash can read the first bit perfectly in the classical model. Even if they record everything locally available during it, the second bit is still a fair coin. Then the second flash arrives.

The significant point is that these different records can belong to **exactly the same spacetime**. The geometry responds to the energy and directional stress. A detector sensitive to the direction of the electric field distinguishes preparations that the stress tensor cannot. This is a concrete limit on what an observer can reconstruct from one kind of measurement.

## Start with the strongest result

1. [Six independent Maxwell fields](Light/README.md) give four explicit classical solutions. All have identical total stress everywhere and the same expansion history. At fixed first sign, even exact access to every field in the early region leaves the other sign unresolved. The passive detector records both. [Lean checks](Light/Light.lean) cover selected identities and signal bounds.
2. [Quantum readout of the same signals](Light/Quantum.md) holds that geometry fixed and lets the wave and pointers fluctuate. The prescribed apparatus distinguishes the inputs with a large margin under the stated assumptions. This calculation includes switching disturbance, all transverse modes, and the longitudinal electric response.
3. [Two frozen records](Counts/README.md) can reach one reader before the deadline with 1,332,540 transmitted bits. The design assumes specified amplifiers, extended cell readouts, parallel channels and bounded delays. This is a conditional engineering budget.

## What sets the price?

An earlier calculation, R49, represented six waves by a single quantized oscillator. It left the cost of reading a small region open. We now keep every wave mode and ask for the sign of an unknown input. Those two changes matter.

* In the [static comparison](Noise/README.md), a sphere with radius 5% of the side can achieve about 51.56% success at the old displacement of four. Even an arbitrary local quantum measurement cannot exceed about 51.97%. The same six fields with global access permit over 99.99999%.
* For the [expanding scalar preparation](Cost.md), a local early record at fixed high reliability requires incident energy of order the inverse fourth power of the aperture radius. [A distributed apparatus](Receiver.md) with only its local records read attains that power, with a large gap in constants. The [interactive](index.html) shows the sufficient energy. Its radius uses a side of 2π. The static comparison uses a side of one.
* A concentrated source can change the power to one in the static single-reading problem. Uniform preparation, causal access and which field the detector couples to all matter. The fourth power is specific to the stated class.

## Which assumptions can change?

| Question | Calculation | Limit |
|---|---|---|
| Who pays for writing the record? | [Classical clock and scalar waves](Clock.md) exchange equal and opposite work. [Lean](Receiver.lean) checks algebra and bounds. | Matched material and wave pattern, ideal degenerate pointers. |
| Could the listener simply negate the first answer? | [Four controls](Control/README.md) change the second input independently on a given metric. | This calculation alone leaves its source out of gravity. |
| Can scalar waves carry four controls with gravity? | [Thirteen fields](Pair/README.md) hide the late bit from the first selected record. [A countable family](Tower/README.md) makes the entire early region agree. | A finite truncation of the latter gives approximate agreement. The Maxwell example above instead changes the dynamics. |
| What if the three directions differ? | [Anisotropic evolution](Metric/README.md) needs only one wave pair in a bounded range. A stretched geometry can prevent reversal. | This is a free classical solution. |
| Can a finite quantum system leave a persistent bit? | [A moving carrier](Memory/README.md) writes a local memory with a time-independent Hamiltonian. | A separate lattice model with an ordinary external time parameter. |

## What remains open

Einstein gravity, a choice of fields, a spatially flat torus, a clock, a tuned family of preparations and the quantum representation are inputs. The existence of a perfectly good inaccessible bit is a counterexample to recovering the whole matter history from classical stress and geometry alone. It is not evidence for a unique theory of nature. The local observer’s causal limitation and the many-to-one map from fields to stress are distinct.

The next test is to put a detector of nonzero writing cost into the finite light construction and bound the extra gravitational information released during capture. The causal preparation comparison must survive, and any sign-dependent change in the metric must be accounted for. Neither combining two models verbally nor treating very small computed errors as empirical success establishes this.

## Reproduction

Extract the archive before opening the interactive. From this directory run `python -B verify.py` with Python 3.12 and NumPy. The checker verifies the SHA-256 list and local links, then runs ten calculations. `--display` adds the Node.js offline checks. `--lean` requires Lean 4.37.0-rc2 with Mathlib commit `6ab08a033f29692d52a38863426c26b85ddbd89e` on the search path. The two Lean files check 24 theorems with warnings as errors and report their axiom dependencies. The field equations, analytic estimates, continuum limits and hardware hypotheses also rely on written arguments. There are no experimental observations in this bundle.
