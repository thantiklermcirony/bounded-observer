# Verification and reading limits

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Offline verifier](verify.py)

From the extracted Inside-R212 directory use Python 3.12 with assertions enabled. The first command uses only the standard library. The others run the calculations. Browser mode additionally requires Python Playwright and a Chromium-family executable.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Numerical replay here used NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0. The output comparison is at printed precision. Inspect any platform differences, including final digits. The portable check matches the manifest, local Markdown targets and saved dependency logs. Only the following mode recompiles Lean. Use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From its project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R212/verify.py --lean
~~~

Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e was used for the replay. The browser and Lean flags can be combined. Compilation uses temporary outputs, with warnings as errors. Each theorem has a dependency report. The verifier admits only the standard dependencies propext, Classical.choice and Quot.sound.

## Fourteen Lean statements

| Source | Count | Scope | Report |
| --- | ---: | --- | --- |
| [Kinetic](Kinetic.lean) | 5 | Trilinear permutation argument for gradient independence and the nonzero subset-sum lemma for the dilation | [Log](Kinetic-log.txt) |
| [Collision](Collision.lean) | 9 | Cubic bound, Lipschitz estimates, ball and contraction constants, remainder and strict signed separation conditional on the integral estimates | [Log](Collision-log.txt) |

The proofs of the entire classification, the interpretation of the signs, the integral equation, the action variation and reconstruction on a chart are analytical. Those statements have not been fully mechanized.

## Numerical and algebraic checks

* [action.py](action.py) checks an exact four-direction table, ranks of the induced maps on exterior powers, minor contributions to the stress and a failed fourth contact. [Results](action.txt).
* [collision.py](collision.py) solves the two-wave integral equation on five grids. The analytical bounds use the continuum integral directly. [Results](collision.txt).
* [inverse.py](inverse.py) reconstructs a synthetic five-field metric from 21 exact vector readings, checks 32 further full-rank inputs and tests a false record. [Results](inverse.txt).
* [The visual experiment](index.html) displays exact solutions with one signed gradient reversed. Browser mode checks each screen width for overflow, local link targets, control operation, trajectory, energy identity and inferred coupling against independent formulas, including zero time and zero coupling.

These checks compare a result against specified inputs. They contain no new observational data.
