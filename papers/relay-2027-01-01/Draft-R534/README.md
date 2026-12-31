# What does a shared past cost?

**Daniel John Murray · Bounded Observer R534 · 1 January 2027 · Local research in progress**

A question that looks random can be known in advance to the device being tested. We ask how much knowledge suffices to imitate an experiment and what it takes to rule out the imitation. The same information rate appears in three problems. Replacing random questions with a final interference test changes which physical controls must be trusted.

## Read by question

| Question | Route | What the result assumes |
|---|---|---|
| Is there a single measure of the cost of imitation and the strength of an inside test? | [The main theorem](Rate.md) · [finite check](evidence.txt) | Finite strategy family. Empirical approximation on a bank with specified marginal. The reversible test is a different experiment. |
| How dangerous is dependence on the combination of two labels? | [Sixteen exact cells](Joint.md) · [checks](joint.txt) | Classical one-bit message. Full retention. The shared seed may depend on the pair. |
| How many distinct shared states can cover a whole run? | [Sharp finite counting](Cover.md) · [recurrence](cover.txt) | Uniform marginal bank, arbitrary dependence of the initial label, public past for general attainability. |
| What if even the incoming bank cannot be trusted? | [A reversible comparison](Return.md) · [small circuit](model.txt) · [finite designs](blocks.txt) | Fixed work interface, exact reverse and a coherent exit. A false reverse breaks the test. |
| Why compare paths equally? | [A forced symmetry](Arms.md) · [computations](arms.txt) | Common positive history rule, stable path combinations, absolute weights. A calibration on one span cannot cover an extra hidden sector. |
| Can the observer also replace an old question on the spot? | [An exchange with a blank](Isolation.md) · [finite checks](isolation.txt) | A known pure register or a trusted measurement update, protected control and access to the comparison basis. |

The study is mathematical. It uses the specified four-direction model of R533. There was no new laboratory run. The eight observed frequencies in Joint are used as hypothetical numerical targets. They do not estimate leakage in the original ion experiment. No contemporary archive can recreate a coherent comparison from measured classical records.

## What the proof checker covers

* [Arms.lean](Arms.lean) proves the twelve-pair identity and equality case. It invokes the project's One Law to obtain equality of the returned matrices and the same loop weight after every common prefix and continuation.
* [Reverse.lean](Reverse.lean) proves a norm bound for arbitrary incoming vectors, the compression and attenuation inequalities and the one-round ceiling from the average game bound.
* [Factor.lean](Factor.lean) checks finite partition maxima, scalar tests and an optimization inequality. The underlying deterministic table enumeration is in [joint.py](joint.py).
* The three-way information theorem is proved on paper. Its coding argument, statistical interpretation, precise experimental controls and all physical conclusions remain outside this Lean check. This research draft awaits independent review.

## Commands

From a trusted copy of this directory, run

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

Recorded numerical environment used Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Results rounded near a numerical boundary may vary with platform. The full command uses the built [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/one-law-2026-12-17/formal) with Lean 4.37.0-rc2, Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and both comparison executables. Arms imports InsideKernel.Law and uses its representation theorem. The other sources use Mathlib.

The checker verifies digests, rebuilds source files with warnings as errors, compares reports and checks solutions against [the exported questions](Questions.in) via con-leche and con-ron. Only the separate question export fills empty proof positions. The negative control changes the conclusion of Reverse.oneBit. The comparator must reject the mismatched statement.

[Verification script](verify.py) · [Manifest](SHA256SUMS.txt)
