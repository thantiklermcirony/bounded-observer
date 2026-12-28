[R362 review draft](README.md) · [Reading guide](../README.md) · [Archived source](../../../papers/relay-2026-12-29/Draft-R362/README.md) · [Lean index](../../../proofs/relay334.md) · [Rebuild](../build.py)

# Two notebooks and one hidden interaction

**Daniel John Murray · Bounded Observer · R362 · Local review draft · 29 December 2026**

[Try the interactive comparison](../../../papers/relay-2026-12-29/Draft-R362/index.html) · [Previous draft](../Draft-R361/README.md) · [Research by discipline](../../../papers/relay-2026-12-29/Programme-overview-R360.md) · [Verification manifest](../../../papers/relay-2026-12-29/Draft-R362/SHA256SUMS.txt)

Two observers can keep exactly the same local statistics and see a **27.20 percentage point change** when they compare their answers. Which explanations fit the notebooks depends on whether their question generators can be correlated with the systems doing the answering. A second issue is equally important. Can they certify where contact between the two systems ended?

This study brings the preparation, clocks, question registers, audit operations and answer records into one finite quantum model. Its mathematical results are conditional. The key open step is to explain what physical law supplies the split, protects those operations, and makes fresh, reliable records possible.

## Read the results

| Question | What is established | Reproduce |
|---|---|---|
| [What changes when either reader flips a bit?](Four.md) | Exact feasible regions for the average and contrast in four flip settings. At the predicted defect the ordinary shared-plan contrast is at most 7.40 points. | [Calculation](../../../papers/relay-2026-12-29/Draft-R362/four.py) · [Report](../../../papers/relay-2026-12-29/Draft-R362/four.txt) |
| [How high can the score go?](Ceiling.md) | A sharp bound using four vectors. A state attaining it, an equality analysis, exact prices at the boundary and a finite dimension reduction. | [Calculation](../../../papers/relay-2026-12-29/Draft-R362/ceiling.py) · [Report](../../../papers/relay-2026-12-29/Draft-R362/ceiling.txt) |
| [Can the apparatus run on its own?](Clock.md) | One time-independent generator with two local clocks. After a guarded handoff every allowed record has a local continuation, even though the microscopic interaction stays on. | [Calculation](../../../papers/relay-2026-12-29/Draft-R362/clock_test.py) · [Report](../../../papers/relay-2026-12-29/Draft-R362/clock_test.txt) |
| [Can the inside observers check that equivalence?](Access.md) | Two waiting intervals with local masks characterize the ambiguity, given preparation, coverage and calibration. One interval can fail. | [Calculation](../../../papers/relay-2026-12-29/Draft-R362/access.py) · [Report](../../../papers/relay-2026-12-29/Draft-R362/access.txt) |
| [How large can the ambiguity be?](Rank.md) | Two fully reachable models have interaction ranks 1 and 240 under one menu. Adding a single local preparation separates the specified pair. | [Calculation](../../../papers/relay-2026-12-29/Draft-R362/rank.py) · [Report](../../../papers/relay-2026-12-29/Draft-R362/rank.txt) |
| [What would a trial count?](Trial.md) | A predeclared scoring rule with distinct error bounds, including a result too strong for the stated protected quantum model. | [Circuit](../../../papers/relay-2026-12-29/Draft-R362/experiment.py) · [Report](../../../papers/relay-2026-12-29/Draft-R362/experiment.txt) |

## Two separate prospective experiments

Choose a design before collecting any data. Neither is a physical observation. Both need calibrated equipment, independent mode controls and complete records. The same row cannot be used as evidence for both experiments.

* [Primary design](Trial.md) uses an unflipped question bit and three modes with probabilities 16/25, 9/50 and 9/50. Its charge tests ordinary shared preparation and genuinely independent quantum questions against a specific correlated target. [CSV scorer](../../../papers/relay-2026-12-29/Draft-R362/score362.py) · [Synthetic checks](../../../papers/relay-2026-12-29/Draft-R362/score362.txt)
* [Four settings](Four.md) uses hidden flips in each laboratory and probabilities 1/2, 1/4 and 1/4. It tests specifically for an excess contrast over the protected separable model. [CSV scorer](../../../papers/relay-2026-12-29/Draft-R362/contrast.py) · [Rational risk checks](../../../papers/relay-2026-12-29/Draft-R362/contrast.txt)

Each uses 9,600 launches. Neither is the [R361 test](../Draft-R361/Trial.md). In the older test the clean Bell pair with independent questions is the target. Here it belongs to the alternatives in the primary design. Conditioning on a selected subset, repeating until a preferred answer or exposing a flip flag to an answer circuit can invalidate the inference.

Measurement independence has a substantial literature. [Hall and Branciard](https://arxiv.org/abs/2007.11903) study the cost of relaxing it in causal models. [Pütz and colleagues](https://arxiv.org/abs/1407.5634) study nonlocality with limited independence. Here two path audits quantify an apparatus-dependent constraint. This comparison makes no priority claim.

## Formal status

| Lean file | Statements | Verified scope |
|---|---:|---|
| [Access](../../../papers/relay-2026-12-29/Draft-R362/Access.lean) · [Report](../../../papers/relay-2026-12-29/Draft-R362/Access-log.txt) | 4 | Cancellation on protected histories and reconstruction from compressed matrix forms with coverage. |
| [Envelope](../../../papers/relay-2026-12-29/Draft-R362/Envelope.lean) · [Report](../../../papers/relay-2026-12-29/Draft-R362/Envelope-log.txt) | 8 | Quantum ceiling from real inner products, three isometries, two symmetries and cross-laboratory commutation. |
| [Four](../../../papers/relay-2026-12-29/Draft-R362/Four.lean) · [Report](../../../papers/relay-2026-12-29/Draft-R362/Four-log.txt) | 6 | Disk, strip, product bounds and equality arithmetic for the target. |
| [Plan](../../../papers/relay-2026-12-29/Draft-R362/Plan.lean) · [Report](../../../papers/relay-2026-12-29/Draft-R362/Plan-log.txt) | 14 | Protected quantum mean from Envelope, other model bounds, conditional tree argument and three numerical tail inequalities. |

The 32 statements include supporting lemmas. A rebuild also checks three R361 modules used as dependencies. The reduction of the physical operations to the vector and tree premises, calibration tomography, equality constructions, autonomous Hamiltonian, four-pattern risk argument and dimension claims have written proofs. The computer calculations exercise examples and boundary cases. They do not establish universal physical validity.

## Reproduce locally

Keep the surrounding directory tree intact. Use Python 3.11 with NumPy 2.3.3 and assertions enabled. The [verifier](../../../papers/relay-2026-12-29/Draft-R362/verify.py) checks both draft manifests, links, calculation outputs and formal reports. The optional browser and Lean tools are external. Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal) with Mathlib installed. The local build used Lean 4.37.0-rc2. Run from this directory.

~~~sh
python -B verify.py
python -B verify.py --lean /path/to/formal --browser /path/to/chromium --browser-python /path/to/python-with-playwright
~~~

[Viewer tests](../../../papers/relay-2026-12-29/Draft-R362/check_view.py) · [Report](../../../papers/relay-2026-12-29/Draft-R362/check_view.txt). The interface runs offline. The scripts compare printed digits in the recorded environment. Different numerical libraries can change last digits. Both scorers run synthetic fixtures with no arguments and read a single specified CSV otherwise.

## Clarifications to the preceding draft

In [Bias](../Draft-R361/Bias.md), factorization by itself can permit a known setting. Sufficiently tight conditional bias caps are needed for a positive cost. In [Leak](../Draft-R361/Leak.md), calibration requires either local formation of the specified paths after preparation or a protected joint state representing the same complementary marginals in each mode. A charge on an earlier interaction does not certify those marginals.

The boundary in [Path](../Draft-R361/Path.md) can be reached while keeping the initial endpoint fixed at zero. For hidden label bit i use rotation angle π/4 − (−1)ⁱ ξ for the first step, then a Hadamard. Each audit still errs with probability sin² ξ, and the final play side is fair given the middle side. This avoids revealing the label in the initial endpoint while retaining the original answer relabelling. It is a refinement of the construction, with the same threshold.
