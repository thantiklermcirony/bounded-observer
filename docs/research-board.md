# Research tasks

The board records specific questions that follow from the current library and instruments. It is a set of next tasks, not a claim that new experiments have run. Each empirical task needs its power, error bands and loss condition fixed before the decisive data.

| ID | Question and source | Entry point | What settles the task |
| --- | --- | --- | --- |
| M1 | Global regularity and persistence of the interior margin for the pressure-coupled Klein fluid — Paper 5 §9, Conjecture 12 | Equations (9.1)–(9.2), a stated function space and controlled initial data | A proof, or a rigorous admissible counterexample losing margin or regularity in finite time; numerical searches are evidence for candidates |
| M2 | A specified non-equilibrium gravity completion — Paper 7 §8.2 | The four listed closure/specification requirements | A constructed, checked model or an obstruction under named assumptions |
| M3 | For one named physical coupling, a response/action bridge or same-fibre countermodel — Paper 8 Theorem 6 | Independently specified model family, preparation data and readout | Factorization is proved, or admissible completions with the same data and different coupling are exhibited |
| M4 | A physical selection principle within the locally covariant rate cone — Paper 8 Theorem 5 | [Live rate-cone operations](../toolkit/RECORDS.md) and a separately named physical principle | A selector is derived, or a countermodel meets the proposed principle without the claimed selection |
| E1 | Two declared diagonal interventions translate log odds and commute — Paper 2 Corollary 3 | A frozen two-outcome intervention protocol that establishes the model premises | Observations agree within the fixed error/power criterion, or slope/order effects reject the stated physical model |
| E2 | Curvature equals Var_A minus Var_B — Paper 2 Theorem 4 | Independent clonal/rate measurements and a declared clock | An independently measured curvature matches the two variance terms, or fails the fixed comparison; cancellation and clock changes are controlled |
| E3 | Filter order angle equals the specified polar rotation — Paper 1 Theorem 5 | Equilibrium input, calibrated canonical positive noncommuting qubit/polarization filters and the declared triangle | The measured angle agrees with Ω, or differs beyond the fixed error criterion; arbitrary initial states and general updates are outside this identity |
| E4 | Matched-endpoint hormesis prediction — amendment §6 | Independently measured components, baseline and endpoint; [live response models](../toolkit/HORMESIS.md) | Held-out onset, peak or both assay crossings meet the preregistered bands or reject the selected model |
| I1 | IDA independent read gate — historical H5 and current IDA contract | Matched present, common future, independent behavior and held sessions versus a fixed comparator | The predeclared held-out improvement gate passes or fails |
| A1 | Warrant-preserving memory improves useful work — Scientific AI branch | Frozen source-change workloads with independently assessed consequential errors | The fixed correctness/work-saved gate passes or fails |
| C1 | Advance the Arc predictor beyond its recorded control | Whole-context/target holdouts, fixed count renderer and official validation receipts | The candidate meets its declared biological promotion gate and receives its own challenge result |
| C2 | Prepare an Arc source release | Challenge reuse terms, dataset/code licences, sanitized dependencies and a reproduction interface | A lawful reproducible release is constructed; no private credentials, unpublished data or submission secrets are included |
| F1 | Machine-check the monoid case: a coordinate exists when the neutral state sits at an end — frozen capstone Theorem 2 | [`formal/BoundedObserver/Existence/`](../formal/BoundedObserver/Existence/), which does the group case | The theorem builds in the Lean workflow, or an obstruction is found and recorded |
| F2 | Machine-check the classification statements: two horizons force the logit law; the one-horizon dial is exhaustive — frozen capstone Theorems 7 and 8 | [`Logit.lean`](../formal/BoundedObserver/Logit.lean), [`Dial.lean`](../formal/BoundedObserver/Dial.lean), [`Projective.lean`](../formal/BoundedObserver/Projective.lean) | Each builds, or the capstone statement is corrected |
| E5 | Push past a tipping point and back, in human rhythmic coordination — the rescue-window relation outside the cell | [Plan and failed instrument check](next-experiment-tapping.md): the first design could not recover a planted law at a person's noise level | A redesigned procedure recovers a planted fold, tells it from a pitchfork and from no tipping point, in simulation, before anyone is asked to tap; or tapping is dropped for a quieter system |
| E6 | Was the timing miss on yeast collapse the effect of noise? | The November look-back (not yet in this repository), the fluctuation level in the same data, and the [noise table](next-experiment-tapping.md#what-noise-does-to-the-clock) | The forecast corrected for the measured noise, with nothing fitted, lands within its band, or misses |
| E7 | Is winner-takes-all the sharp end of one family? | [`experiments/2026-12-cell-screens/`](../experiments/2026-12-cell-screens/), [`Extensions/SoftMax.lean`](../formal/BoundedObserver/Extensions/SoftMax.lean), a pair screen not yet read | One sharpness, fixed on one set of pairs, predicts a held-out set better than the larger effect alone and than independent action, or does not |
| E8 | One ceiling from every triple of readings; one unchanged cross-ratio | `ceiling_identity` and `crossRatio_eadd` in [`formal/BoundedObserver/`](../formal/BoundedObserver/README.md); any public data with single and combined bounded effects | The ceilings implied by different triples agree within error, or do not |
| E9 | Sleep onset as a tipping point, followed on a headband | [IDA Live](../apps/ida-live/), and the published bifurcation description of sleep onset ([prior arrivals](prior-arrivals.md)) | Onset time forecast from return rates before onset, rule fixed first, against the observed time |
| T1 | One command that takes a time series and returns return rate, margin and an interval | [Toolkit](../toolkit/README.md) | `probe_window` exists, with tests on series that have a known law planted in them |

## What to do first

Set on 15 December 2026, in order of what each would settle for the effort it takes.

1. **Keep the spine green.** Every claim goes through the [ledger](claims.md); every mathematical claim that can go through Lean does. This is done and now runs on every change.
2. **E6, the noise question on the yeast data.** It needs no new data, and it would turn a recorded "mixed" into a pass or a fail. The simulations say noise closes the window sooner, by an amount one measured number sets; the yeast data can say whether that is what happened.
3. **E8, the ceiling and cross-ratio tests.** They are the first tests whose rule is a machine-checked identity, so there is nothing to tune.
4. **E7, winner-takes-all.** It decides whether the December failures have a law of their own.
5. **F1 and F2.** They close the two largest gaps the ledger still marks "paper".
6. **E5, the tapping test.** It was second on this list until its instrument check failed. It goes ahead only if a redesigned procedure passes that check.
7. **E9 and T1.** They serve the IDA door and outside users, and wait on the items above.

The historical T15 and T15b analyses **failed their registered criteria**. E2 is a new, independently specified measurement task; it does not relabel those results as inconclusive. Numerical and empirical tests do not prove a general PDE or mathematical theorem.

Sources: [current papers](../papers/README.md), [branch registry](../registry/branches.json), [original protocols and outcomes](../papers/library-2026-10-12/provenance/), and each task's named model.
