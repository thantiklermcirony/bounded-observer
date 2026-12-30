# Can local observers agree on one world?

**Daniel John Murray · The Bounded Observer · R419 · 30 December 2026 · Research for review**

[Try one bit on a ring](index.html) · [Whole programme](../Where-we-stand-R419.md) · [R418](../Draft-R418/README.md) · [Replay](../R419-replay.txt)

Three visitors can each build a perfect switch between their two paths. Can one hidden device pass all three visitors’ tests? Only if the device is given enough information about the question. The amount depends on **how the record can be used**.

[Start with the diagram](index.html). Add a fourth vertex, then a fifth. Switch from naming the other end to preserving interference. The figure shows the optimal classical colouring and compares model scores. The numbers come from written proofs. The checks below construct actual finite channels.

## Two connected questions

**What record must the machine receive?** For the [nine-state experiment](Game.md) the sharp average scores with no record, one classical bit, one qubit and three distinguishable messages are 66.67%, 87.94%, 95.53% and 100%. The one-bit and one-qubit comparison assumes no prior entanglement. One bit **with** a previously shared Bell pair reaches the qubit value. A qubit measured separately before touching the input is limited to the ordinary bit value. These results make the prior resources part of the statement.

| Read in order | What the argument establishes |
|---|---|
| [A missing connection](Cycles.md) | The software version takes six queries. Odd rings force an error. The quantum and classical optimal error rates have different size dependence. |
| [The three-path test](Game.md) | A sharp bound for a shared channel, even with noise and unobserved outputs. Includes the failed earlier weighting and two prospective trial designs. |
| [One bit](Bit.md) | The optimal conditional channel, a stability bound, environment costs and the entanglement-assisted optimum. |
| [One qubit](Qubit.md) | The optimum, its equality conditions and the loss from reading the program first. |

**What single dynamics can produce many reports?** A different test supplies a calibrated static interaction on every prepared state. The interaction is declared. The unmodified generator must be the same for all observers. The first experiment tests a common channel. The second reconstructs a common continuous evolution under stronger assumptions.

| Read in order | What the argument establishes |
|---|---|
| [Separate probes](Overlap.md) | Every proper subset of a group can pass while the full set fails. A three-probe instance has a sharp error margin. |
| [Joining the energy scales](Main.md) | Seven real slopes per circle align unknown energy origins. The second and fourth derivatives determine whether the probe space is invariant. A positive-matrix and kernel test characterizes joint fourth-order feasibility. |
| [One signed strength](Single.md) | When mean energy varies across preparations, a single strength determines the full visible spectrum with coherent control and exact derivative data. A sharp order obstruction and a scalar counterexample delimit the result. |
| [Only local controls](Cross.md) | Even arbitrary diagonal fields can leave independent loop orientations hidden. Timed phase operations recover the missing information under the stated controls. |

A finite common generator still has many possible physical realizations. These experiments assume the quantum rules and a way to enact the specified preparations. They make no claim that observation alone selects our universe, or that a human mind is required to perform the tests.

## How to check this study

| Calculation | Source | Transcript |
|---|---|---|
| All six routing questions | [route.py](route.py) | [Output](route.txt) |
| Cycles with full and compressed environments | [cycles.py](cycles.py) | [Output](cycles.txt) |
| Common channel, discarded weighting and trial thresholds | [game.py](game.py) | [Output](game.txt) |
| One-bit channels and remote preparation | [bit.py](bit.py) | [Output](bit.txt) |
| Exact qubit construction and negative controls | [qubit.py](qubit.py) | [Output](qubit.txt) |
| Overlap bounds | [overlap.py](overlap.py) | [Output](overlap.txt) |
| Calibration and hidden dimensions | [join.py](join.py) | [Output](join.txt) |
| Higher moments and late first differences | [single.py](single.py) | [Output](single.txt) |
| Static biases and pulse interference | [cross.py](cross.py) | [Output](cross.txt) |

**21 named Lean statements.** [Game](Game.lean) checks nine statements including the uniform score deficit, ceiling and attainment for normalized vector arrays. [Report](Game-log.txt). [Rays](Rays.lean) checks seven scalar steps including interpolation, inversion and uniqueness. [Report](Rays-log.txt). [Order](Order.lean) checks five steps in the higher-order cancellations. [Report](Order-log.txt). The channel model, cycle optima, general reconstruction, stopping rule and physical interpretation are written arguments. All numerical data are synthetic.

Run `python -B verify.py --numeric` here with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` for the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep the adjacent R418 study, R419 overview and R419 receipt. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
