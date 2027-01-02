# R596 · The message that tells you how to read

**Bounded Observer research programme · 2 January 2027 UTC · Local mathematical review**

[Plain-language report](../Where-we-stand-R596.md) · [Interactive experiment](../R596-message.html) · [Strict replay](../R596-replay.txt) · [Previous edition](../Draft-R595/README.md)

**Result.** A four-bit message whose probabilities are identical for all six gas preparations lets one material cell beat **every** measurement confined to that cell in a specified quantum model. The message reports part of the observer’s own fluctuation. A common correction removes much of the resulting phase error. The reduction in error is proved under stated assumptions. The existence of this material and the choice of gravitational dynamics remain physical hypotheses.

## The finite comparison

At $N=10^6$ cells the following bounds hold in the full nonlinear reduced model for six alternatives, an isotropic initial packet and the nominal R595 apparatus. Each row concerns the worst of the six conditional probabilities of error. Each comparison uses the same writing dynamics.

| What reaches the decoder | Error probability in parts per million |
|---|---:|
| A single cell, original fixed polar measurement | Above 2500 |
| A single cell, any measurement whatsoever on that cell | Above 289 |
| One cell and a four-bit report from the other cells | Below 232 |
| One cell and the exact sum from the others | Below 93 |

The latter two bounds describe explicit strategies. All four scale by $10^6/N$ in these units for $10^6\le N\le10^{20}$. This counts the final message, excluding preparation and aggregation. Measuring the reporting cells consumes their phase records. The two-bit theorem uses different, exactly orthogonal spectral weights and an asymptotic limit.

## Reading paths

| Question | Paper | Check |
|---|---|---|
| How can the gas, reader and geometry evolve together without a gas label in the Hamiltonian? | [Use volume as time](Canonical.md) | [Canonical calculation](tangent.py) · [Results](tangent.txt) |
| Which physical quantity is fixed when the reader fluctuates? | [Independent proper-time calculation](Proper.md) | [Interval jets](proper.py) · [Enclosures](proper.txt) |
| Can quantum branches remain coherent while the local record becomes stable? | [One nonlinear unitary and its limit](Limit.md) | [Tangent checks](tangent.txt) |
| How much error survives every common phase correction? | [Optimal leading waveform cost](Cost.md) | [Interval calculation](bounds.py) · [Bounds](bounds.txt) · [Finite tangent scores](echo.txt) · [Code](echo.py) |
| Does the comparison hold with the square root left intact? | [Finite nonlinear proof](Nonlinear.md) | [Certificate](nonlinear.py) · [Output](nonlinear.txt) |
| Could a better isolated measurement match the gain? | [Arbitrary one-cell decoder](Readout.md) | [Overlap calculation](local.py) · [Output](local.txt) |
| Must the observer send all the numbers? | [Four bits at finite size and two in the limit](Message.md) | [Rational checks](message.py) · [Output](message.txt) |
| Can every individual cell lose a record while the ensemble retains it? | [An additional environment test](Collective.md) | [Integer check](collective.py) · [Output](collective.txt) |

**Different questions.** The uncertainty optimum in Cost is for restoring a specified waveform with population-preserving phase corrections and a common packet. Readout instead lower-bounds the error of any isolated decision procedure for a fixed isotropic packet. Collective adds an artificial tag to test information loss and uses the normalized printed R595 weights. Its modulo meter is a separate thought experiment.

## Verification

Keep the adjacent Draft-R595 folder. With assertions enabled, Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2, run

    python -B verify.py
    python -B verify.py --strict --lean

The first checks the manifest, four pinned R595 files and all eight scripts. Strict mode compares every transcript exactly, including rounded floating output. The Lean option requires a matching Mathlib environment under Lean 4.37.0-rc2. The verifier can run by absolute path from that environment. Allow several minutes. No cloud or hardware job is used.

| Lean file | Statements | Scope |
|---|---:|---|
| [Volume](Volume.lean) | 9 | Constraint, clock and finite comparison algebra |
| [Cost](Cost.lean) | 8 | Complex phase identity, uncertainty tradeoff and endpoint optimization |
| [Readout](Readout.lean) | 6 | Measurement overlap inequality, mode bounds and contradiction |
| [Side](Side.lean) | 6 | Coarsening, conditional phases, clipping and comparisons |

All 29 are supporting statements. The continuous quantum evolution, packet estimates, interval algorithms, tail bounds and operational theorems are mathematical arguments outside the Lean kernel. No claim of independent physical verification or historical priority is made.

## The outstanding physical step

The gas and the geometry here fluctuate jointly with the reader only through selected collective variables. Einstein dynamics, the material law, the homogeneous projection, the expanding solution, a quantization rule and an ideal classical communication channel are inputs. The next test is whether **local** gravitational and matter fluctuations can retain information about the selected cell that a message from elsewhere cannot correct. At fixed density this could leave a finite error even when the room grows. The present model cannot decide it.
