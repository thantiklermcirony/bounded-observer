# R458 · How many inputs must reach beyond a fixed neighbourhood?

**Daniel John Murray · The Bounded Observer · 30 December 2026 · Research draft for review**

[Plain-language overview](../Where-we-stand-R458.md) · [Main theorem](Main.md) · [Context and references](Context.md) · [Illustration](Reach.svg)

At minimum private memory, the same entropy that counts the missing randomness also limits how many inputs can have bounded reach. The binary result is sharp. Every pair may interact. The selected gates, their chronological order and a fixed tensor factorization remain part of the model.

| Question | Mathematical argument | Calculation | Saved result |
|---|---|---|---|
| Can the paths of many small regions all meet? | [Contact count](Main.md) | [All schedules through five sites](reach.py) | [Transcript](reach.txt) |
| How is input symmetry used after a measurement filter? | [Information inequality](Orbit.md) | [Dense matrices](orbit.py) | [Transcript](orbit.txt) |
| How many layers are required? | [Growing supports](Depth.md) | [Reweighting and bounds](tilt.py) | [Transcript](tilt.txt) |
| Can the high count discriminate without knowing the wiring? | [Fixed budget](Example.md) | [Rational inequalities](example.py) | [Transcript](example.txt) |
| Can two geometries give identical outputs? | [Construction and routes](Route.md) | [Reversible counts and routing](route.py) | [Transcript](route.txt) |
| Do eigenvalue multiplicities provide a second check? | [Spectrum](Spectrum.md) | [Exact shell counts and limiting estimates](spectrum.py) | [Transcript](spectrum.txt) |

### Formal scope

[Reach.lean](Reach.lean) and its [log](Reach-log.txt) give 19 statements. The first seven prove the weighted overlap bound and its size consequence for arbitrary finite lists of pair contacts using an auxiliary stochastic process. Each pair averages masses. Positive mass on an input's reachable set is at least two divided by two to the power of its size. Column sums remain one. The contact at the head of the Lean list occurs last.

The remaining statements cover scalar and finite-sum steps, including the filter budget, the reach fraction given entropy bounds, rounding capacity, and a contradiction given the information and numerical estimates in the fixed example. The quantum information inequality, its asymptotic consequences, the probability estimates and general routing construction remain written arguments for review. The checks use synthetic systems and inequalities. They contain no measurements of nature.

### Replay

Keep the seven study directories and sibling files together. Use Python 3.11.9 and NumPy 2.3.3. The optional Lean and Mathlib environment is specified in [R452](../Draft-R452/README.md).

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL
~~~

The [verifier](verify.py) checks the [manifest](SHA256SUMS.txt), links and Lean declaration reports. The options run all six scripts and recompile the proof file. Numerical transcripts use printed precision and may vary with library versions. Rerun earlier studies from their respective directories.
