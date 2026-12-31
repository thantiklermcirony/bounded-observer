# R529 proof inventory and replay

[Reader guide](README.md) · [Verification script](verify.py) · [Manifest](SHA256SUMS.txt)

**Scope.** Seven Lean modules contain 41 component statements. The mathematical conclusions about physical devices still require the paper proofs. This inventory counts formal statements rather than distinct discoveries.

| Module | Count | Coverage |
|---|---:|---|
| [Witness](Witness.lean) | 4 | Scalar three-way inequality, agreement estimate, domination and finite dimension inequality under the stated factorization. |
| [Common](Common.lean) | 4 | Clipping unanimous mass, overlap and energy bounds, cubic count from a trace budget. |
| [Two](Two.lean) | 8 | Ring identities, root and circle estimates, weighted gap, aggregation, joint errors and the blind alternative. |
| [Transfer](Transfer.lean) | 5 | Survival and row estimates, averaging over a reserved site, telescoping and squared bias. |
| [Budget](Budget.lean) | 7 | Affine signs, count and entropy arithmetic, sequential bound, averaging and the three-bit threshold. |
| [Walsh](Walsh.lean) | 7 | Finite transforms, sums, energy, convolution and an offset bound given orthogonality and the coefficient budgets. |
| [Joint](Joint.lean) | 6 | Repeated measurement and binary effect arithmetic, final eigenvalue estimate, per-label trace inequalities and summing a dimension budget. |

**Still on paper.** The operator reduction, dilations, existence of word measurements, spectral and Schmidt arguments, derivation of the scalar budgets, exact sector structure, statistical model and uses of prior results. The printed Lean statements make each supplied inequality visible. Neither an observed trial nor a derivation of quantum theory is encoded here.

## Commands

From a trusted copy of this directory, run

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

Recorded numerical environment used Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Results rounded near a numerical boundary may vary with platform. The full command uses the built [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/main/formal) with Lean 4.37.0-rc2, Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and both comparison executables. The source modules import Mathlib. They do not assume a founding physical law.

The checker verifies digests, rebuilds source files with warnings as errors, compares reports and checks solutions against [the exported questions](Questions.in) via con-leche and con-ron. Only the separate question export fills empty proof positions. The negative control changes Walsh.witness by halving the right hand side. The comparator must reject the mismatched statement.

## Calculations

| Script | Transcript | Test |
|---|---|---|
| [offset](offset.py) | [results](offset.txt) | Finite unsharp devices, equality cases and signed responses |
| [menu](menu.py) | [results](menu.txt) | Question sets, explicit strategies and sorted budgets |
| [joint](joint.py) | [results](joint.txt) | Coherent and mixed devices, signed cancellation, sequential success and both reader eigenvalues |
| [three](three.py) | [results](three.txt) | Character tables, storage, entropy and prospective study power |
| [judge](judge.py) | [results](judge.txt) | Synthetic controls and malformed inputs. See Trial.md for CSV replay |
| [unknown](unknown.py) | [results](unknown.txt) | Independent evaluation of the two decision rules with unknown bias |
| [two](two.py) | [results](two.txt) | Response constants, matrix examples and binomial tails |
| [four](four.py) | [results](four.txt) | Four-site construction |
| [six](six.py) | [results](six.txt) | Partner constructions and score checks |
| [inside](inside.py) | [results](inside.txt) | Reference and record estimates |
| [transfer](transfer.py) | [results](transfer.txt) | Sequential projection and transfer checks |
| [trial](trial.py) | [results](trial.txt) | Dimension test sizes, scaling and dependence controls |

All examples use finite or synthetic inputs. Random checks have fixed seeds. Floating-point tests can reveal mistakes but cannot establish a universal inequality.
