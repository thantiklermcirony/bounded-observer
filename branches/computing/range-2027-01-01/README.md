# When repeating the same predictions changes an AI score

**Bounded Observer · Computing experiments · 1 January 2027**

A classifier scored **0.871821** on average precision for a handwritten-digit task. Repeat the exact same predictions and labels 512 times and the reported value fell to **0.843498**. ROC AUC went from about **0.973432** on the original set to **NaN** in the repeated native calculation. The classifier did not change.

The scores were already stored in binary16. At a large sample count, casting counts into the score format can discard information. The repeated set is a numerical control, not new evidence about model quality. The original test set had 629 examples. Promoting those scores to binary64 before evaluation gives an average precision reference of 0.871819. Our two integer counts per possible score recover the reference to within 1e-13 relative tolerance, including in batches.

[Run the code](ranking.py) · [Why these counts matter](RECORD.md) · [All ten sources and earlier work](SOURCES.md) · [Recorded outputs](results.txt)

## How much faster?

One CPU host, one process, Linux, Python 3.12.16, NumPy 2.3.5 and scikit-learn 1.10.0. Median of seven calls in the second run. All methods receive the same quantized scores and compute both metrics. The single-sort baseline promotes the scores and uses confusion_matrix_at_thresholds once. The counter method times construction, one update and finalization. These exclude model inference.

| Synthetic rows | Two promoted public calls | One promoted sort | Counted | One sort / counted |
|---:|---:|---:|---:|---:|
| 2,000 | 4.367 ms | 1.065 ms | 2.427 ms | 0.44× |
| 200,000 | 78.453 ms | 30.765 ms | 2.530 ms | 12.16× |
| 1,000,000 | 370.948 ms | 169.093 ms | 11.400 ms | 14.83× |

A separate run gave 15.28× at one million. These are local measurements on uniform random scores. The sort is faster at 2,000. The implementation specializes to finite, unweighted, native binary16 scores, integer binary labels and both classes present. Do not downcast higher-precision predictions to use it. It cannot recover distinctions lost before input.

~~~python
import numpy as np
from ranking import BinaryRanks

state = BinaryRanks()
state.update([1, 0], np.array([0.75, 0.25], dtype=np.float16))
state.update([1, 0], np.array([0.25, 0.00], dtype=np.float16))
print(state.scores())    # ROC AUC and average precision
print(state.exact_auc()) # 7/8
~~~

## Ten practical cases

The order reflects a judgment about reach, silent errors and how easily another engineer can verify the repair. These are independent, scoped reference functions for previously reported problems. They do not change the installed libraries. All ten ran on CPU. Existing contributors and competing fixes are identified in [SOURCES.md](SOURCES.md).

| Project | Failure reproduced | What passed here |
|---|---|---|
| scikit-learn | Repeated digit predictions changed the measured ranking | Mergeable score counts recovered both metrics |
| TensorFlow | Finite global norm reported as infinity, clipped values NaN | Widened computation gave norm 256 and every entry 1/64 |
| Google DeepMind Optax | Updates (300,400) clipped to zeros | A scaled tree reduction returned approximately (0.6,0.8) |
| Hugging Face Transformers | A finite Zaya key head became two zeros | Preserving range through normalization returned two ones |
| PyTorch | Identical 256-entry half vectors gave positive-pair loss 1 | Independent rescaling gave loss below 1e−14 and finite gradients |
| Google JAX | Norm of nine 100s became infinity and gradients vanished | Wider scaled norm returned 300, gradients near 1/3 |
| Keras | Zero and tiny half vectors normalized to NaNs or infinities | Widening before the epsilon floor recovered the directions |
| Apple MLX | Mean of 70,000 ones became infinity | Wider moments gave mean 1 and variance 0 |
| SciPy | A change of units switched a two-sided probability between 0 and 1 | Power-of-two rescaling recovered 0.204833 across 201 scales |
| NumPy | A finite Euclidean norm became zero or infinity | Scaled summation matched math.hypot across 201 scales |

For the last nine cases see [remedies.py](remedies.py) and [verify.py](verify.py). These prioritize a clear numerical reference. Some spend more memory, use wider output types or depend on CPU float64 support. No GPU, distributed-training or end-to-end model speed claim is made. The norm controls concern nonempty, finite real arrays with representable outputs. MLX tests use FP16. The dense TensorFlow and PyTorch examples use half or single precision inputs. Optax tests use nonempty dense trees and normal-range scale factors. The functions do not promise full dtype, axis, sparse, gradient or nonfinite semantics. Do not substitute them wholesale for training-library APIs.

## Reproduce

Use isolated Python environments for the groups below. Set OMP_NUM_THREADS and OPENBLAS_NUM_THREADS to 1 for the benchmark. Run from this directory. The scripts do not download a model. The digits data ship with scikit-learn.

| Environment used | Command |
|---|---|
| NumPy 2.3.5, scikit-learn 1.10.0 | python -m unittest test_ranking |
| Same | python bench.py |
| NumPy 2.3.5, SciPy 1.17.0 | python verify.py scientific |
| CPU torch 2.16.0, transformers 5.27.1 | python verify.py pytorch |
| tensorflow-cpu 2.22.1, NumPy 2.3.5 | python verify.py tensor |
| mlx 0.33.0 with CPU backend | python verify.py apple |
| JAX 0.12.2, Optax 0.2.9, Keras 3.16.0, NumPy 2.6.0 | KERAS_BACKEND=jax python verify.py google |

Tests assert the reference outputs and report the installed implementations separately, so later upstream improvements need not cause test failures. The ranking tests cover every finite half encoding, random tied scores, merged shards, degenerate inputs, counts beyond the 64-bit pair-product range, and a small exhaustive distinguishability check.

Prepared with OpenAI Codex. AI generated the experiment design, code, derivation, tests and text and ran the reported local checks. No independent human review or upstream endorsement is claimed.
