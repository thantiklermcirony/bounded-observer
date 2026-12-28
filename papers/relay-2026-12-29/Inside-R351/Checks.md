# Reproducing R351

[Guide](README.md) · [Paper](Read.pdf) · [Graph specification](Network.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py)

Extract the complete study archive with the thirteen reference folders beside Inside-R351. Run with assertions enabled. The reference build used Python 3.11, NumPy 2.3.3, SciPy 1.16.2 and [the Lean environment used for R349](../Inside-R349/Checks.md). Text reports compare after stripping outer whitespace. No network call is needed for the supplied tests with dependencies installed.

| Command from Inside-R351 unless specified | Scope |
|---|---|
| **python -B verify.py --portable** | Hashes, reference folders, links, saved Lean reports and six standard-library calculations. |
| **python -B verify.py** | Adds two numerical simulations requiring NumPy and SciPy. |
| **python -B verify.py --browser PATH** | Also use Playwright and a Chromium executable at PATH. BROWSER_PYTHON can specify another interpreter. [Test](check_view.py) · [Report](view.txt) |
| **lake env python -B PATH/verify.py --lean** | From the existing Lean workspace with Mathlib, use the full path to this verifier. Recompile the four Lean modules with warnings treated as errors. |
| **python -B approx.py --search** | Optional search for the supplied pulse words. The exact certificate runs in portable mode without this search. |

## What Lean verifies

There are 73 named statements, including supporting lemmas. Each report is compared to the declarations and checks only standard Lean axiom dependencies.

| Source | Count | Part proved | What remains outside the module |
|---|---:|---|---|
| [Clock](Clock.lean) · [log](Clock-log.txt) | 21 | **classify** derives the three final signal and memory states for the specified real isometries, quarter identity, orthonormal marks, sign action and half-period entries. **split_bound** is the final timing inequality. | Physical realization of those matrices, tree identity, nondisturbance argument for general pointers, search and its completeness. |
| [Embed](Embed.lean) · [log](Embed-log.txt) | 15 | Intertwining, powers, polynomial and series transport from a column identity, endpoint, first nonzero path power. | Construction of the 2,040 sites, confinement of the unwanted input, series convergence in the application, physical readout and stopping proof. |
| [Pointer](Pointer.lean) · [log](Pointer-log.txt) | 9 | Conditional scalar and propagation steps in the original-clock obstruction, two zero amplitudes, branch probabilities, mean cost and tail positivity. | Reduction of the full instrument, norm inequality, exact repeated-measurement argument. |
| [Error](Error.lean) · [log](Error-log.txt) | 28 | Perturbation accumulation, projection and echo lemmas including the joint bound for two stored answers with exact reversal. | Pulse synthesis, experimental errors and control of any actual device. |

For example, the **record** bound applies to the sixteen-step circuit when each wait has absolute time error at most $\eta$ and the signs, preparation and exchanges are ideal. Since the Hamiltonian norm is two, each wait differs by at most $2\eta$ in operator norm. Projecting onto everything outside the intended final signal and memory bounds the failure probability by $\min(1,1024\eta^2)$. This is a worst-case bound, with no independent-noise assumption.

## Calculations

| Source and output | Test |
|---|---|
| [quarter.py](quarter.py) · [results](quarter.txt) | Exact evolution on 120 ordered triples. Compare 220 common and 540 separate changes to enumeration of all sixteen spanning trees. |
| [short.py](short.py) · [results](short.txt) | Enumerate sign masks through seven steps for three witnesses. Independently replay the proposed schedule on all sixty launches. |
| [web.py](web.py) · [results](web.txt) | Build sixty simple connected graphs without consulting the shape classifier. Verify the scaled path columns and blocked inputs over integers. Delete one link and compute the first wrong coefficient. |
| [pointer.py](pointer.py) · [results](pointer.txt) | Exact pointer, stopping and restoration checks for the earlier sampling interval. |
| [blind.py](blind.py) · [results](blind.txt) | Rational polynomials, interval separation and direct propagation on 5,400 cases. |
| [approx.py](approx.py) · [results](approx.txt) | Three explicit words and rational bounds for the original sampling interval. |
| [continuous.py](continuous.py) · [results](continuous.txt) | Numerical mixer and rate stress tests under more general time control. |
| [lab.py](lab.py) · [results](lab.txt) | Exponentiate the sparse physical generator on the full graph for four examples, including uneven layer rates, four successive misses, a missing link and a site launch. Ideal terminal amplitudes compared to path predictions within $10^{-10}$. |

The unweighted graph and the clocked experiment use the same form of incidence dynamics in different spaces. No new laboratory data enter these tests. The browser uses the derived formulas and clearly labelled saved stress results. Independent replication requires a separate implementation or apparatus.
