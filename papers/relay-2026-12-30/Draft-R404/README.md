# What can an observer establish about unseen memory?

**Daniel John Murray · Bounded Observer R404 · 30 December 2026 · Local research draft for review**

[Six-page paper](Memory.pdf) · [Interactive model](index.html) · [Whole programme](../Where-we-stand-R404.md) · [Replay record](../R404-replay.txt) · [Previous result](../Draft-R403/README.md)

## Start with the two rates

Keep half of an entangled pair isolated. Send the other through a device twice. On separate launches interrupt the journey by introducing a fresh pair. Compare the local error rate $p$ and the uninterrupted agreement rate $f$ as defined in [Hidden](Hidden.md).

$$
 2p+\sqrt{f}\ \ge\ 1
$$

Every state with positive partial transpose between the observed pair and hidden memory at the intermediate boundary must satisfy this inequality. That class includes all purely classical histories in the device under the stated model. The test permits arbitrary finite hidden size and loss. A violation certifies entanglement across that division. A separate wire announcing the test can fake a violation. It is essential to inspect both the theorem and its controls.

In the interactive model set the pulse to 45 degrees and compare **Hidden spin** and **No memory**. Both give zero uninterrupted agreement, yet only one violates the bound. Then choose **Leaked test flag** to see why the protocol matters. **Wave network** uses fixed model probabilities independent of the slider. No observation of a physical device is reported.

## Read by question

| Question | Argument | Reproducible calculation |
| --- | --- | --- |
| Can two rates establish entanglement with inaccessible memory? | [Hidden](Hidden.md) gives a loss-aware witness, a quantitative negativity bound, mixed states and a sharp classical boundary. | [Source](hidden.py) · [Results](hidden.txt) |
| Could the observer build a decisive comparison? | [Charge](Charge.md) gives a finite circuit conserving total charge and a proposed 7,000-launch decision rule. | [Source](charge.py) · [Results](charge.txt) |
| Can the measuring device tell it is under test? | [Audit](Audit.md) gives a coherent check of local replacement, a returned classical sign and a counterexample with a second control route. | [Source](audit.py) · [Results](audit.txt) |
| Can one interaction link the witness and a wave network? | [Site](Site.md) couples a qubit to one root and bounds the signal before the global shape is resolved. | [Source](site_wave.py) · [Results](site_wave.txt) |
| How hard is it to learn the global shape? | [Transport](Transport.md) gives short-time indistinguishability and a two-stage randomized comparison. | [Source](transport.py) · [Results](transport.txt) |
| What is the least detectable local error? | [Arc](Arc.md) derives the exact lossless finite-horizon minimum and a long-time elliptic integral for any visible dimension. | [Source](arc.py) · [Results](arc.txt) |
| Could any finite apparatus produce a whole specified table? | [Ledger](Ledger.md) reduces the given two kinds of histories with arbitrary losses to a convex test, with a constructive converse. | [Source](ledger.py) · [Results](ledger.txt) |
| Can ordinary records conceal a different mechanism? | [Filter](Filter.md) constructs two- and three-level devices whose visit and terminal laws agree. | [Source](filter.py) · [Results](filter.txt) |
| What if full states can be compared? | [Four](Four.md) proves a rotating plane follows from ten independent whole-state comparisons over four ages. | [Source](four.py) · [Results](four.txt) |
| What if only a visible qubit can be replaced? | [Port](Port.md) uses three real inputs, finds a sharp age cutoff and proves sharp joint error bounds for fixed and geometric horizons. | [Source](port.py) · [Results](port.txt) |

### Conventions worth checking

The simple witness counts **every missing outcome as a failure of agreement**. Its pooled error is $1-(a+c)/2$. In contrast, the history models label disagreement and loss separately. For example in Ledger at a perfect launch $a=a_1$, $c=r_1-p_1$ and $f=a_2$. With no loss and a matched launch the pooled rate is $(p_0+p_1)/2$. With losses use the correct weights explicitly. Charge uses $q_2=1-f$ in its lossless examples. The real-ray local test in Port and the retained-pair test in Arc have different resources and different coefficients.

The impressive-looking limit on network shape has a precise meaning. The ratio of two low frequencies can be arbitrarily large as both frequencies tend to zero. The experiments compare two supplied dynamics. Their ability to reveal a difference does not select a preferred geometry.

## Formal checks

| Lean source | Reports | Scope |
| --- | ---: | --- |
| [Hidden](Hidden.lean) | [5](Hidden-log.txt) | Finite exchange quadratic inequality, signed difference, scalar witness and sampling threshold |
| [Ledger](Ledger.lean) | [5](Ledger-log.txt) | Cone and residual constraints, survival saturation, scalar lower bound and complementary coefficient |
| [Arc](Arc.lean) | [6](Arc-log.txt) | Cost identities, small and large step estimates and the analytic two-turn minimum |
| [Site](Site.lean) | [4](Site-log.txt) | Score identity, variance and propagation estimates combined, rational thresholds |
| [Four](Four.lean) | [5](Four-log.txt) | Four-state relation, filter gap and loss estimates |
| [Port](Port.lean) | [4](Port-log.txt) | Three-input average, directional inequality and propagation |

There are **29 supporting declarations**. The Hilbert-space reductions, constructed devices, sharpness arguments, continuum limit, statistical design and physical interpretation remain written work. These Lean reports are neither an end-to-end machine proof nor independent physical validation.

## Reproduce

Extract the full archive before running the commands, since the guide and studies link to earlier work. From this folder, with assertions enabled, run the [verification script](verify.py).

```text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_BUILT_FORMAL_PROJECT
```

The replay used Python 3.11.9 and NumPy 2.3.3 with one numerical thread. The scripts include synthetic model tests and exact arithmetic for the binomial tails. Keep the source files together. Several scripts import helpers from their neighbours. Verification compares text transcripts exactly, so other numerical libraries can change the last printed decimal. The Lean option expects the built [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal), Lean 4.37.0-rc2 and the Mathlib revision checked by the verifier. It compiles these six files with warnings treated as errors. The kernel source digest checks the environment and does not imply that the new theorems are deduced from the original kernel.

Open the HTML offline. The [paper source](paper_source.py) uses Python 3.12 and ReportLab with the indicated Cambria and Calibri files. Render it from a separate directory when reproducing so that the checked PDF stays intact. The [manifest](SHA256SUMS.txt) lists the files in this study. Earlier releases are preserved as originally packaged.
