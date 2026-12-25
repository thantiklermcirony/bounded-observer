# The earliest possible return

**Daniel John Murray · Bounded Observer R143 · 25 December 2026 · Research in progress**

[Interactive receiver](index.html) · [Reproduce](Checks.md) · [Previous study](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/R142.md)

A laboratory wants to know the sign of an interaction at a distant site. It can send out one excitation, keep a memory and inspect what comes home. How quickly could **any** such laboratory get a useful answer? Could an apparatus made under the same restrictions approach that limit?

## The result

Measure distance by hops from the laboratory. Let $J$ bound the coupling across a whole layer, and set $\hbar=1$. The change to be detected lies at least $d$ hops away and has norm bounded by a fixed multiple of $J$. The carrier starts in the laboratory. No signal is already on its way from the far end.

**In this class the sharp asymptotic time scale for reading the remote change is $d/J$.** At a fixed fraction below that time the difference in probabilities of any local yes outcome tends to zero as distance grows. This covers even the permitted controls with an external timing reference. A static four-lane apparatus can approach the same time from above with probability of a correct answer tending to one. It can abstain. In the calibrated model it never gives the wrong sign.

The result needs two arguments. First bound all readers in the class. Then pay for an actual reader that gets close. The reader uses calibrated reference lanes, a weak entrance and an increasing number of local storage modes. The returning signal itself selects the answer port. A separate timed gate is unnecessary. Knowing when the first useful inspection window begins still requires timing information.

| Distance | Time of inspection | Ready with a weak first link | Ready with a uniform first link |
|---:|---:|---:|---:|
| 16 | 22.5 | 88.59% | 78.20% |
| 64 | 81.75 | 94.23% | 72.80% |
| 256 | 304.5 | 96.23% | 65.23% |
| 1,024 | 1,161 | 97.56% | 57.52% |

These are calculated midpoint probabilities with $J=1$. The [whole-window guarantee](Speed/README.md) is more conservative. A slower launch reduces the range of propagation speeds. At the last distance both receivers have 546 extra storage modes each. Changing one end energy produces wrong answers in the [calibration test](Speed/device.txt).

## Three ways the same distance enters

* [Access](Access/README.md) asks what can be inferred from complete boundary amplitudes. Under a graph condition, $d$ rounds of reaching new neighbours require matrix moments only up to order $2d+1$. This can be necessary. A single uncontrolled triangle can hide a record forever. The number of forcing rounds is a graph parameter distinct from distance in general.
* [Time](Time/README.md) asks how soon a difference can be seen. At fixed distance the earliest possible change in an ordinary probability has order $T^{2d+1}$. For a return outcome with zero false positives it has order $T^{4d+2}$. Both exponents can occur. A pulse tests the optimal uniform constant. An overly optimistic short-time approximation fails a five percent check.
* [Speed](Speed/README.md) asks when the difference can be large. A weighted propagation estimate and a finite-chain acceleration identity give matching leading times. The four arms turn a remote diagonal energy difference into a locally readable sign.

## What is still supplied

The graph, quantum dynamics, layer coupling budget, sign convention and initial excitation are physical assumptions. We have not proved that an interacting vacuum or a many-particle medium obeys the same bound. A pre-existing signal at the remote site need only travel one way. The graph requires no Euclidean coordinates, but a conversion from graph distance and time to a common physical metric remains open. This is a research result about a class of devices. There is no experimental confirmation of this receiver.

Ten Lean statements cover specific mathematical implications. See the [verification guide](Checks.md) for the limits of that formalization.
