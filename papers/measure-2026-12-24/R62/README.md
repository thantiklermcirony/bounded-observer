# Finding the hidden surface

**Daniel John Murray · Bounded Observer R62 · 23 December 2026 · Research in progress**  
[Interactive comparison](Demo/index.html) · [Main theorem](Pairs/README.md) · [Verification](Checks.md) · [Previous experiment](../R61/UHL.md)

If directions on a measuring device twist as you move the controls, how can you tell whether the curvature you see belongs to the controls or to the device?

R61 used a receiver that carried a tangent vector. That choice could have put the answer into the experiment. Here we let the receiver twist by an unknown rule. We also remove the labels telling the observer which directions belong to the device. There is still a way to recover the curvature, under explicit geometric conditions.

## Try it

[Open the exhibit](Demo/index.html). Set the surface to Saddle. Change the twist, its gradient and the frame rotation. Read the lowest and highest numbers on the right. Add them. The result stays at $-1$ up to rounding even as the individual numbers change. Try Triple tie, then Mismatch. In the last example a nonzero tolerance is needed before **any** interpretation works.

The display starts at a calculated matrix, with simulated values. To obtain that matrix gravitationally would first require tidal readings across a region. In the assumed Einstein model the Ricci tensor of spacetime gives a metric for the states the fields visit. One then calculates the intrinsic Ricci tensor of **that metric**. For two controls and one constant-length receiver direction, its smallest and largest eigenvalues add to the signed Gaussian curvature of the controls. Those numbers are not two readings from an ordinary accelerometer.

## What the experiment proves

1. **Get the information to the observer.** In the [remote launch](Launch.md) each distant packet starts along one direction at rest. Three or four such packets can initially give identical gravity for different internal geometries. They later meet in a region with enough independent variations to expose the geometry. This is a coupled classical calculation over a finite time.
2. **Determine what gravity reveals.** The [local inverse](Inverse.md) recovers the smallest possible geometry of massless scalar fields in the assumed class. At rank four, the unrestricted inverse is so flexible that it would fit every positive definite spacetime Ricci tensor. This is an important warning against taking a retrospective match as evidence for a unique physical law.
3. **Separate the controls from the receiver.** The [three-direction theorem](Median/README.md) gives the extreme sum and a test of the required symmetry. The [pairing theorem](Pairs/README.md) works for higher-dimensional receivers when their fixed-control surfaces are totally geodesic and their own curvature spectrum is known. For one angular direction, that spectrum is empty. For a two-dimensional flat receiver there is a particularly simple four-field formula.
4. **Check the answer a second way.** For a linear plane connection the [determinant calculation](Rival/README.md) recovers curvature and the magnitude of the twisting independently. [An intrinsic construction](Rank/README.md) also identifies the receiver planes on a connected nonflat patch of that class. This gives a way to test whether tangent transport was a valid choice.
5. **Allow bounded readings.** In a separate [finite measurement example](Meter/README.md), 703 timelike tidal traces at 19 events with absolute errors bounded by $10^{-8}$ certify opposite curvature signs for specified sources. It also gives examples where even exact data on any fixed finite sample fail without bounds on how fast the metric can vary.

## What this says about the Universal Hyperbolic Law

In a calibrated unit hyperbolic control surface the recovered number must stay $-1$ over an open patch and across qualified changes of receiver. A flat rival predicts $0$, and a unit spherical one $+1$. These are predictions of alternative mathematical models for the **internal control states**. The result neither assigns curvature to physical space from these numbers nor reports measurements of nature.

The conditions on the receiver matter. In [one example](Rival/README.md) a different way of grouping the very same flat four-dimensional states into controls and receiver gives arbitrarily large positive curvature without changing a single gravitational reading. In another, exchanging the roles of two surfaces reverses the sign. Each breaks a condition of the positive theorem.

The next physical challenge is to identify and calibrate independently available records that would justify this division into controls and receiver. A geodesic sampling protocol with error bars is still an assumed measurement resource. A physical device that builds and maintains this record, with its own stress included, is a further requirement. The model assumes Einstein gravity and a kinetic field law. Neither has been deduced from boundedness alone.

---

[Reading order](../README.md) · [Run the original checks](../CHECKS.md) · [Complete replay archive](../../Bounded-Observer-R77.zip)

This reading copy has short links. The replay archive preserves the nested paths and original checksums.
