[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Tail/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Which clock is ahead?

**Bounded Observer · Clock tail · Ongoing research · 21 December 2026**  
[Interactive prediction](../../collection/Clock-Tail/index.html) · [Main calculation](Turning.md) · [Integer check](Exact.md) · [Verification guide](Replay.md)

Two instruments have been designed to give nearly the same ordinary answers. One uses lighter probes. The last chapter distinguished the two instruments using a measurement across the room. In this chapter we ask whether the information can reach a single observer at the centre.

**In the field model it can.** The working clock is a field. It changes when it operates the probes. The main wave travels away. In an expanding space a much smaller part can remain behind. Compare the working clock with a second field that has been running beside it. After adjusting the second reading for its faster starting rate, the order of the readings is enough to identify which instrument ran.

## The prediction to try to break

Set the passive clock's initial rate to $\sqrt2$ times the active rate, and divide its display by $\sqrt2$. Inspect the clocks between **6.5 and 7.5** in the model's light-crossing units. The working clock drives both windows. The second clock contributes to gravity and takes no part in those probe switches.

| Instrument | Which is ahead at time seven? | Estimated reversal time | Enclosure for the limiting reversal time |
|---|---|---:|---:|
| Lighter probes, mass $1/2$ | Working clock | 9.105 | 7.6 to 10.8 |
| Heavier probes, mass $2/3$ | Corrected second clock | 5.318 | 4.7 to 6.0 |

[Move the inspection time or change the second clock's setting](../../collection/Clock-Tail/index.html). The lines are numerical estimates. The shaded bands use conservative bounds. A band that touches zero leaves the sign unresolved at that setting.

These are predictions about **two calibrated instruments** and their specific scalar fields. Ordinary watches need not do this. In the spatially flat model, take nominal initial expansion $H$ small and positive and the nonzero plateau amplitude $x$ small enough that $x^2/H$ tends to zero. The difference being resolved is of order $H^3x^2$. The sign follows for sufficiently small parameters. There is no certified laboratory precision, finite parameter range for this sign experiment, or experimental confirmation.

## Why the clock remembers

At the tuned rate the leading contribution from the homogeneous clock and ruler energies cancels. The next term depends on two things about the earlier measurement. One is the energy still present after the switches close. The other is how much energy was present throughout the measurement, summed over time. In the specified limit the normalized clock difference becomes

$$
 \frac{8\pi(T-S/\sqrt2)}{H^3 x^2}
 \longrightarrow I-(s+1.5)E_0 .
$$

Here $s$ is the inspection time, $I$ the integral of energy during the two-window experiment and $E_0$ its final energy, both computed for the unit-amplitude limiting response. A positive difference means the working clock is ahead. The slope is negative in both designs. Their different energy histories move the zero to different times. The prediction uses the energy in the interaction while it is active. Leaving that term out changes the answer.

The phenomenon of a field carrying information inside the light cone has prior literature, including [Blasco and colleagues on cosmological signalling](https://arxiv.org/abs/1501.01650) and [Simidzija and Martín-Martínez on information in expanding spacetimes](https://arxiv.org/abs/1608.05728). The question addressed here is whether a clock's own measurement history, with its reaction included, gives a controlled sign test in these two apparatus designs. No claim of priority is made.

## What each argument establishes

| Read | Result and boundary |
|---|---|
| [Curvature](Curvature.md) | Classical Einstein–scalar equations with spatially varying gravitational response. Equal starting rates recover the clock loss to leading order. A specially chosen second rate cancels that leading term. |
| [Turning](Turning.md) and [Exact](Exact.md) | Derivation of the opposite signs and time intervals. Two calculations bound the continuum response including uncomputed modes. |
| [Curved start](CurvedStart.md) | The sign persists for both signs of small spatial curvature with the specified adjustment of the three rulers. Flat spatial slices are dispensable here. The internal ruler metric and the switch design are still inputs. |
| [Finite expansion](Finite.md) | For **equal** starting rates, a different amplitude-based test at time three works for $`0<H\le1/7500`$ in the small-signal limit. This range does not certify the later sign test. |
| [Scale](Scale.md) and [Centre](Centre.md) | A finite-mode quantum instrument can operate a memory at one point with expansion determined by its average energy. These are existence results with unoptimized resources. The scale factor is classical and homogeneous. The model omits local quantum gravitational backreaction. |
| [Six massive fields](Mass.md) | An alternative in flat spacetime can carry a local record too, at the price of six calibrated extra fields and a precise weighted comparison. Seeing a residual signal alone cannot uniquely identify curvature. |

## What would challenge this result?

A numerical test should implement the actual two inverse switches, include the positive interaction energy and evolve the two clocks with the correct initial slopes. Vary both $H$ and $x$, approach the stated weak-signal limit and compare the **signed** difference to the predicted normalization. The zero-expansion case has no delayed massless signal at the centre. The equal-rate setting is a control with a different power of expansion. A calculation converging to the opposite ordering at time seven under the stated assumptions would challenge the argument. The supplied numerical replay computes the limiting response. Independent evolution of the full inhomogeneous Einstein system remains a valuable check.

The framework has acquired a test of a particular mechanism. The [earlier counterexample to selecting unique dynamics](../Quantum-Trace/Selection.md) remains relevant. A working observer does not yet force one law of nature. Particle selection, constants, the origin of life and subjective experience, a fully local joint quantum and gravitational construction and physical confirmation remain open.

## Eight chapters in order

[1 · Clock and sky](../Clock-Sky/README.md) · [2 · Joint geometry](../Joint-Geometry/README.md) · [3 · Record law](../Record-Law/README.md) · [4 · Quantum slice](../Quantum-Slice/README.md) · [5 · Physical reader](../Physical-Reader/README.md) · [6 · Autonomous reader](../Autonomous-Reader/README.md) · [7 · Quantum trace](../Quantum-Trace/README.md) · [8 · Reproduce this chapter](Replay.md)
