# A clock inside the experiment

**R74 · Daniel John Murray · Bounded Observer programme · 24 December 2026 · Ongoing research**

[Interactive experiment](Demo/index.html) · [Tests](Test.md) · [Verification](Checks.md) · [Previous edition](../R73/README.md)

Can a clock run the experiment if it also has to pay for its own effects on gravity? R73 had a clock that ran an averaged model and a separate experiment with local gravitational constraints. Here a single time-independent generator advances the **local** experiment. What we demand of the source makes an observable difference inside this model.

| Preparation of the same generator | What happens | What it costs |
|---|---|---|
| Both clocks start at a definite position | The wave, clock, record carriers, meters and output advance to the correct final state. | The timing cost is constant on average at every slot. It has nonzero fluctuations. |
| The clocks are correlated across all allowed positions | The timing cost at every slot is exact. A reporter inside the state has a reading relative to its clock. | The total state is stationary. Selecting only finished records disturbs at least one local constraint. |

The second row has a consequence we can prove. For this family of controllers, even if the reference is built differently, exact local costs require equal probabilities for every permitted position of the clock. In one example the reference needs the capacity of at least 187 qubits. An [error estimate](Sharp/Stability.md) keeps this bound at a specified small tolerance. We choose the clock size. The theorem constrains the reference once that choice and the source rule are fixed.

## Follow the argument

| Paper | What it establishes | What has to be supplied |
|---|---|---|
| [1. A local action](Action/README.md) | One edge function gives the wave current, clock charge and gravitational price through different variations. A calibrated rule selects the squared chord. Without that calibration an exponent remains. | Auxiliary variables, symmetry variations and scale response. This is a classical principle on each allowed branch. |
| [2. Directed quantum gates](Wire/README.md) | Private copies of the endpoint labels give a causal circuit on the allowed records. Independent access to an old phase would permit a reverse signal. | A finite alphabet for each prepared experiment and a reversible implementation of the local matrices. |
| [3. A clock that advances the wave](Walk/README.md) | A fixed local exchange Hamiltonian runs all 153 relevant cells including both stations. Its transfer time and source spread can be computed. | The circuit, clock preparation, rate scale and assignment of energy to links. |
| [4. Exact local sources](Sharp/README.md) | The history state solves every timing constraint. Local consistency forces uniform probabilities and a reference-size bound within the specified sector. | Additive reference, fixed link budgets and a joint state satisfying the constraints. |
| [5. The cost of a measurement](Meter/README.md) | A finite meter can turn a difference in scale into a record. The same response on both arms makes the meter blind. | Complementary occupations and a large differential phase response. |
| [6. Can we take the record?](Experiment/README.md) | A passive reader must let the passing charge continue. At the exact calibration a nonzero registered word cannot change, even with extra clock charge. A nearby counterexample defeats that stronger conclusion. | The same spectrum, wave law, neutral readout and no other sink. |

[The integrated runs](Experiment/Arrival.md) follow the active events in different orders, check both paths, compute the measurement distributions and test the clock statistics. The local report distinguishes the four R73 geometries with the specified tolerances. These geometries describe the possible values of a field. No observation of the universe selects a row here.

## Where the bounded law reappears

If two positive frequency readings are $r_R,r_L$, the normalized contrast

```math
b=\frac{r_R-r_L}{r_R+r_L}=\tanh\!\left(\frac12\log\frac{r_R}{r_L}\right)
```

combines along successive comparisons by $(b_1+b_2)/(1+b_1 b_2)$. The [meter](Meter/README.md) responds to twice this contrast. A common multiplier cancels. It matters that the responses remain different. The same algebra applies in flat, positive and negative internal curvature. The launch and the independent second reading carry the information about curvature.

## What is still separate

The action identifies stationary classical histories. The quantum exchange operator implements their local update and the measurement matrices by design. The former has not generated the latter by quantization. The extra timing contribution to the source is a postulate. We have no derivation yet of the huge gain required for the meter, the preparation of the matched history or the origin of the expanding background. Timing moves have a separate processing parameter. The data clock and the device that schedules the operations are distinct.

The next question is whether the same result survives when the gravitational variables themselves are allowed to carry the cost fluctuations. A model that forces the old values to stay exactly fixed restricts the possible clock states severely. Quantizing the metric response or allowing interactions with the reference may change that conclusion. [The test plan](Test.md) specifies how to tell.

These are deductions and calculations under stated conditions. The framework still needs one dynamics for the complete physical system, an account of matter and cosmology, a theory of the emergence of actual observers and independent physical tests. Neither a theory of experience nor a theory of everything is established here.

---

[Reading order](../README.md) · [Run the original checks](../CHECKS.md) · [Complete replay archive](../../Bounded-Observer-R77.zip)

This reading copy has short links. The replay archive preserves the nested paths and original checksums.
