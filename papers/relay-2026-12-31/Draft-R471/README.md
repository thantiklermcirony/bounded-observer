# R471 · What can two quiet detectors force?

**Daniel John Murray · The Bounded Observer · 31 December 2026 · Local research draft**

[Plain-language result](../Where-we-stand-R471.md) · [Mathematical argument](Choice.md) · [Test against commuting responses](Commuting.md) · [Stability and dimension](Size.md)

R470 assumed several return identities to reconstruct directions. This study replaces those identities with a decision problem in the same reciprocal apparatus. One detector tests a distinction between two perturbations. The other tests what the returned signal leaves in the register used to select the command. Their joint minimum determines a family of quantum responses. This is a property of the specified architecture and task.

| What the reader can check | Result | Limit |
|---|---|---|
| [Zero contrast cost](Choice.md) | Orthogonal response within each sector, with a discrete count of active controls | Sectors can disagree, and the entirely parked device passes |
| [Both costs zero](Choice.md) | All controls shared and return probability $1/(2n-1)^2$ at zero | The number of available controls is supplied |
| [Small costs](Size.md) | Root-mean-square error bounds and an exclusion test for the input dimension | Small exceptional subspaces can evade a mean bound |
| [Competing devices](Commuting.md) | A probability floor for all mutually commuting direction operators in this model | Noise and extra operations can invalidate the interpretation |

The optimization criterion, coherent preparations, inverse and branch phases are assumptions. [R470's example of actual motion](../Draft-R470/Cones.md) needs extra steps. This study does not select the full evolution, a spatial dimension, a particle or a mass. The final section of [Choice](Choice.md) gives an explicit operation that can evade the experiment outside the assumed class.

## Replay

Keep all review directories together. Use Python 3.11.9 and NumPy 2.3.3. The Lean environment is specified in [R452](../Draft-R452/README.md). Comparisons use one numerical thread and match printed output exactly in the prepared environment.

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL
~~~

[Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Build record](../R471-replay.txt)

| Source | Evidence |
|---|---|
| [Noise.lean](Noise.lean) | [30 selected statements](Noise-log.txt), including noncommutative identities, variance for three labels, the sharp scalar competitor and numerical bounds |
| [ports.py](ports.py) | [Three full circuit constructions](ports.txt) on 32 system states and an additional command register |
| [rigidity.py](rigidity.py) | [223 positive tables and 8,325 challenges](rigidity.txt) including controls that fail only one test |
| [rounding.py](rounding.py) | [16 signed-group examples](rounding.txt) with rank bounds and half-eigenvalue ties |
| [trials.py](trials.py) | [Quiet and noisy designs](trials.txt), a harder competitor and a hidden extra operation |

The spectral classification, general finite group argument, experimental interpretation and statistical model are written arguments. The Lean statements check components. The calculations are synthetic, without physical observations or independent human peer review. Mathematical background and the prior work on approximate representations are linked in [Size](Size.md) and [R470](../Draft-R470/Context.md).
