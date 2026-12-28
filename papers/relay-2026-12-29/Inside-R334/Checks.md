# Replay and limits of verification

[R334](README.md) · [Manifest](SHA256SUMS.txt) · [Verification script](verify.py)

Extract the complete Inside-R334 folder. Run these commands from that folder, without Python optimization.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/path/to/chromium-or-edge"
~~~

The first checks hashes, internal links, formula delimiters and the saved Lean reports using the standard library. It does not run the proofs. The second adds eight numerical replays and compares standard output against the saved reports. Reference environment is Python 3.11.9 with NumPy 2.3.3. The last also runs the offline interface checks. Install Playwright in the browser Python environment and supply a compatible Chromium or Edge executable. BROWSER_PYTHON can name a separate interpreter. Last-digit floating-point and formatting differences may require inspection on other platforms. A local manifest checks consistency. For integrity across downloads compare the separate archive digest.

## What the formal files establish

Use Lean 4.37.0-rc2 and Mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e. In a Lake project with that dependency already built, use the following command for each file, or run the verifier by absolute path under the same Lake environment.

~~~text
lake env lean -j3 -DwarningAsError=true /absolute/path/to/Inside-R334/Geometry.lean
lake env python -B /absolute/path/to/Inside-R334/verify.py --lean
~~~

| Source | Statements and logs | Boundary |
|---|---|---|
| [Geometry](Geometry.lean) | [26](Geometry-log.txt) | From the stated scale, triangle and cosine equations to the common quadratic on all positive inputs and a lower bound on its coefficient. Conversion from observations, order constraint and sine loop are written steps. |
| [Threshold](Threshold.lean) | [14](Threshold-log.txt) | Binary branch weights, row feasibility, score and finite consequences of assumed convergence. Geometric limits are on paper. |
| [Full](Full.lean) | [4](Full-log.txt) | Exact maximum of 38 for the three-label score over two-message codes and finite mixtures. The angular lower estimate is on paper. |
| [Merge](Merge.lean) | [6](Merge-log.txt) | Three-message reservation inequalities above the insertion threshold, given the margins and binary score. The codebook argument and two-message extension are written. |
| [Score](Score.lean) | [20](Score-log.txt) | Scalar classical and quantum bounds and robustness. Operator reduction is on paper. |
| [Rank](Rank.lean) | [10](Rank-log.txt) | Dimension lower bound from weighted square-root dominance and finite mixtures. Scale separation, entropy arguments and asymptotic theorems are written. |

The 80 theorem reports use only subsets of propext, Classical.choice and Quot.sound. The proof files are standalone. No theorem certifies a physical system or an experiment.

## Computational checks

| What is tested | Code | Reference output |
|---|---|---|
| Squared-length identities, inverse and a rival | [ratios.py](ratios.py) | [report](ratios.txt) |
| One-bit maximum, crossing intervals, binomial risks, raw scores | [threshold.py](threshold.py) | [report](threshold.txt) |
| Codebook allocations including exact threshold examples | [messages.py](messages.py) | [report](messages.txt) |
| Endpoint and reversal of a circuit, plus source bypass | [room.py](room.py) | [report](room.txt) |
| Finite command padding, grid bounds and permutations | [switches.py](switches.py) | [report](switches.txt) |
| Repeated-command trajectories | [deadline334.py](deadline334.py) | [report](deadline334.txt) |
| Rational cyclic examples with unequal tails | [rates.py](rates.py) | [report](rates.txt) |
| Sufficient comparison conditions and asymptotic size certificates | [scales.py](scales.py) | [report](scales.txt) |
| Offline trial demonstration | [browser.py](browser.py) | [report](browser.txt) |
| Offline record comparison | [check_records.py](check_records.py) | [report](records.txt) |

The finite examples are diagnostics. The interval calculation uses integer square roots, a Machin formula for π, an alternating series with remainder for arctangents and outward rational rounding. Tail probabilities use rational bounds and exact binomial sums. The large-scale construction is existential. The scripts do not build the enormous registers in that argument.

Related methods include [dimension witnesses](https://arxiv.org/abs/1010.5064) and [serial access to encoded data](https://arxiv.org/abs/quant-ph/9904093). The application here concerns a particular family of observation protocols. No claim of historical priority is made.
