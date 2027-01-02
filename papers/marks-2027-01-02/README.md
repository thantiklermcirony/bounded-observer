# The missing record

**R571 · 2 January 2027 · Daniel John Murray · Research draft for independent review**

[Five-page paper](Draft-R571/paper/The-Missing-Record.pdf) · [In plain language](Where-we-stand-R571.md) · [Five technical notes](Draft-R571/README.md) · [Lean coverage](../../proofs/relay571.md) · [Download the review package](../Bounded-Observer-R571-review.zip) · [SHA-256](../Bounded-Observer-R571-review.zip.sha256)

Two streams of measurements can each average to zero while their paired readings reveal an angle. Scrambling the pairs erases that signal. Can an observer inside the system keep the right readings together?

## Two ways to lose the answer

1. **Forget the route.** [The orientation calculation](Draft-R571/Local.md) shows why two choices of spin tables agree on every untouched open return and ordinary ring. A site count can separate them. If door labels are exchangeable, a return record using at most three labels cannot recover the distinction. [The matched test](Draft-R571/Handed.md) gives an explicit finite procedure, and keeps an exact counterexample to the four-step shortcut.
2. **Forget which conditions the readings shared.** [The pulse comparison](Draft-R571/Dressing.md) changes a two-spin interaction without changing the spectrum or any one-particle evolution. Two launches can reveal the phase without knowing the elapsed time. [The synthetic experiment](Draft-R571/samples.txt) shows what happens when the measurement sign flips. For a quarter turn the exact paired moment is i/8 with a shared sign and zero with independent signs. Both individual means vanish.

[The collective pulse test](Draft-R571/Probe.md) examines a different interaction and its cost. [The clock calculation](Draft-R571/Time.md) asks what time can be read before and after changing a spin.

**Scope.** These are conditional mathematical results in a finite transfer model, plus a separate asymptotic estimate. Their physical realization remains open. A common redefinition of instruments and dynamics leaves equivalent descriptions. The missing physical step is to explain how the system supplies a calibrated, repeatable comparison. [R570](../relay-2027-01-02/Draft-R570/Clock.md) posed that question.

## What was checked

* [Fifteen Lean statements](Draft-R571/Mark.lean) cover selected algebraic steps. [Printed axiom reports](Draft-R571/Mark-log.txt) and [replay receipt](R571-replay.txt) are included.
* [Six numerical checks](Draft-R571/README.md) include exact integer reconstructions and a seeded simulation of 1,048,576 pairs per condition. They use model probabilities. No physical apparatus was tested.
* [Verification](verify.py) compares the dated supplement against its [manifest](EDITION-SHA256SUMS.txt), [study index](../../registry/studies-R571.json) and the archive. Running it alone does not compile Lean or rerun simulations.

The downloadable archive contains 496 files. It preserves the R571 study and 470 preceding files needed to browse the earlier analysis offline. All 470 match their previously published copies. The repository reading copy redirects earlier links and the R570 dependency lookup to the previous dated collection. Its overview labels the document a research draft. The archive retains the original local wording. The scientific equations, PDF, proof and recorded outputs are unchanged.

From the repository root, run the following commands. For the final command use the matching Mathlib environment in the [setup notes](Draft-R571/README.md) and an absolute verifier path.

~~~text
python -B papers/marks-2027-01-02/verify.py
python -B papers/marks-2027-01-02/Draft-R571/verify.py
lake env python -B /path/to/Draft-R571/verify.py --lean --strict
~~~
