# R375 · What can one detector establish?

**Daniel John Murray · Bounded Observer · Research draft · 29 December 2026**

[Illustrated paper](Carry.pdf) · [The seven settings](Turn.md) · [Predicting a changed clock](learn.txt) · [Previous question](../Draft-R374/Port.md)

A person can read a sign at two chosen events without seeing a stopwatch or the machinery behind the sign. Under stated quantum assumptions, one exact equality between pair correlations forces a rotating qubit on the reachable part of that machinery. The observer can then predict whole strings of signs. The equality and the more general test for accessible dynamics are mathematical results for independent review.

## Read in this order

| Question | Result | Check |
|---|---|---|
| Can a single light force a quantum motion? | A positive combination in the operator sense, built with both negative and positive weights, is a square plus a loss term. Zero forces a rotating pair of Pauli operators. | Pages 1–6, [derivation](Turn.md), [simulation](signs.py), [report](signs.txt) |
| How reliable must a clock be? | The first random waiting rate can be up to twice the next rate while keeping a universal sign-agreement guarantee. Three levels suffice to break the guarantee above the boundary. | Page 7, [three-level calculation](bells.py), [results](bells.txt) |
| When does the observer know enough to predict later records? | Finite sets of exact observations at one event rate can close under both operations and time. A continuing history can select an observable part. | Pages 8–11, [proof](Observer.md), [exact learner](learn.py), [output](learn.txt) |
| Could unobserved dissipation imitate those data? | Exact closure under the stated protocol eliminates loss on the generated algebra even for more general alternatives. | [Extension](Dissipation.md) |
| Can observers certify a link between counts? | A test for a representation with an unchanged apparatus. Four counts check site coefficients under a common physical transfer. Six include the count-dependent mean. | Pages 12–14, [proof](Link.md), [calculations](link.py), [results](link.txt) |
| Can a direct transfer be read? | A signed measurement works, although rare events can require extraordinary precision. | [Experiment model](Contact.md), [script](contact.py), [results](contact.txt) |
| What stays ambiguous? | For every finite count range two moving controllers can conceal different ranks. An active phase bound limits the construction. | [Proof and counterexamples](Rivals.md), [script](rivals.py), [results](rivals.txt) |

## What Lean checked

| Statements | Scope | Sources |
|---:|---|---|
| 21 | Algebra from the zero operator residual and product identities to the Pauli relations and signed reading law | [Spin](Spin.md) · [Lean](Spin.lean) · [log](Spin-log.txt) |
| 12 | Two-delay identity under product-rule assumptions, agreement and a 2,400-pair conditional tail certificate | [Bell](Bell.md) · [Lean](Bell.lean) · [log](Bell-log.txt) |
| 14 | From the resolvent and skew identity to the finite orbit test and recurrence | [Orbit](Orbit.md) · [Lean](Orbit.lean) · [log](Orbit-log.txt) |
| 14 | Exact forward quadratic form as a sum of squared norms, including the lost terms | [Loss](Loss.md) · [Lean](Loss.lean) · [log](Loss-log.txt) |
| 9 | Four consecutive affine samples and a counterexample at three | [Rigid](Rigid.md) · [Lean](Rigid.lean) · [log](Rigid-log.txt) |
| 12 | Error bounds for two successive second differences and simultaneous sharpness | [Bound](Bound.md) · [Lean](Bound.lean) · [log](Bound-log.txt) |

The **82 statements** verify particular implications. The integration, passage from probabilities to operators, sampling limits, general algebra reconstruction, physical architectures and interpretation remain written arguments. No experiment or external peer review is claimed. The work assumes quantum evolution and specific measurement operations. The founding rule alone does not provide these resources.

## Reproduce

Keep the archive hierarchy intact. From this directory use Python with assertions enabled. The first command runs the exact learner. The second adds the numerical reports. The third recompiles the six Lean files as well.

```text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean /path/to/formal
```

The [verifier](verify.py) checks hashes, Markdown links, saved reports and theorem counts. The reference environment uses Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2 with a single BLAS thread. Numerical text can depend on library versions. The optional formal check uses the [pinned project](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal), Lean 4.37.0-rc2 with warnings treated as errors and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The modules use Mathlib directly.

[Editable manuscript](Carry.tex) · [Figure source](draw.py). Copy both into a new directory. Run `python draw.py` with ReportLab, followed by `pdflatex -no-shell-escape Carry.tex` twice. Metadata may differ on rebuild. AI-assisted research.
