# When does a signal become a usable record?

**Daniel John Murray · Bounded Observer through R425 · 30 December 2026 · Local follow-up to the R423 GitHub preview**

[Research guide](Draft-R425/README.md) · [R424](Where-we-stand-R424.md) · [Proof of the distance law](Draft-R425/Bridge.md) · [Replay](R425-replay.txt)

A particle moving in a queue can carry information to someone farther down the line. If the queue moves easily in one direction, a traveller has a head start. If the two sides have equal density, a traveller must rely on fluctuations. Even then the occasional arrival can be informative.

## A concrete prediction

Set the marked particle at zero. On its left and right the average occupancies are $p$ and $q$ between one quarter and three quarters, with $p\ge q$. The reader can see only whether the mark is beyond the chosen cut. The unknown signal changes the energy at a single site. The reader has to decide which of two ranges contains the signal, at any time in the final quarter, with at most 44% error.

For the precise model in [R425](Draft-R425/Bridge.md), at large distance $D$ and fixed local interaction budget, the best waiting time scales as
$$
 \frac{D^2}{1+(p-q)D}.
$$
This describes an order of growth. It does not set the number of seconds on a laboratory clock.

* At equal densities, doubling the distance costs a factor of four in the scaling law.
* At a fixed positive difference, large enough distances cost time proportional to distance.
* The product of density difference and distance controls the change between these regimes.

The unexpected part is that [a flag which usually stays blank](Draft-R425/Reader.md) can still distinguish two settings. The two chances of seeing it light up differ. A decision rule can use that difference even when a blank is more likely at both settings. The stated error is deliberately modest. A single reliable memory at very low error is a harder demand.

## Which assumption survived?

[R423](Where-we-stand-R423.md) shows how the choice of question can be stored in the instrument. [R424](Draft-R424/Degree.md) changes the interaction and breaks a proposed equilibrium limit on the first cut. R425 asks what survives a broader set of interactions. A [graph inequality](Draft-R425/Graph.md) limits fluctuations of a conserved count. A [second argument](Draft-R425/Bridge.md) shows that the reader has time to use only a restricted part of the preparation. A matching model attains the time order.

This brings computing and physics together on a specific issue. A summary can retain enough information for one decision, and omit what a different decision needs. Physics adds the price of making that summary available. The results require a particular communication mechanism. On the line, labels must travel with particles, particles cannot pass, and the mark cannot direct the motion. A freely transmitted signal has different limits.

The programme still has to derive or select the dynamics, particles, geometry and initial conditions of our world, and explain how physical observers arise. These calculations select neither the whole of physics nor a model of lived experience. They give a testable relation inside an explicitly chosen class of devices.
