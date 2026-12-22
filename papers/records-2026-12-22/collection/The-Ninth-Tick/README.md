# The ninth tick

**Bounded Observer · 20 December 2026 · Working papers and local experiments**

Start with the [twelve-page illustrated paper](The-Ninth-Tick.pdf). Open [The return test](Return.html) locally. Move to tick 100 and compare an intact flag, a flipped flag and a rescue. Then try unequal loops of 4 and 12 ticks with both phases at 180 degrees. The latter keeps half the initial launch indefinitely on a nonreturning lead. The interactive model illustrates the carrier and lifetime results. [The proposed ninth-tick test](Ninth.md) uses an additional side register.

This collection follows the local papers *Where the record goes* and *The measure from inside*. It addresses two open questions about a record acting back on its carrier and a geometry inferred from physical propagation. The wider programme is described in [the project assumptions](https://github.com/thantiklermcirony/bounded-observer/blob/main/docs/assumptions.md) and [its research questions](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/from-inside-2026-12-17/WHAT_IS_LEFT.md). All calculations here are self-contained. External links document precedents and the observations used for comparison. No new laboratory data were taken. There is no claim of external review or priority.

## How far one rule gets

The common operation is a reversible shift of a signal among local slots, with the choice of unitary controlled by other degrees of freedom. This supplies a finite matrix evolution in finite volume. The clock, channels, state preparation, quantum probabilities and gate tables are assumed. A microscopic record is a physical distinction available to a specified later interaction. It can alter travel time without changing the list of potential links. A sequence of calibrated wave experiments tests the ruler inferred from that delay.

The examples below are **different realizations of that operation**. The two-loop carrier is a directed network. The three-dimensional walk uses spin matrices. The static waiting construction fixes the records for the whole experiment. The directional extension introduces additional adjustable channels. No result says that one of these laws spontaneously constructs the others.

### I. What one bit can do

| Question | Paper | Reproduction |
|---|---|---|
| Can an object use its own flag to stay in a region? | [Carrier](Carrier.md) | [Finite closed device](carrier.py) · [Outcomes](carrier.json) |
| Can a wrong timing still keep a signal? | [Lifetime](Lifetime.md) | [Recurrences and matrix checks](lifetime.py) · [Results](lifetime.json) |
| Can one distinguish a responding device from preassigned phase histories? | [Ninth](Ninth.md) | [Trial counts](ninth.py) · [Exact power](ninth.json) · [Secondary check](returntest.py) · [Values](returntest.json) |
| Where do old records go when writing continues? | [Resource](Resource.md) | [Controllers, rings and coherent inputs](resource.py) |

The carrier result is an operational necessity statement within the stated interface. Under a balanced challenge and no later access to its cause, the optimal indefinite retention probability equals the optimal discrimination probability of the record at the choice point. A perfectly distinguishing record can be necessary to guarantee retention. This is a designed unitary system. The survival criterion is local recovery of a payload. The example neither identifies this capacity with life or experience nor forces its spontaneous emergence. Global information is retained even in the loss intervention.

### II. What a wave measures

| Question | Paper | Reproduction |
|---|---|---|
| Which speed is actually measured, and what else propagates? | [Wave](Wave.md) | [Four-component walk](wave.py) |
| Can extra low-energy cones be removed with finite-range gates? | [Repair](Repair.md) | [Gap and real-space checks](repair.py) |
| What happens with one or two waiting ticks in an irregular pattern? | [Clock](Clock.md) | [Bounded slots](binaryclock.py) · [Saved values](binaryclock.json) · [Long-clock control](clockwalk.py) · [Control values](clockwalk.json) |

The first walk fails as an isolated massive low-frequency species. The modified spatial gates remove that particular failure for the stated range. With bounded static slots the continuum theorem includes convergence of bounded-frequency clusters and strong time evolution for prepared data. The staggered mass counterexample to an earlier trial correction is retained in Clock §3. The construction retains dimensionality, axes, Clifford relations and an equal long-wave calibration as explicit inputs. It does not derive the quantum formalism or the dimensionality of space from a finite observer.

### III. Which gravitational responses survive a test?

| Question | Paper | Reproduction |
|---|---|---|
| What fails if all processes simply wait longer? | [Rays](Rays.md) | [Solar comparison and radial integrals](rays.py) |
| Which alternative spatial responses match the leading results? | [Stretch](Stretch.md) | [Five exterior profiles](stretch.py) |
| Which moving sources cannot share a single scalar response? | [Source](Source.md) | [Six-input matrix and mixtures](source.py) · [Results](source.json) |
| Can a local gate couple to the stress components? | [Coupling](Coupling.md) | [Transitions at nonzero momentum transfer](coupling.py) · [Errors](coupling.json) |

Published fitted observables rule against the slow-orbit-calibrated inverse-distance waiting-only proposal under its stated solar assumptions. See the [Cassini radio comparison](https://www.nature.com/articles/nature01997) and [radio-source bending fit](https://arxiv.org/abs/0904.3992). The [MESSENGER comparison](https://www.nature.com/articles/s41467-017-02558-1) in Stretch is conditional on the adopted leading spatial response. The rotation test uses the published [Gravity Probe B decomposition](https://arxiv.org/abs/1105.3456). None is a raw-data refit. The second-order solar difference is a prediction for a restricted two-type model at fixed calibrations. It is not a detection.

The six-component theorem fixes a numerator at a specified spacelike transfer, assuming the calibrated response in transverse rest frames. The directional gates can read perturbations with the required conserved matrix elements. Neither result supplies a stable dynamical gravitational field. Nonlinear completion, light and matter universality, cosmology, matter spectra, the origin of internal observers and the relation to subjective experience remain unresolved.

## Reproduction and proof boundary

Extract the entire folder. Run with Python assertions enabled. The tested versions are Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. Network access is unnecessary. Use modest BLAS thread counts when running dense spectral checks.

~~~text
python -B verify.py
python -B verify.py --verbose
~~~

Either command verifies the [manifest](MANIFEST.sha256), checks the saved [compiler audit](Proof-audit.txt) against the Lean source digests and reruns thirteen calculation suites. The second form prints all calculation logs. The formal report is evidence of a previous compilation. The verification command alone does not run Lean. Numerical tolerances in each script are part of the test. Exact counts and algebra are distinguished from floating-point and statistical calculations in the papers.

For a fresh compilation use Lean 4.37.0-rc2 and built Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e with its dependencies available on LEAN_PATH. Run

~~~text
python -B proofcheck.py
~~~

The script compiles temporary copies with warnings treated as errors and inspects logical dependencies. The recorded revision is from the original environment. It does not fetch or independently verify that checkout. The nine files contain 72 named statements.

| File | Count | Checked scope |
|---|---:|---|
| [Carrier](Carrier.lean) | 10 | Exact balance and survival at specified ticks, blind and robust bounds |
| [Lifetime](Lifetime.lean) | 4 | Weighted sum, limit under stated hypotheses, lifetime algebra and finite tail |
| [Ninth](Ninth.lean) | 5 | Return count, phase inequality, order contrast and threshold cases |
| [Resource](Resource.lean) | 16 | Reversible histories, capacity, mismatch reconstruction and scalar bounds |
| [Wave](Wave.lean) | 9 | Algebraic steps in the original walk |
| [Repair](Repair.lean) | 10 | Polynomial steps and scalar spectral estimates |
| [Clock](Clock.lean) | 4 | Error accumulation, slot elimination and Fourier inverse bound |
| [Stretch](Stretch.lean) | 6 | Exterior algebra and calibration implications |
| [Source](Source.lean) | 8 | Stress tests, rank-one obstruction and site mixtures |

The complete spectral analysis, continuous limits, curved Hamiltonian, detector interpretation, conditional measurement probabilities and relation to observation are written arguments. Machine checks of the listed pieces do not certify those arguments in full.

The optional [browser checker](returncheck.py) requires Playwright for Python and a Chromium browser. Set RETURN_BROWSER if auto-detection fails. Run it separately.

~~~text
python -B returncheck.py
~~~

The optional [report source](report.py) also needs ReportLab and the Windows fonts Georgia, Segoe UI and Consolas. Rebuilding supplied files changes their manifest hashes. Use a separate copy for regeneration.

## What would change the conclusion

An observer within the model would need to measure the matter response and source response in the same autonomous run. The next decisive step is to start two matter packets with no supplied metric disturbance, measure how each changes the other's travel phase, and vary their relative directions while calibrating their rest response only once. Account for the setting register, propagation, retardation, angular response, constraints and energy. Include a case where the old scalar proposal and the new mechanism give different predictions. A constructor that simply inserts the desired exterior at the start would leave this test unanswered.
