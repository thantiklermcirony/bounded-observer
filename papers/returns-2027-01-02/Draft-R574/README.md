# R574 · Five ticks

**Daniel John Murray · 2 January 2027 · Working paper for independent review**

[Five-page paper](paper/Five-Ticks.pdf) · [Test](Monitor.md) · [Optimality](Sharp.md) · [Classical memory](Memory.md) · [Experiment](Run.md) · [Lean](Returns.lean)

A detector flashes when a system returns. Suppose you could learn the probabilities of all four-tick strings of flashes and silences. A reversible three-state walk and a particular quantum monitor can agree on every one. At the next tick, even allowing arbitrarily many hidden states in the reversible walk cannot save that explanation.

## The decisive comparison

At retained coherence 1/32 the two models agree through tick four. Silence through five ticks has probability about 11.862% in the ideal monitor and 12.108% in the closest reversible construction. The minimum total variation distance is 121/49152. This compares exact laws. Five shots would be wholly inadequate to resolve this difference.

- [Monitor](Monitor.md) gives two scores for a finite, time-homogeneous chain with detailed balance, passive observation and a single port or stationary conditioning on a port set. Every positive retained coherence violates at least one score in this instrument. The fully dephased control admits a reversible copy.
- [Sharp](Sharp.md) constructs the matching alternative. The worst case needs five ticks, four with an independent equilibrium calibration. Even starting in stationarity without a trigger, five ticks are sufficient and sometimes necessary. [Exact checks](sharp.txt)
- [Memory](Memory.md) allows irreversible hidden transitions. At perfect coherence, copying the first five ticks costs exactly four states and eight ticks cost exactly six. Every finite horizon admits a finite copy. No finite time-homogeneous nonnegative hidden Markov machine copies the full infinite law at that endpoint. [Exact checks](memory.txt)
- [Run](Run.md) specifies the controls, scores and uncertainty calculation. Four [OpenQASM circuits](circuits/) reproduced all 128 ideal word probabilities and 24 first-click bins in a separate [statevector check](circuits/qverify.txt). No hardware results have been used.

## Why this belongs with the scale studies

A local clock can replace some of the global information used in [R573](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/returns-2027-01-02/Draft-R573). Whether its readings have the required interpretation depends on the dynamics of the observer and system together.

| Question | Derivation | Check |
|---|---|---|
| How many returns determine an excursion law? | [Returns](Returns.md) gives a three-tick comparison and a sharp finite-mode limit. | [Examples](returns.txt) |
| Can the observer recover the scale covariance? | [Local time](LocalTime.md) separates continuous clock identities from discrete visit probabilities. | [Identities](localtime.txt) |
| Can jumps predict elapsed time? | [Shape](Shape.md) states the geometric matching assumption and how to test it. | [Rational examples](shape.txt) |
| How does a hard time limit change inference? | [Stopping](Stopping.md) gives a test with abstention and an impossibility result. | [Checks](stopping.txt) |
| Does the covariance match a separately computed Hessian? | [Mesh](Mesh.md) compares two simulated irregular periodic meshes at calibrated gains. Both routes use the same geometry. | [400,000 excursions per mesh](mesh.txt) |
| Which measured quantum operations preserve the argument? | [Quantum](Quantum.md) gives sufficient operator hypotheses and controls. | [Numerical tests](quantum.txt) |

These are conditional results. The dimension-dependent powers, specific dynamics and reliable readings are inputs. No selection of a unique physical law follows. The manuscript and code were prepared with AI assistance.

## Reproduction

With Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2 run from this directory.

```sh
python -B verify.py --strict
```

This checks the [manifest](SHA256SUMS.txt), six exact transcripts and three numerical transcripts. Omit the strict flag to tolerate variation in numerical output across platforms while retaining assertions. Shared routines are in [tables572.py](tables572.py) and [conformal.py](conformal.py). The optional [circuit verifier](circuits/qverify.py) runs separately with Qiskit 2.6.3 using `python -B circuits/qverify.py`.

For the formal replay use Lean 4.37.0-rc2 with Mathlib commit `6ab08a033f29692d52a38863426c26b85ddbd89e` built.

```sh
lake env python -B /path/to/Draft-R574/verify.py --strict --lean
```

The [22 declarations](Returns-log.txt) include algebraic implications from the recurrence and the finite moment representation. The instrument, spectral identification, sharpness and general memory arguments require the written proofs. [Paper source](paper/paper.py) uses ReportLab 4.4.9, Cambria and Calibri. Run it from an empty directory.
