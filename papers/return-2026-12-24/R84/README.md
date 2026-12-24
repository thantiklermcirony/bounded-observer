# R84 · A record without a pulse schedule

Daniel John Murray · Bounded Observer programme · Working research · 24 December 2026

[Interactive comparison](Demo/index.html) · [Two-probe experiment](Probe/README.md) · [Error measurement](Read/README.md) · [Verification](Checks.md) · [R83](../R83/README.md)

Can the same interaction that acts on a pair of particles also write a record that another observer can inspect later? We found a way to do this in a specified quantum model. We also found that a test we had been using was asking for more than a faithful record.

The signal is the binary label of a spin pair, singlet or triplet. Another pair starts in a singlet. A successful write leaves **both original pairs with the signal's label**. The orientation inside a triplet can change. This copies one property of a quantum state.

## First, remove the pulse sequence

[R83](../R83/Copy/README.md) used nine controlled exchanges or sixteen identical pulses in a specified order. Three links left on together suffice. Couple both signal spins to the same blank spin and couple the two blank spins to each other at half that strength. At a calculable instant this mechanism makes a perfect copy. If the reader waits, the mechanism eventually undoes it.

* [Speed](Speed/README.md) proves the earliest perfect write is $\pi/(2\sqrt2 J)$ when each swap coefficient is in $[0,J]$. Switching the strengths during the write cannot beat it.
* [Graph](Graph/README.md) classifies all 64 equal-strength four-spin graphs. The best triplet success is $8/9$. If two distinct positive strengths and absent edges are allowed, only a ratio of two to one permits perfect copying.
* [Clock](Clock/README.md) uses extra copies of the same spin system to choose when to trust a single inspection. Fourteen optimized synchronized blocks can exceed 99% conditional triplet reliability but then keep at most 7.76% of launches. No discards are hidden.

## Then, remove the need to catch an instant

The [escape model](Escape/README.md) couples all the spins to one moving separation coordinate. The spin interaction changes the motion, which in turn weakens the interaction as the system moves apart. That coordinate substitutes for a timed switch. The design makes a prepared record available at any one sufficiently late inspection. With a specified finite launch, the calculated miss probability is below 0.704 per million on triplet input and zero on singlet input.

This result uses a prepared inward motion and unbounded room for escape. It is a reversible Hamiltonian model. It does not give indefinite storage in a finite box, guaranteed repeated readings or a self-renewing supply of blanks.

**A test with a much larger difference.** [Probe](Probe/README.md) compares two preparations whose angular levels have the same spacing. For a prescribed common drive the expected difference $2f_R-f_A$ is exactly zero, even with arbitrary timing noise shared in distribution. For the specified escape model it exceeds **13.8 percentage points** at every permitted read time. A nonlinear spin-only controller can mimic the limiting spin answer. The contrast discriminates two particular hypotheses, and the response of the motion supplies another check. No physical data have been collected.

## A sharper question about the physical boundary

[Cluster](Cluster/README.md) turns that comparison into a test with six individually prepared spins. Use three pairs with no direct interaction between pairs. Change a spin in the second pair and inspect only the first. If the pairs evolve independently, the expected change in the first pair is zero. If they all push on the **same** moving coordinate in the specified design, the first pair’s flip rate changes by more than **6.9 percentage points** at finite launch. The shared motion is a physical interaction. Treating all independent laboratories as if they shared one such coordinate gives a false prediction. On a continuum of allowed levels, exact factorization forces the scattering phase to be affine in the summed weight. Our square-root phase fails that condition.

## What does the observer actually need to measure?

The [old three-rate bound](../R83/Calibration/README.md) also checks whether two spectator sectors have the same phase. The [new two-rate estimator](Read/README.md) isolates the sum of the two copying errors using randomized product inputs and local measurements. It works under the stated spin-conservation and stability assumptions. Removing the extra phase condition changes the optimal design radically.

| Design constraint in the radial model | Perfect copy | Perfect copy with the old bound zero |
|---|---:|---:|
| [Minimum sum of continuous triplet weights](Selection/README.md) | 7.5 | 30 |
| [Minimum count of identical weight-two terms](Integer/README.md) | 6 | 351 |

The rows use different units. Weights are dimensionless. The count in the second row is an integer multiplicity in one potential. These are exact scattering-limit optimizations within the specified model. Relaxing exact equality matters. Just 24 terms already give an old bound below 0.002. Changing the allowed scalar potential changes the continuous-weight result. The six-term device has an old bound of $4/3$ despite perfect label copying. The new estimator removes that mismatch at the cost of sampling precision.

## What is common to the pair and the recorder?

[Pair](Pair/README.md) puts a single contact scale in the zero modes of a half-line Hamiltonian. With the smallest admissible weight, one link produces the signed rational exchange matrix in an additive relative momentum coordinate. Six of the same terms acting at one radius form a four-spin recorder. The graph and common coordinate remain physical assumptions. Distant independent experiments cannot simply share that radius.

The [R82 interaction result](../R82/Synthesis/README.md) used a different kinematic input, additive rapidity. The difference is testable. At one matched adjacent setting the relativistic doubling prescription predicts $1/10$, whereas a direct substitution of center-of-momentum magnitude gives $16/241$. That extrapolation fails. The shared operator rule establishes a nonrelativistic compatibility result. It has not selected the physical kinematics, interaction graph or contact scale of our universe.

**Next dependency.** Derive when distinct systems must use separate coordinates and when they share a dynamical separation. Require cluster independence for distant devices, an internal explanation of the repeatable supply of blanks, and an additive relativistic scattering variable for close encounters. These are conditions on any proposed universal dynamics. The present model does not derive gravity, a particle spectrum, life or subjective experience.

---

[All R78–R101 studies](../README.md) · [Run the original checks](../CHECKS.md) · [Full research archive](../../Bounded-Observer-R101.zip)

This is a reading copy. The replay archive keeps the original directory structure and checksums.
