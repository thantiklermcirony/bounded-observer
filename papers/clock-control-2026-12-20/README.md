# The clock can be tuned inside the gap

**20 December 2026 · Technical follow-up to [paper 18](../inside-2026-12-20/18-boundary/README.md) · [Calculation](test_gap.py) · [Lean](GapControl.lean) · [Report](Proof-audit.txt)**

A single operation on the two central sites of a scalar chain changes the distance-weighted energy clock. It leaves the joint state of everything beyond the gap exactly unchanged. It also leaves the minimum entropy over the tested divisions unchanged. This gives a way to make the two readings agree, miss, or overshoot at will if such operations are allowed.

**[F] Unrestricted proposal.** No fixed identification of that minimum's first change with the direct clock can hold for every preparation that allows these operations. The original far-away change of stiffness, with no other operation, is a narrower test. Its measured discrepancy in the model remains a separate result.

**One change made inside.** [What an energy record misses](BALANCE.md) starts a reversible change four sites inside one region of a finite path. The disturbance propagates under a fixed two-layer update. Two preparations agree on all specified local energy expectations at every tick. After three ticks their minimum entropies lie on opposite sides of the reference. [Counts](ticks.txt) · [Independent calculation](ticks.py) · [Fourteen additional Lean results](Balance.lean). This tests the universal proposal in a finite model. The original eight-site scalar calculation has its own assumptions.

**A separate check of gravity.** [Section 6](BALANCE.md) holds one permitted geometry fixed and compares two permitted preparations. All movers read a conserved table in either case. The two tables agree on the rest density and differ on pressure. One fails the geometric test for every positive calibration. [Pressure and the conditional bridge](Pressure.lean) · [When conservation forces one multiplier](Locality.lean) · [Paper and diagram](What-an-Energy-Record-Misses.pdf).

**What changes if a meter remembers?** [Moving boundaries](FRONTS.md) and the [illustrated supplement](Moving-Boundaries.pdf) show why a common factor for uniform changes can survive finite memory. On a moving front, two conserved responses disagree about when the change occurs. [Exact comparison](joint.txt) · [Proof](Fronts.lean) · [Error bounds](STABILITY.md) · [Paired timing test](timing.txt).

**Which records survive a change of scale?** [What a record must keep](What-a-Record-Must-Keep.pdf) connects [a stream with hidden phases](RESOLUTION.md) to [a single-copy quantum memory test](MEMORY.md). A second set of arguments distinguishes [pooling the records](Grouping.md), [grouping a conserved tensor](Coarse.md) and [a pattern missed by every planar test](Match.md). [Lean](Resolution.lean) · [Synthetic counts](synthetic-memory.csv) · [Scorer](memory.py). No laboratory result is claimed.

**Can an independent meter see a change that the first one misses?** [What crosses a boundary](What-Crosses-a-Boundary.pdf) connects [unseen traffic](FaceStream.md) with a [single-scale test of the field law](FACES.md). The [proof](FaceMap.md) uses three separated packets and fifteen placements. [Geometric readings](FaceGeometry.md) · [Formal algebra](Registers.lean) · [Preparation and delay checks](corners.txt). The cancellation hypothesis remains open.

**Can one pulse replace a clock assumption?** [One local pulse](One-Local-Pulse.pdf) compares a local equation with a locally realizable update. [The proof](Pulse.md) gives the finite-duration obstruction, the quantum tail condition and the ring test. [The circuit argument](FreeCircuit.md) identifies a clock change that escapes it. [Four readings](Meter.md) test through an unknown finite detector response. [Lean](Pulse.lean) · [Duration](Pulse.txt) · [Rings](Plane.txt) · [Circuits](FreeCircuit.txt) · [Meter](Meter.txt)

**Can the impulse find its way back?** [The return route](The-Return-Route.pdf) explains how two signals sent around a triangle can disagree even when the clock offsets cancel. [The tensor solution and proof](Relay.md) show why a microscopic time-reversal symmetry with matched probes would remove the shift. [A finite filter test](Ray.md) distinguishes an exact record from an average. [Three wave patterns](Array.md) test the same coefficient with a moving array. [Route results](Relay.txt) · [Filter checks](Ray.txt) · [Wave comparison](Array.txt) · [Route algebra](Relay.lean) · [Binary scores](BitRecord.lean)

[Quiet detectors](Quiet.md) gives two quantum constructions that agree on every weak response in the six spatial channels. Opposite planes in a twelve-cell period have different idle correlations. If gradient controls are physically invisible even in the fluctuations, the stated wave response requires correlations over arbitrarily many cells. [Exact comparison](Quiet.txt) · [Quantum walk algebra](Walk.lean)

[Before the pulse](Before-the-Pulse.pdf) asks what a detector can learn with the drive off. A [silent control](LocalTensor.md) restricts [preparation depth](Range.md) and [constrained systems](Sector.md). [Passive models](Passive.md) pay a growing energy cost. [Finite sampling](Sampled.md) and [ten numbers](Witness.md) give conditional tests for hidden frequencies and entanglement. All values are model predictions.

[What the sensor keeps](What-the-Sensor-Keeps.pdf) explains when local registers can reproduce a [filtered wave response](Curl.md) and why requiring the same raw sensor changes the answer. A [tidal detector](Tides.md) needs a timing check. [Noisy measurements](Tolerance.md) test local preparations. [Local constraints](QuietSpace.md) extend the proof beyond stabilizer codes. The numerical examples are predictions in the specified model.

[Two meters](Two-Meters.pdf) sets a sharp limit on what an outside observer can guess. It starts with two control measurements that [bound a joint Bell score](Pair.md). Follow the [moving material](Actuator.md), the [record left in radiation](Radiate.md) and the [noise floor for bounded local probes](Soft.md). The calculations assume a quantum channel. A working gravitational switch remains open.

[When the meter returns](When-the-Meter-Returns.pdf) compares the controls with [11,628 recorded silicon outcomes](Observed.md). A [reversible source](Stores.md) can reset. A separate [finite clock](EchoClock.md) entangles the memories. In the linear tidal model the [duration threshold](Window.md) and [energy test](Reserve.md) give further checks. [Two internal clocks](Drive.md) can pay for a single run in an effective model. The silicon data test the control relation only.

[What a meter keeps](What-a-Meter-Keeps.pdf) asks how much a single reading can reveal. [A record limit and 16 additional silicon circuits](ParityRead.md) show how to subtract the response already present with definite inputs. Compare a [lower clock budget](ClockCost.md), [positive material sources](Mass.md), [energy transfer](BalanceSheet.md) and [two recoiling devices](Recoil.md). The last model includes the mass of each clock. Its instantaneous attraction still needs a causal replacement.

[One axis is not enough](One-Axis-Is-Not-Enough.pdf) shows why [two finite instruments exchanging one scalar wave](CausalMeter.md) can mimic the one-axis experiment. [Turn one instrument](Polarize.md) or [move matter spherically](Charge.md) to separate the predictions. The [Cassini comparison](LightTest.md) connects the solar delay to a local noise ratio under a universal linear coupling. [A compact control](TensorChoice.md) and [progressively weaker pulses](Sweep.md) identify the assumptions needed to select the tensor law.

[Did the clock run?](Did-the-Clock-Run.pdf) explains when a [quiet detector](ReturnTest.md) proves that its switch moved. A [proposed two-part test](LiveTest.md) checks one scalar alternative. [Four settings](FiniteNull.md) put a limit on unwanted wave components in a band. The [elastic source](Fixture.md) and [distant receiver](Outside.md) show how the stress and delayed response would work in classical models.

[A signal from inside](A-Signal-From-Inside.pdf) follows [local oscillators](LocalSignal.md) that lose energy to a wave and a [pressure receiver](PressurePort.md) that keeps one bit. Compare the limits on [sharing one clock](SharedClock.md), [recoil](FreeCenter.md) and [moving bound masses](RadialMatter.md). [What a lifetime can test](LineTest.md) connects emission to exchange and checks the scale against germanium and hydrogen.

[Clocks that weigh](Clocks-That-Weigh.pdf) starts from [what two readers can measure](ClockInterval.md) and [who triggers the switches](Onboard.md). [Reproduce the two-qubit test](ClockInterval.md#92-twelve-circuits-to-reproduce-the-comparison) with the twelve included circuits. Compare [a moving source](Mobile.md) and [its mass background](Background.md) with [a body in its own field](MetricBody.md). [Two shells](TwoShell.md) show how a gravitational model can transmit a record and still fail a known test of light.

[Where the reference goes](Where-the-Reference-Goes.pdf) shows why [a sealed clock](Sealed.md) can lose the signal and what [a travelling reference](Reference.md) would cost. [Einstein and scalar gravity](TensorBody.md) lead to a [radial stability bound](RadialEnergy.md) and [three linked readings](MixedSignal.md). [Eleven circuits](Operational.md) test how much a short record can tell us about a shared clock.

[What the pulses measure](What-the-Pulses-Measure.pdf) follows [two balanced routes](Diamond.md) from conserved counts to a curvature reading. [When movers agree](MoversAgree.md) gives a criterion without a supplied inner product and an example that fails at wider openings. [A receiver that reacts](Reciprocal.md), [a quantum switch](Collision.md) and [a falling clock](Radar.md) lead to [three linked predictions](CrossRead.md) in a conditional spherical model. No experimental result is claimed.

[What the split reveals](What-the-Split-Reveals.pdf) starts with a [failure of the implication from positivity](LawPaths.md). [Changing the forward shares](Shear.md) tests the three-step paths. A [four-direction comparison](FourWays.md) and [charge transfers](ChargeRoutes.md) select two couplings under an extra cancellation condition. [Timed motion](Inertial.md) gives a second route with physical premises. [Matched launches](OpenTest.md) compare regions fairly in a simulated experiment.

[When matter sets the ruler](When-Matter-Sets-the-Ruler.pdf) asks whether every moving observer can [reverse a recoil](Reversal.md). With the stated elastic collisions, smooth full momentum surfaces and bounded speeds, that test selects a common relativistic cone. A separate smooth calibration across collisions removes the local phase difference. [Finite circuits](InsideRig.md) can still disagree with all controls inside. [Balanced paths](Realize.md), [whole particles](OnShell.md) and [hidden clock offsets](HiddenMass.md) distinguish exact from approximate tests. [Satellite data](Measured.md) constrain a narrower material comparison. [Atomic clocks](Drift.md) can test the predicted constancy of mass ratios under a changing load. The route from clocks alone to field dynamics remains open.

[What pays for the field?](What-Pays-for-the-Field.pdf) follows a [conditional derivation of the coupled Einstein and Maxwell equations](JointLaw.md). It assumes a local source law with specified derivative orders, one charge, [mechanical access](MatterInput.md) and [light tests](MatterLight.md) over an open set. The [error calculation](FieldError.md) distinguishes a missing direction from a poor measurement. Compare [nonlinear optics](ConeLight.md), [light crossing a tide](MixedWave.md), [pulsar timing](BoundStars.md) and [two skies with the same curvature](TwoSkies.md), including a bound on [what repeated observations can distinguish](TwoSkies.md#4-what-an-observer-could-compare-twice). The premises and constants still need physical explanation.

[What a sky can tell us](What-a-Sky-Can-Tell-Us.pdf) asks when an expansion history determines a gravity law. [A pause in curvature](SkyPause.md) fixes the normalized law in the specified matter model. [Wave amplitudes](SkyWaves.md) offer another route. [Six DESI measurements](SixRates.md) and [one neutron-star merger](SirenData.md) show the present limits. Compare [a crossing of waves](TideHistory.md), [memory in a reversible web](HiddenMode.md), [available collisions](TransferAccess.md) and [a new test of the gravity response](WorkAccess.md). The [area correction](AreaNotice.md) and [loop calculation](AreaRuns.md) record why signs matter. [Preparation time](AreaDepth.md) bounds how quickly those signs can hide entanglement.

**How much can the observer forget?** [The reader](Reader.md) connects finite memory to clock access, including a counterexample with an output channel. [Three clocks](Strip.md) allow an extra coefficient. [The short shift](Shift.md) can reverse the sign of dispersion. [A shared sky orientation](ORIENTATION.md) uses 83 joint event samples to test the four-clock example. [Reader checks](Reader.txt) · [Rank check](Strip.txt) · [Shift test](Shift.txt) · [Sky replay](Orientation.txt)

**What does stability force?** [Stability and the Sky](Stability-and-the-Sky.pdf) follows [clock access](CutsAudit.md), [conservation](Conserve.md) and [reciprocity](ORDER.md) to the sign of time. [Quantizing the two waves](Quanta.md) exposes two failures. [An 83-event comparison](DISPERSION.md) tests an additional physical grid assumption and includes attribution for the adapted data. [Lean](Signature.lean) · [Stability checks](Order.txt) · [Quantum checks](Quanta.txt) · [Event replay](Archive.txt)

**What if the meter reads the entire apparatus?** [Two neighbours, one face](Two-Neighbours-One-Face.pdf) leads to [the shared measurements](ROOMS.md), [a hidden command](Scope.md), [a coherent test](Quantum.md) and the [formal algebra](Rooms.lean). A second route uses [orders of observation](Movers.md). The [wave analysis](WAVES.md) records both a failure of unrestricted forward evolution and the conditions under which a staggered alternative works. [Apparatus](rooms.txt) · [Quantum calculations](Quantum.txt) · [Ranks](Movers.txt) · [Waves](waves.txt).

## One operation

Use [the same harmonic chain and clock](../inside-2026-12-20/clocks/Strip.md). Relabel the central pair $0,1$ at positions $-1/2,+1/2$ inside the gap. The unperturbed stiffness matrix $A$ has diagonal $2+m^2$, nearest-neighbour entries $-1$ and fixed ends. The ground state has position and momentum covariances $X=A^{-1/2}/2$, $P=A^{1/2}/2$. In particular $AX=P$.

Make the canonical shear

$$
q_0\longmapsto q_0+s q_1,\qquad p_1\longmapsto p_1-s p_0 .
$$

Leave every other coordinate, including $q_1,p_0$, alone. This is a position map $C=I+s e_0 e_1^{\mathsf T}$ and momentum map $C^{-\mathsf T}$. It is implemented on the two modes by the unitary generated by $p_0q_1$. It is an actively prepared state change. The Hamiltonian defining the energy and the clock weights stay fixed. There is no claim of free spontaneous evolution under the original Hamiltonian.

Every observable outside the gap commutes with this unitary. All its expectation values remain unchanged, even for joint measurements on the two separated sides. Consequently the minimum over all purifications of that exterior state is unchanged.

## Why the same statement holds for the restricted search

For a split of the strip into $a$ and $b$ modes with this pair on opposite sides of the split, use the full real chart

$$
T=[I,U],\qquad Q=[I-ZU^{\mathsf T},Z].
$$

Let $J$ have just a single one at $(a,1)$ in its $a$ by $b$ rectangle. In the strip $C$ is block upper triangular with $sJ$ above the diagonal. Pulling back the fixed output coordinates through the operation gives

$$
TC=[I,U+sJ],\qquad QC^{-\mathsf T}=[I-Z(U+sJ)^{\mathsf T},Z].
$$

Thus the entropy at parameters $(U,Z)$ after the shear equals that at $(U+sJ,Z)$ before. The translation is a bijection. The sets of attainable costs and their infima coincide, even without an attained or differentiable optimum. Keeping a particular reading requires only the compensating choice $U-sJ$. Holding the device fixed instead gives zero first derivative at any differentiable stationary point in this direction.

This argument needs access to the translated parameters. A reflection-constrained search alone does not give it. A gate budget or a gain bound can also break that assumption. The [tested candidate](../inside-2026-12-20/clocks/Strip.md) was selected by reflection and its gradient then checked in all 32 directions.

## What the direct clock measures

On the right half only the momentum of site 1 changes. Its distance is $1/2$. The change in the fixed weighted reading is exactly

$$
\Delta D(s)=\frac{\pi}{2}\big(-2sP_{10}+s^2P_{00}\big).
$$

In particular $D'(0)=-\pi P_{10}>0$. To see the sign, diagonalize the positive matrix $A$ and use the scalar integral for the square root to write

```math
P_{10}=-\frac{1}{\pi}\int_0^\infty
  \omega^2\big[(A+\omega^2 I)^{-1}\big]_{10}\,d\omega .
```

Indeed $`\int_0^\infty \lambda/(\lambda+\omega^2)\,d\omega=\pi\sqrt{\lambda}/2`$. In the off-diagonal entry the identity term vanishes. The inverse is positive entrywise since the adjacency series for the resolvent has nonnegative terms and a path between every pair. The series converges because the finite path adjacency matrix has spectral radius below two. The integral converges also at infinity by the off-diagonal resolvent decay. Hence the effect is strict on **every** such finite row.

Meanwhile the change in total unweighted energy is

```math
\Delta\langle H\rangle
=s\big((AX)_{01}-P_{10}\big)+\tfrac12s^2(P_{00}+A_{00}X_{11})
=\tfrac12s^2(P_{00}+A_{00}X_{11}).
```

The shear costs energy at second order. Vanishing first-order total energy does not suppress the first-order clock signal.

## Forcing agreement with a common control

Start from the distance-20 Gaussian change of stiffness with amplitude $\epsilon$. Add the same shear $s=\alpha\epsilon$ at every mass, after preparation. The room infimum as a function of $\epsilon$ is identical with or without the shear. The same is true for any chosen split transported as above. The direct slope changes from $d$ to $d+\alpha a$, where $a$ is the weighted sum of $-\pi P_{10}$ and is strictly positive. Any desired slope $`s_*`$ can therefore be reached by taking $`\alpha=(s_*-d)/a`$. Equal shear coefficients do not require separate control settings at each mass.

In the [twelve-mode table](../inside-2026-12-20/clocks/strip.json), the integrated coefficient is about 0.02028900. Choose the transported candidate response as the target.

| Added shear per unit amplitude | Direct slope | Transported candidate slope |
| ---: | ---: | ---: |
| 0 | −0.01325049 | −0.01185344 |
| 0.06885747 | −0.01185344 | −0.01185344 |
| 0.13771493 | −0.01045639 | −0.01185344 |

The middle coefficient was **fitted to produce agreement**. The columns do not supply experimental evidence. At either finite control $s=\pm0.02$, the transported entropies agreed with their original values within $3\times10^{-16}$ nats in the recorded run. The maximum absolute derivative at fixed parameters was below $4\times10^{-15}$ in the shear direction. It is the stationarity check that explains the latter. No claim of a globally minimizing candidate is required.

## What a repaired claim has to specify

Either exclude independent changes in the strip by a physical preparation rule, use a fixed accessible division, or find an observable whose response is invariant under the same changes as the proposed minimum. For a finite state $\rho$ and a fixed observable $K$, its mean is stationary under every unitary generated in the gap $G$ exactly when

```math
\mathrm{Tr}_{G^c}[\rho,K]=0 .
```

Differentiate the mean after conjugation by the unitary generated by an arbitrary Hermitian gap matrix. Cyclicity pairs that matrix with the displayed partial trace times $-i$. The pairing vanishes for every Hermitian matrix exactly when this Hermitian coefficient is zero. This last test is stated for finite-dimensional systems. The oscillator calculation above evaluates one allowed direction directly.

A useful next test must state which of these directions the physical dynamics excludes and how that exclusion can be checked independently. A gravitational stationarity equation, a continuum limit and the state-defined entropy generator are separate questions.

## What fixes motion and the source?

[Three carriers](Three-Carriers.pdf) starts with a rest test and the [energy current](EnergyTransport.md). The [electron data](ElectronFlight.md) check one consequence. [Finite translations](FiniteShift.md) set a sharp range cost on exact conservation, and [internal recoil](RecoilBox.md) gives a conditional route to the reversal argument. [Finite matter sources](SourceBox.md) supply measured differences. [Wave sources](WaveSources.md) supply the actual derivatives in a continuum test-field model. [An exact coupled patch](CoupledPatch.md) realizes all three menus of comparisons in local analytic solutions of the assumed classical equations. The finite observer, the physical selection of those laws and a quantum account of geometry remain open.

## Can the laboratory measure its own geometry?

[A room that measures](A-Room-That-Measures.pdf) illustrates two steps. [The compact room](ClosedRoom.md) realizes the local comparisons inside one classical model with matching exterior initial data. Four marker fields also supply all 36 allowed stress-gradient changes. [Reading curvature](MaterialRead.md) gives the local reconstruction, a failure at fourth order and a proposed physical receiver. See the [exact checks](ClosedRoom.txt), [flat calibration](MaterialRead.txt) and [Lean algebra](RoomRead.lean). The curved receiver estimate needs independent checking. A durable readout with fixed resources and an autonomous preparation procedure remain open.

[Can the room keep one sign?](OneSign.md) narrows the question to two prepared alternatives. One pair of fields can carry a signed difference under the proposed bounds. A separate finite oscillator model includes an autonomous clock that loads the sign into a double well. The [calculations](OneSign.txt) test 32 transfers. Coupling this store to the actual gravitating waves remains open.

## What if the question is chosen later?

[Which question comes later?](Which-Question-Comes-Later.pdf) brings the branches back to the same decision. The [analysis](Question.md) gives a general test for mixtures, a sharp one-bit limit on the 26-site path, and an order test on archived channel and qubit tables. It preserves the failure of a comparison chosen on five recordings to transfer to three of the next four. [Outputs](Question.txt) · [Selected Lean proofs](Question.lean). The replay reads shipped aggregate CSV tables from both dated experiment directories in the full repository.

## What can an observer leave for a future reader?

[A note for tomorrow](A-Note-for-Tomorrow.pdf) asks when to stop mapping and check the instrument itself. The [paper](SelfMap.md) then gives the best one-bit note for a reader with an unknown orientation and a shared landmark. The [enumeration](SelfMap.txt) and [Lean algebra](SelfMap.lean) cover the model. The account of care and cultural transmission is an interpretation. The proposed human test has not been run.

## What happens when several readers share a reference?

[One reference, many readers](One-Reference-Many-Readers.pdf) connects two questions. [The phase calculation](Copies.md) finds the reference size for a large joint batch and a lower bound on dependence between answers. [The field calculation](ChargeMemory.md) shows how a conserved record can be copied, what the clock must supply and why omitted spatial modes matter. The gravitational realization remains conditional. [Replay](Copies.py) · [Results](Copies.txt) · [Selected algebra](Copies.lean).

## Can a distant observer read a sign using clocks inside the apparatus?

[When the clocks cross](When-the-Clocks-Cross.pdf) introduces the question in six illustrated pages. The [first model](SlowClock.md) gives a lower bound on the time for joint crossing and argues for reliable delivery on any one finite connected network. [Let the source travel](TravellingSource.md) puts the choice of source site in the preparation and separately follows a classical clock in an idealized expanding universe. Both papers specify their own energy reference. The assumptions include the dynamics and prepared clocks.

[Selected Lean checks](SlowClock.lean) · [Network tests](SlowClock.txt) · [Two-site simulation](FiniteClock.txt) · [Moving source and expansion](TravelClock.txt). The analytical convergence arguments are on paper. The small simulation shows a sign reversal at a later read time.

## Reproduction

The Pages check uses `python -B verify.py --portable` for file digests, recorded proof reports, links and standard-library replays. For the numerical runs use `python -B verify.py --full` with NumPy and SciPy. The 21 December reference run used Python 3.12, NumPy 2.3.5 and SciPy 1.17.0. Numerical printouts can depend on the platform. All archived circuit files are checked byte for byte by SHA-256. The replay requires identical instructions and wires, and allows at most eight units in the last place in each regenerated rotation angle for cross-platform math libraries. Inspect any difference against the assertions in the named script.

For the complete Lean replay, first build the matching InsideKernel package in [the One Law project](../one-law-2026-12-17/formal/README.md). From a shell with that package and its pinned Mathlib on LEAN_PATH, run `python -B proofcheck.py` here. The driver builds the dated FromTheLaw module in a temporary directory before checking all thirty-eight files. Run `python -B verify.py` for the saved reports, hashes and the three-tick, stream, memory and face calculations without a compiler. Run `python -B verify.py --full` for the extended checks.

Keep this directory beside the dated 18-paper supplement. Run `python -B test_gap.py` with the [same NumPy and SciPy dependencies](../inside-2026-12-20/clocks/Strip.md). The script reads the supplied finite frames and uses the companion covariance functions. No outside data or optimization is needed. The [saved output](result.txt) records the comparison. The [Lean declarations](GapControl.lean) check the translation, stationarity implication, elementary shear and energy identities, the sign conditional on the covariance, and the tuning argument. The covariance sign, physical assumptions and quantum interpretation are written arguments. For fresh compilation use [the compiler driver](proofcheck.py) with the [pinned environment](../inside-2026-12-20/18-boundary/README.md). [Inventory](MANIFEST.sha256).
