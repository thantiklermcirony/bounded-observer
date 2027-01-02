# Can one changing ring report how large it used to be?

**Daniel John Murray · Bounded Observer · R558 · Local review edition · 1 January 2027**

Yes, under explicit measurement rules and a two-size promise. A marker starts beside an origin. A one-bit counter records certain local changes. When the marker reaches a receiver on the other side of the origin, its bit gives the **initial** parity, even if the ring changed size during the trip. In a specified interval the probability of a correct ready reading is over 95%, counting every blank as a failure.

The advance over R557 is a direct measurement in an altered model. An origin, orientation and receiver are now supplied. We also retained a separate construction for the earlier question about adjacency without an origin. Neither construction derives its own preparation or the laws of quantum mechanics.

| Read in order | What is established | Evidence |
|---|---|---|
| [1. The smallest exact record](Source.md) | A finite common-port test forces every update at minimum capacity. The source can survive while every route is forgotten. | [Lean](Meter.lean), [definitions](Latch.lean), [enumeration](controls.txt) |
| [2. A receiver inside a changing ring](Receiver.md) | For starts 35 and 36 the register gives the right answer when ready. The blank probability stays below 5% for all times 48–60 and couplings 0.45–0.55. | Analytic estimate and [integer computation](arrival.py), independent [direct checks](check.txt) |
| [3. Trapping and escape](Escape.md) | An endless single lane can trap amplitude. Two coupled lanes suffice for arbitrary finite windows at fixed finite cap, with adjustable depth and delay. | [Lean boundary lemma](Meter.lean), [rational witness](controls.py), spectral proof on paper |
| [4. Timing the original contact test](Focus.md) | A coherent clock packet replaces a bank of reference rings. One design uses 4,352 sites per trial, 600 fresh trials, and gives under 3.1% decision error with fallback. | Analysis and [rational checks](focus.txt) |
| [5. A smaller clock](Marker.md) | A 136-site device works numerically at the tested settings. The interval estimate relies on an assumed numerical precision. | [Simulation](marker.py), [range check](marker_range.txt) |
| [6. A fixed ring](Study.md) | Localized start and two carried bits give a parity test without an anchored receiver. Size changes break that test. | [129-node integer check](fixed.py), paper derivation |

The formal results concern register updates and the active triangle. All probabilities, continuum estimates and physical interpretations require further arguments. There has been no experimental validation or independent human review.

## Reconstructing the contact baseline

For items 4 and 5, use unordered positive gaps. Count each endpoint's motion toward the other in a gap greater than one as a separate unit hop, and each toggle of a gap between 1 and 2 with weight $m$. Include loops after folding. For each kind of edge the symmetric entry is the geometric mean of the forward and reverse counts times its weight. See [the matrix builder](pair.py).

At time 10 use degree 164 of the exponential on an adjacent input. [The integer recurrence](contact.py) propagates directed counts. Squaring a contact amplitude needs the starting orbit size divided by the ending orbit size, two at $(1,1)$ and one otherwise. The spectral remainder is bounded by $51^{165}/165!$. The generator derivative with respect to $m$ has norm at most 2. Two differentiations of the unitary at time 10 give derivative bounds 20 and 400. Center the contact projector by half the identity to bound the probability second derivative by 800. Linear interpolation across spacing $1/80$ costs at most $800/(8\cdot80^2)$. The [result](contact.txt) is $p_{35}<0.19435$ and $p_{36}>0.30682$.

These inequalities cover cap 60 as well. Weight size $V$ by $\exp(2\max(V-4,0))$. Size-changing links above the flat part are disjoint pairs, hence the weighted evolution generator has Hermitian part of norm at most $m\sinh 2$. Integrating the omitted boundary link gives a probability change bounded by $2e^{-48}(e^{5.5\sinh 2}-1)/\sinh 2<10^{-12}$, within the stated rounding margin.

## Replay

Run from this folder with assertions enabled. The reference numerical environment was Python 3.11, NumPy 2.3.3 and SciPy 1.16.2. Numerical transcript comparison is strict and can be machine dependent.

~~~text
python -B verify.py --numeric
python -B verify.py --models --extended
python -B verify.py --lean PATH_TO_FORMAL --compare
~~~

The first command includes the integer certificate. The second repeats simulations. The last uses Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and leanexport, con-leche and con-ron in the toolchain bin directory. Use a trusted built copy of the [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/ed516a7d74aa1bb938a6b74c397c61a6c1f41e22/papers/one-law-2026-12-17/formal). The [target template](Questions.in) has proof slots, the solutions have none. The negative control replaces the weak alphabet inequality with a strict one. Equality is attainable. Both tools should reject the substitution. The [new report](Meter-log.txt) lists 13 theorems and the [reused report](Latch-log.txt) lists 17.
