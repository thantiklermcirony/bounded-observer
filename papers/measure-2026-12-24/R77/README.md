# Which changes of scale preserve the prediction?

**R77 · Daniel John Murray · Bounded Observer programme · 24 December 2026 · Working research**

[Try the interactive comparison](Demo/index.html) · [Main theorem](Inverse/README.md) · [Reproduce](Checks.md) · [R76](../R76/README.md)

An observer watching a clock sees a single step. Another observer with finer access sees three moves and two temporary stops. They agree about the unprobed transition at zero energy. Will they agree when each applies the same measurement rule at their own resolution?

**The feedback rule proposed in R76 gives different answers.** At the chosen time the direct model finishes in about 98% of launches. Applying the rule separately to all three moves gives a finished clock in about 67%. A researcher looking only at successful launches would see the probe flip roughly one time in five in both simulations. Counting every attempt exposes the difference.

This restricts which laws can be used without specifying where the apparatus interacts. It also suggests how a bounded observer could work backwards from an accessible terminal to find out what is going on inside.

## Three questions to follow through the papers

1. **What survives a change in resolution?** [Covariance](Covariance/README.md) derives the infinitesimal response under a consistency requirement. [Refinement](Refinement/README.md) shows why extending it to a finite probe takes another decision. [Residence](Residence/README.md) gives a way to detect the hidden stops directly if an extra interaction is available.
2. **What can an observer actually learn?** [Gauge](Gauge/README.md) separates the clock's phase from the phase of a switch. [Frequency](Frequency/README.md) constructs two distinct gains giving exactly the same readings in one experiment. [Inverse](Inverse/README.md) gives a sharp worst-case frequency count for measurements that can separate them.
3. **Can we separate the response from the apparatus?** [Port](Port/README.md) gives a finite-strength design for the isolated end of the clock. Try the [interactive example](Demo/index.html). The two balanced clocks agree at every opposed detuning. Shifting both levels together gives 10.00% and 26.47% in the same channel. The original bounded law recovers the probe strength from the new readings.

## A compact map of the assumptions

| Result | What has to be supplied |
|---|---|
| On an entry between scale labels $a,b$, the linear response is the classical mean plus $i[\phi(b)-\phi(a)]$. | Positive matrix prices, scalar calibration, consistency when hiding labelled levels at zero energy and the stated linearity conditions. |
| The phase gain has unit magnitude with a single overall sign. | Every centered pair and its inverse pass their own positive-input bounds. A merely algebraic inverse is insufficient. |
| Finite feedback changes the transition magnitude under refinement. | Mark all the new hops, use the same feedback prescription on each and keep the clock rates fixed. A microscopic placement confined to one hop is a different intervention. |
| A switch can reveal a directional difference of about 4.89 percentage points. | Three coherent settings in the specified graph. A further comparison is needed to tie the switch to the moving clock. |
| The spin mean can exceed 0.19876 with a change in readiness below 0.00011. | Additional local coupling to the two temporary states in the original linear relay and a read on every launch. |
| With $r$ distinct reachable hidden eigenvalues, $r+1$ positive frequencies suffice in the worst case. | A finite Hermitian system with one terminal, exact ordinary values and slopes, calibrated complex cross-frequency derivatives, and the signed interaction. If no opposite sign is accessible the gain is invisible. |
| Two positive frequencies already give a narrow gain interval for the example relay. | Both measured response matrices lie within the specified error of that particular table. This is a local stability result. |
| A common shift and two opposed detunings recover strength and gain separately. | A specified six-state Hamiltonian, the same probe strength in both couplings, known phase reference and controlled shifts. |

## What the result changes for the programme

The strongest restriction comes from comparing observers with different access. Consistency can select a family of infinitesimal responses. A finite probe can violate that same consistency, and an observer may be able to detect the violation. No Euclidean spatial grid is used in the inverse argument. Its geometry comes from a **Hilbert-space assumption** and a measured matrix of overlaps. The appearance of bounded addition in the odds comparison alone says nothing about the curvature of physical space.

The cases above use different interventions. The extra spin in Residence reads the R76 linear relay. Refinement marks all three hops. Frequency and Inverse use a weak calibrated insertion. Port changes internal detunings on a disconnected clock end. Combining these papers requires a physical account of the controls, preparation, readout and energy costs in the same apparatus.

**Next decisive question.** Can a separately calibrated clock or scale field supply the required signed coupling without programming it into the detector? If an unrestricted gain multiplies the phase channel, only its product with the postulated gain is identifiable. An independent calibration or a law removing that freedom would change what the experiments can establish.

Quantum dynamics, the direction labels and instrument access remain inputs. This work does not derive the matter spectrum, gravity, cosmic initial conditions, life or subjective experience. All numerical readings are model predictions. The [verification notes](Checks.md) distinguish formal lemmas, written proofs, interval checks and simulations. No experimental validation or independent peer review is claimed.

**Correction to an earlier summary.** For an 80% flip rate the [R76 paired contrast](../R76/Bridge/README.md) is $-15/17\approx-0.88235$. The earlier paper's table is correct.

---

[Reading order](../README.md) · [Run the original checks](../CHECKS.md) · [Complete replay archive](../../Bounded-Observer-R77.zip)

This reading copy has short links. The replay archive preserves the nested paths and original checksums.
